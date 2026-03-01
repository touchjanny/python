class Convert:
    @staticmethod
    def convert_c_to_f(celcius):
        fahrenheit = 9/5*celcius + 32
        print(f"{celcius} c={fahrenheit} F")
    # convert farenheit to celcuis
    @staticmethod
    def convert_f_to_c(fahrenheit):
        celcius=5/9*(fahrenheit-32)
        print(f"{fahrenheit}F ={celcius}C")

Convert.convert_c_to_f(28)
Convert.convert_f_to_c(72)
