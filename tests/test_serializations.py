import unittest
from pyorient.serializations import OrientSerialization
from pyorient.otypes import OrientBinaryObject, OrientRecord


class SerializationTestCase(unittest.TestCase):

    def test_binary_serializer(self):
        serializer = OrientSerialization.get_impl(OrientSerialization.Binary)
        content = 'Animal@name:"rat",specie:"rodent",out_Eat:%AQAAAAEADQAAAAAAAAAAAAAAAAAAAAAAAA==;'

        with self.assertRaises(NotImplementedError):
            serializer.decode(content)

        rec = OrientRecord({
            '__o_class': 'Animal',
            'name':'rat',
            'specie': 'rodent'
        })

        with self.assertRaises(NotImplementedError):
            serializer.encode(rec)


    def test_csv_decoding(self):
        serializer = OrientSerialization.get_impl(OrientSerialization.CSV)
        content = 'Animal@name:"rat",specie:"rodent",out_Eat:%AQAAAAEADQAAAAAAAAAAAAAAAAAAAAAAAA==;'
        _, record = serializer.decode(content)

        assert isinstance(record, dict)
        assert record['name'] == 'rat'
        assert isinstance(record['out_Eat'], OrientBinaryObject)

        # TODO: add several more complex tests to have more coverage

    def test_csv_encoding(self):
        rec = OrientRecord({
            '__o_class': 'Animal',
            'name':'rat',
            'specie': 'rodent'
        })
        serializer = OrientSerialization.get_impl(OrientSerialization.CSV)
        raw = serializer.encode(rec)
        assert raw.startswith('Animal@')
        assert 'name:"rat"' in raw
        assert 'specie:"rodent"' in raw

        # TODO: add several more complex tests to have more coverage

    def test_csv_escape(self):
        import pyorient
        DB = pyorient.OrientDB("localhost", 2424)
        DB.connect("root", "root")

        db_name = "test_escape"
        try:
            DB.db_drop(db_name)
        except pyorient.PyOrientCommandException as e:
            print(e)
        finally:
            db = DB.db_create(db_name, pyorient.DB_TYPE_GRAPH,
                              pyorient.STORAGE_TYPE_MEMORY)
            pass

        cluster_info = DB.db_open(
            db_name, "admin", "admin", pyorient.DB_TYPE_GRAPH, ""
        )

        cluster_id = DB.command( "CREATE CLASS MyModel EXTENDS V" )[0]

        data0 = {'key': '"""'}
        rid0 = DB.record_create( -1, {'@MyModel': data0} )._rid

        data1 = {'key': "'''"}
        rid1 = DB.record_create( -1, {'@MyModel': data1} )._rid

        data2 = {'key': '\\'}
        rid2 = DB.record_create( -1, {'@MyModel': data2} )._rid

        data3 = {'key': '\0'}
        rid3 = DB.record_create( -1, {'@MyModel': data3} )._rid

        data4 = {'key': '""'}
        rid4 = DB.record_create( -1, {'@MyModel': data4} )._rid

        data5 = {'key': '\'\'""\0 \\ execution'}
        rid5 = DB.record_create( -1, {'@MyModel': data5} )._rid

        rec0 = DB.record_load( rid0 )
        # assert rec0._class == "MyModel"
        assert rec0.oRecordData == data0

        rec1 = DB.record_load( rid1)
        # assert rec1._class == "MyModel"
        assert rec1.oRecordData == data1

        rec2 = DB.record_load( rid2)
        # assert rec2._class == "MyModel"
        assert rec2.oRecordData == data2

        rec3 = DB.record_load( rid3)
        # assert rec3._class == "MyModel"
        assert rec3.oRecordData == data3

        rec4 = DB.record_load( rid4)
        # assert rec4._class == "MyModel"
        assert rec4.oRecordData == data4

        rec5 = DB.record_load(rid5)
        # assert rec5._class == "MyModel"
        assert rec5.oRecordData == data5

