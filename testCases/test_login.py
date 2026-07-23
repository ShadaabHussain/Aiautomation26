import pytest
from pageObjects.LoginPage import Login
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen

class Test_001_Login:
    baseurl = ReadConfig.getApplicationURL()
    username = ReadConfig.getUsername()
    password = ReadConfig.getPassword()
    logger = LogGen.loggen()

    @pytest.mark.regression
    def test_homePageTitle(self,setup):
        self.logger.info("********************* Test_001_Login *********************")
        self.logger.info("********************* Verify Home Page Title  *********************")

        self.driver = setup
        self.driver.get(self.baseurl)
        act_title = self.driver.title
        if act_title =='Your store. Login':
            assert True
            self.driver.close()
            self.logger.info("********************* Home Page Title Test is Pass *********************")

        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_homePageTitle.png")
            self.driver.close()
            self.logger.error("********************* Home Page Title Test is Failed *********************")
            assert False

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_login(self,setup):
            self.logger.info("********************* verifying Login Test  *********************")
            self.driver = setup
            self.driver.get(self.baseurl)
            self.lp =Login(self.driver)
            self.lp.setUsername(self.username)
            self.lp.setPassword(self.password)
            self.lp.ClickLogin()
            act_title =self.driver.title
            if act_title=="Dashboard / nopCommerce administration":
                assert True
                self.logger.info("*********************Login Test is Pass *********************")
                self.driver.close()

            else:
                self.driver.save_screenshot(".\\Screenshots\\" + "test_login.png")
                self.driver.close()
                self.logger.error("********************* Login Test is Failed *********************")
                assert False
