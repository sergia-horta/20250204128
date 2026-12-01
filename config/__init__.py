# PyMySQL serve nu'udar MySQLdb, nune'e la presiza kompila mysqlclient iha Windows.
try:
    import pymysql

    pymysql.version_info = (2, 2, 1, "final", 0)
    pymysql.install_as_MySQLdb()
except ImportError:  # SQLite mode ka mysqlclient instalada ona
    pass
