# The COPYRIGHT file at the top level of this repository contains the full
# copyright notices and license terms.
from trytond.model import ModelView, ModelSQL, fields, ModelSingleton
from trytond.transaction import Transaction
from trytond.pyson import Id


class Configuration(ModelSingleton, ModelSQL, ModelView):
    'Quality configuration'
    __name__ = 'quality.configuration'

    allowed_documents = fields.One2Many('quality.configuration.line',
        'configuration', 'Documents with Quality Control')


class ConfigurationLine(ModelSQL, ModelView):
    'Quality Configuration Model'
    __name__ = 'quality.configuration.line'

    company = fields.Many2One('company.company', 'Company', required=True)
    quality_sequence = fields.Many2One('ir.sequence',
            'Quality Sequence',
            domain=[
            ('sequence_type', '=', Id('quality_control',
                    'sequence_type_quality')),
            ],
            required=True)
    document = fields.Many2One('ir.model', 'Document', required=True)
    configuration = fields.Many2One('quality.configuration', 'Configuration')

    @staticmethod
    def default_company():
        """ Return default company value, context setted for company field """
        return Transaction().context.get('company')

    def get_rec_name(self, name):
        parts = []
        if self.document:
            parts.append(self.document.rec_name)
        if self.quality_sequence:
            parts.append(self.quality_sequence.rec_name)
        return ' — '.join(parts) or super().get_rec_name(name)

    @classmethod
    def search_rec_name(cls, name, clause):
        operator = 'AND' if clause[1].startswith(('!', 'not ')) else 'OR'
        return [operator,
            ('document.rec_name', *clause[1:]),
            ('quality_sequence.rec_name', *clause[1:]),
            ]
