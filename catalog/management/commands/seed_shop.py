
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from catalog.models import (
    Category,
    Product,
    DiceDetails,
    MiniatureDetails,
    BookDetails,
)


class Command(BaseCommand):
    help = 'Populate the shop with categories and demo products'

    def handle(self, *args, **options):



        main_categories = {
            'dice': 'Dice',
            'miniatures': 'Miniatures',
            'books': 'Books',
        }

        categories = {}

        for category_slug, category_name in main_categories.items():

            category, created = Category.objects.update_or_create(
                slug=category_slug,
                defaults={
                    'name': category_name,
                    'description': f'{category_name} for fantasy tabletop adventures.',
                    'parent': None,
                }
            )

            categories[category_slug] = category

        self.stdout.write(
            self.style.SUCCESS('Main categories created.')
        )

        # ----------------------------------
        # 2. CREATE THE SUBCATEGORIES
        # ----------------------------------

        subcategories = {
            'dice': [
                ('d4', 'D4'),
                ('d6', 'D6'),
                ('d8', 'D8'),
                ('d10', 'D10'),
                ('d12', 'D12'),
                ('d20', 'D20'),
                ('dice-sets', 'Dice Sets'),
            ],

            'miniatures': [
                ('monsters', 'Monsters'),
                ('heroes', 'Heroes'),
                ('terrain', 'Terrain'),
            ],

            'books': [
                ('rulebooks', 'Rulebooks'),
                ('adventure-books', 'Adventure Books'),
                ('campaign-guides', 'Campaign Guides'),
            ],
        }

        for parent_slug, children in subcategories.items():

            for child_slug, child_name in children:

                category, created = Category.objects.update_or_create(
                    slug=child_slug,
                    defaults={
                        'name': child_name,
                        'description': f'{child_name} in the {categories[parent_slug].name} category.',
                        'parent': categories[parent_slug],
                    }
                )

                categories[child_slug] = category

        self.stdout.write(
            self.style.SUCCESS('Subcategories created.')
        )


        products = [

            # DICE:8 PRODUCTS

            {
                'sku': 'DICE-001',
                'name': 'Crystal D4 Die',
                'category': 'd4',
                'description': 'A translucent crystal-style four-sided die for tabletop adventures.',
                'price': '2.50',
                'stock': 40,
                'kind': 'dice',
                'sides': 4,
                'material': 'Resin',
                'number_of_dice': 1,
            },
            {
                'sku': 'DICE-002',
                'name': 'Classic D6 Die',
                'category': 'd6',
                'description': 'A classic six-sided die with easy-to-read numbers.',
                'price': '1.50',
                'stock': 60,
                'kind': 'dice',
                'sides': 6,
                'material': 'Acrylic',
                'number_of_dice': 1,
            },
            {
                'sku': 'DICE-003',
                'name': 'Emerald D8 Die',
                'category': 'd8',
                'description': 'An emerald-coloured eight-sided die.',
                'price': '2.00',
                'stock': 35,
                'kind': 'dice',
                'sides': 8,
                'material': 'Resin',
                'number_of_dice': 1,
            },
            {
                'sku': 'DICE-004',
                'name': 'Ruby D10 Die',
                'category': 'd10',
                'description': 'A red ten-sided die for fantasy roleplaying games.',
                'price': '2.20',
                'stock': 35,
                'kind': 'dice',
                'sides': 10,
                'material': 'Acrylic',
                'number_of_dice': 1,
            },
            {
                'sku': 'DICE-005',
                'name': 'Sapphire D12 Die',
                'category': 'd12',
                'description': 'A blue twelve-sided die with contrasting numbers.',
                'price': '2.50',
                'stock': 30,
                'kind': 'dice',
                'sides': 12,
                'material': 'Resin',
                'number_of_dice': 1,
            },
            {
                'sku': 'DICE-006',
                'name': 'Golden D20 Die',
                'category': 'd20',
                'description': 'A gold-coloured twenty-sided die for important rolls.',
                'price': '3.50',
                'stock': 45,
                'kind': 'dice',
                'sides': 20,
                'material': 'Resin',
                'number_of_dice': 1,
            },
            {
                'sku': 'DICE-007',
                'name': 'Adventurer Dice Set',
                'category': 'dice-sets',
                'description': 'A seven-piece polyhedral dice set for fantasy adventures.',
                'price': '12.00',
                'stock': 25,
                'kind': 'dice',
                'sides': None,
                'material': 'Acrylic',
                'number_of_dice': 7,
            },
            {
                'sku': 'DICE-008',
                'name': 'Midnight Dice Set',
                'category': 'dice-sets',
                'description': 'A dark-themed seven-piece polyhedral dice set.',
                'price': '16.00',
                'stock': 20,
                'kind': 'dice',
                'sides': None,
                'material': 'Resin',
                'number_of_dice': 7,
            },

            # MINIATURs: 6 producs

            {
                'sku': 'MINI-001',
                'name': 'Cave Dragon Miniature',
                'category': 'monsters',
                'description': 'A fantasy dragon miniature for tabletop encounters.',
                'price': '24.00',
                'stock': 12,
                'kind': 'miniature',
                'material': 'Resin',
                'scale': '32mm',
                'is_painted': False,
            },
            {
                'sku': 'MINI-002',
                'name': 'Forest Troll Miniature',
                'category': 'monsters',
                'description': 'A large forest troll miniature for fantasy adventures.',
                'price': '18.50',
                'stock': 15,
                'kind': 'miniature',
                'material': 'Plastic',
                'scale': '32mm',
                'is_painted': False,
            },
            {
                'sku': 'MINI-003',
                'name': 'Elven Ranger Miniature',
                'category': 'heroes',
                'description': 'An elven ranger character miniature.',
                'price': '9.50',
                'stock': 25,
                'kind': 'miniature',
                'material': 'Resin',
                'scale': '28mm',
                'is_painted': False,
            },
            {
                'sku': 'MINI-004',
                'name': 'Human Paladin Miniature',
                'category': 'heroes',
                'description': 'A heroic paladin miniature with shield and sword.',
                'price': '10.00',
                'stock': 20,
                'kind': 'miniature',
                'material': 'Plastic',
                'scale': '28mm',
                'is_painted': False,
            },
            {
                'sku': 'MINI-005',
                'name': 'Dungeon Entrance Terrain',
                'category': 'terrain',
                'description': 'A decorative dungeon entrance for tabletop maps.',
                'price': '15.00',
                'stock': 10,
                'kind': 'miniature',
                'material': 'Resin',
                'scale': '32mm',
                'is_painted': False,
            },
            {
                'sku': 'MINI-006',
                'name': 'Stone Ruins Terrain Set',
                'category': 'terrain',
                'description': 'A collection of fantasy stone ruins for encounters.',
                'price': '22.00',
                'stock': 8,
                'kind': 'miniature',
                'material': 'Plastic',
                'scale': '32mm',
                'is_painted': False,
            },

            # BOOKS: 6 

            {
                'sku': 'BOOK-001',
                'name': 'Fantasy Roleplaying Rulebook',
                'category': 'rulebooks',
                'description': 'An original demo rulebook covering basic fantasy roleplaying rules.',
                'price': '35.00',
                'stock': 18,
                'kind': 'book',
                'author': 'Demo Publishing Team',
                'publisher': 'Adventure Press',
                'page_count': 240,
            },
            {
                'sku': 'BOOK-002',
                'name': 'Character Creation Handbook',
                'category': 'rulebooks',
                'description': 'A demo handbook about creating fantasy characters.',
                'price': '22.00',
                'stock': 20,
                'kind': 'book',
                'author': 'A. Writer',
                'publisher': 'Adventure Press',
                'page_count': 160,
            },
            {
                'sku': 'BOOK-003',
                'name': 'The Lost Crystal Adventure',
                'category': 'adventure-books',
                'description': 'An original demo adventure about a mysterious lost crystal.',
                'price': '19.00',
                'stock': 14,
                'kind': 'book',
                'author': 'M. Storyteller',
                'publisher': 'Fantasy Pages',
                'page_count': 120,
            },
            {
                'sku': 'BOOK-004',
                'name': 'Secrets of the Dark Forest',
                'category': 'adventure-books',
                'description': 'An original demo adventure set in an enchanted forest.',
                'price': '21.00',
                'stock': 16,
                'kind': 'book',
                'author': 'L. Author',
                'publisher': 'Fantasy Pages',
                'page_count': 144,
            },
            {
                'sku': 'BOOK-005',
                'name': 'Worldbuilding Campaign Guide',
                'category': 'campaign-guides',
                'description': 'A demo guide to designing fantasy worlds and campaign settings.',
                'price': '27.00',
                'stock': 12,
                'kind': 'book',
                'author': 'R. Designer',
                'publisher': 'Adventure Press',
                'page_count': 200,
            },
            {
                'sku': 'BOOK-006',
                'name': 'Dungeon Master Planning Journal',
                'category': 'campaign-guides',
                'description': 'A planning journal for organising sessions and campaign notes.',
                'price': '17.00',
                'stock': 22,
                'kind': 'book',
                'author': 'Demo Publishing Team',
                'publisher': 'Fantasy Pages',
                'page_count': 100,
            },
        ]



        for item in products:

            product, created = Product.objects.update_or_create(
                sku=item['sku'],
                defaults={
                    'name': item['name'],
                    'slug': slugify(item['name']),
                    'category': categories[item['category']],
                    'description': item['description'],
                    'price': Decimal(item['price']),
                    'stock': item['stock'],
                    'is_active': True,
                }
            )

            if item['kind'] == 'dice':

                DiceDetails.objects.update_or_create(
                    product=product,
                    defaults={
                        'sides': item['sides'],
                        'material': item['material'],
                        'number_of_dice': item['number_of_dice'],
                    }
                )

            elif item['kind'] == 'miniature':

                MiniatureDetails.objects.update_or_create(
                    product=product,
                    defaults={
                        'material': item['material'],
                        'scale': item['scale'],
                        'is_painted': item['is_painted'],
                    }
                )

            elif item['kind'] == 'book':

                BookDetails.objects.update_or_create(
                    product=product,
                    defaults={
                        'author': item['author'],
                        'publisher': item['publisher'],
                        'isbn' : None,
                        'page_count': item['page_count'],
                    }
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'Shop populated successfully: '
                f'{Category.objects.count()} categories and '
                f'{Product.objects.count()} products in the database.'
            )
        )
