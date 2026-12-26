# -*- coding: utf-8 -*-


from openfisca_data_manager.core.dataset import SurveyCollection
from openfisca_data_manager.config.paths import (
    default_config_files_directory as config_files_directory,
)


year = 2008
bdf_survey_collection = SurveyCollection.load(
    collection = 'enquete_transports', config_files_directory = config_files_directory
    )
survey = bdf_survey_collection.get_survey('enquete_transports_{}'.format(year))
menage_transports = survey.get_values(table = 'q_menage')
