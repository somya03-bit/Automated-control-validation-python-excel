from . import email_extraction, zip_extraction, tcp_data_cleaning
from . import commission_processing, service_charge_processing
from . import configuration_validation, report_distribution

def main():
    email_extraction.run()
    zip_extraction.run()
    tcp_data_cleaning.run()
    commission_processing.run()
    service_charge_processing.run()
    report = configuration_validation.run()
    report_distribution.run(report)

if __name__ == '__main__':
    main()
