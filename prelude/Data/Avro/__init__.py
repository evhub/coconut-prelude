#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x624554c1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Avro/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro (the avro package): Apache Avro, whose values are written in few bytes,
with a schema that says what they are, and can be read with a newer or older one.

    data Person(name: str, age: int, email: str? = None)

    ada = Person("Ada", 36)
    decodeValue(Person, encodeValue(ada)) == Right(ada)

A container is a file of many values that has their schema in it:

    contents = unIO(encodeContainer(deflateCodec, [[ada, Person("Bo", 7)]]))
    list(decodeContainer(Person, contents)) == [Right(ada), Right(Person("Bo", 7))]
    list(decodeContainerWithEmbeddedSchema(T.Any, contents))[1]
    # Right({"name": "Bo", "age": 7, "email": None})

A type's schema is made from its annotations (see Data.Avro.HasAvroSchema), where
Haskell makes types from schemas; Data.Avro.Deriving writes the code of those.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from io import BytesIO as _BytesIO  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.Data.Avro.Codec import Codec  #26 (line in Coconut source)
from prelude.Data.Avro.Codec import bzip2Codec  #26 (line in Coconut source)
from prelude.Data.Avro.Codec import deflateCodec  #26 (line in Coconut source)
from prelude.Data.Avro.Codec import nullCodec  #26 (line in Coconut source)
from prelude.Data.Avro.Codec import xzCodec  #26 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import FromAvro  #27 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import fromAvro  #27 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import getValue  #27 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import readAvro  #27 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import InOption  #28 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import ToAvro  #28 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import toAvro  #28 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import writer  #28 (line in Coconut source)
from prelude.Data.Avro.HasAvroSchema import HasAvroSchema  #29 (line in Coconut source)
from prelude.Data.Avro.HasAvroSchema import schemaFor  #29 (line in Coconut source)
from prelude.Data.Avro.HasAvroSchema import schemaOf  #29 (line in Coconut source)
from prelude.Data.Avro.Internal.Container import decodeRawBlocks  #30 (line in Coconut source)
from prelude.Data.Avro.Internal.Container import extractContainerValues  #30 (line in Coconut source)
from prelude.Data.Avro.Internal.Container import extractContainerValuesBytes  #30 (line in Coconut source)
from prelude.Data.Avro.Internal.Container import newSyncBytes  #30 (line in Coconut source)
from prelude.Data.Avro.Internal.Container import packContainerBlocksWithSync  #30 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import FieldInfo  #34 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import avroNamed  #34 (line in Coconut source)
from prelude.Data.Avro.Schema.Deconflict import deconflict  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.ReadSchema import ReadSchema  #36 (line in Coconut source)
from prelude.Data.Avro.Schema.ReadSchema import fromSchema  #36 (line in Coconut source)
import prelude.Data.Avro.Schema.Schema as _Schema  #37 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Avro.Schema.Schema")  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import *  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Schema  #39 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import SchemaError  #39 (line in Coconut source)
from prelude.typevars import TypeForm  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def readSchemaFromSchema(schema: Schema) -> ReadSchema:  #43 (line in Coconut source)
    """
    readSchemaFromSchema :: Schema -> ReadSchema
    -- to read what was written with the same schema
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(fromSchema)(schema)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSchemaFromSchema)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def encodeValueWithSchema(schema: Schema, x: T.Any) -> bytes:  #51 (line in Coconut source)
    """
    encodeValueWithSchema :: ToAvro a => Schema -> a -> ByteString
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(toAvro)(schema, x)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeValueWithSchema)  #51 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def encodeValue(x: T.Any) -> bytes:  #58 (line in Coconut source)
    """
    encodeValue :: (HasAvroSchema a, ToAvro a) => a -> ByteString
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(toAvro)(schemaOf(x), x)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeValue)  #58 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def decodeValueWithSchema(  #65 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #66 (line in Coconut source)
    schema: ReadSchema,  #67 (line in Coconut source)
    contents: bytes  #68 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_0]:  #69 (line in Coconut source)
    """
    decodeValueWithSchema :: FromAvro a => ReadSchema -> ByteString -> Either String a
    """  #72 (line in Coconut source)
    try:  #73 (line in Coconut source)
        return Right(readAvro(tp, getValue(schema)(_BytesIO(contents))))  #74 (line in Coconut source)
    except SchemaError as problem:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(problem))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeValueWithSchema)  #65 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def decodeValue(tp: TypeForm[_coconut_typevar_A_1], contents: bytes) -> Either[str, _coconut_typevar_A_1]:  #79 (line in Coconut source)
    """
    decodeValue :: (HasAvroSchema a, FromAvro a) => ByteString -> Either String a
    -- something that was written with the type's own schema. If it may have been
    --  another one, use deconflict and decodeValueWithSchema
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(decodeValueWithSchema)(tp, fromSchema(schemaFor(tp)), contents)  #85 (line in Coconut source)


# Containers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeValue)  #79 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def encodeContainer(codec: Codec, blocks: _coconut.typing.Iterable[_coconut.typing.Sequence[T.Any]]) -> IO[bytes]:  #91 (line in Coconut source)
    """
    encodeContainer :: (HasAvroSchema a, ToAvro a) => Codec -> [[a]] -> IO ByteString
    -- the schema is that of the first value, so that there has to be one
    """  #95 (line in Coconut source)
    listed = list(blocks)  #96 (line in Coconut source)
    _coconut_case_match_to_0 = list(flatten(listed))[:1]  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #98 (line in Coconut source)
        _coconut_match_set_name_first = _coconut.unmatched  #98 (line in Coconut source)
        first = _coconut.unmatched  #98 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #98 (line in Coconut source)
        _coconut_match_set_name_first = _coconut_case_match_to_0[0]  #98 (line in Coconut source)
        _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        first = _coconut_match_set_name_first  #98 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #98 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [first]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return _coconut_tail_call_of(encodeContainerWithSchema)(codec, schemaOf(first), listed)  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        raise SchemaError(  #101 (line in Coconut source)
            "encodeContainer needs a value; use encodeContainerWithSchema")  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeContainer)  #91 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def encodeContainerWithSchema(  #106 (line in Coconut source)
    codec: Codec,  #107 (line in Coconut source)
    schema: Schema,  #108 (line in Coconut source)
    blocks: _coconut.typing.Iterable[_coconut.typing.Sequence[T.Any]]  #109 (line in Coconut source)
    ) -> IO[bytes]:  #110 (line in Coconut source)
    """
    encodeContainerWithSchema :: ToAvro a => Codec -> Schema -> [[a]] -> IO ByteString
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(newSyncBytes.__fmap__)(_coconut_complex_partial(encodeContainerWithSync, {0: codec, 1: schema, 3: blocks}, 4, ()))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeContainerWithSchema)  #106 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def encodeContainerWithSync(  #117 (line in Coconut source)
    codec: Codec,  #118 (line in Coconut source)
    schema: Schema,  #119 (line in Coconut source)
    sync: bytes,  #120 (line in Coconut source)
    blocks: _coconut.typing.Iterable[_coconut.typing.Sequence[T.Any]]  #121 (line in Coconut source)
    ) -> bytes:  #122 (line in Coconut source)
    """
    encodeContainerWithSync :: ToAvro a => Codec -> Schema -> ByteString -> [[a]] -> ByteString
    """  #125 (line in Coconut source)
    _coconut_where_write_0 = writer(schema)  #127 (line in Coconut source)
    _coconut_where_packed_0 = lambda xs: (len(xs), b"".join([_coconut_where_write_0(x) for x in xs]))  #128 (line in Coconut source)


    return _coconut_tail_call_of(packContainerBlocksWithSync)(codec, schema, sync, map(_coconut_where_packed_0, blocks))  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeContainerWithSync)  #117 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #131 (line in Coconut source)
if TYPE_CHECKING:  #131 (line in Coconut source)
    Results = _coconut.TypeAliasType("Results", 'T.Iterator[Either[str, _coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    Results = _coconut_type_alias('Results', 'T.Iterator[Either[str, _coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #131 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def decodeContainer(tp: TypeForm[_coconut_typevar_A_3], contents: bytes) -> Results[_coconut_typevar_A_3]:  #134 (line in Coconut source)
    """
    decodeContainer :: (HasAvroSchema a, FromAvro a) => ByteString -> [Either String a]
    -- a container's values, with the type's schema as the reader's. They end with the
    --  first thing that's wrong, if there is one
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(decodeContainerWithReaderSchema)(tp, schemaFor(tp), contents)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeContainer)  #134 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def decodeContainerWithEmbeddedSchema(  #143 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4],  #144 (line in Coconut source)
    contents: bytes  #145 (line in Coconut source)
    ) -> Results[_coconut_typevar_A_4]:  #146 (line in Coconut source)
    """
    decodeContainerWithEmbeddedSchema :: FromAvro a => ByteString -> [Either String a]
    -- with only the schema that's in the container. T.Any reads anything
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(tp, _coconut_base_compose(fromSchema, (Right, 0, False)), contents)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeContainerWithEmbeddedSchema)  #143 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def decodeContainerWithReaderSchema(  #154 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #155 (line in Coconut source)
    schema: Schema,  #156 (line in Coconut source)
    contents: bytes  #157 (line in Coconut source)
    ) -> Results[_coconut_typevar_A_5]:  #158 (line in Coconut source)
    """
    decodeContainerWithReaderSchema :: FromAvro a => Schema -> ByteString -> [Either String a]
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(tp, _coconut_complex_partial(deconflict, {1: schema}, 2, ()), contents)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeContainerWithReaderSchema)  #154 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def _decoded(  #165 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6],  #166 (line in Coconut source)
    choose: _coconut.typing.Callable[[Schema], Either[str, ReadSchema]],  #167 (line in Coconut source)
    contents: bytes  #168 (line in Coconut source)
    ) -> Results[_coconut_typevar_A_6]:  #169 (line in Coconut source)
    _coconut_case_match_to_1 = extractContainerValues(  #170 (line in Coconut source)
        choose, lambda schema: _coconut_base_compose(getValue(schema), (_coconut_partial(readAvro, tp), 0, False)), contents)  #171 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #173 (line in Coconut source)
        _coconut_match_set_name_values = _coconut.unmatched  #173 (line in Coconut source)
        values = _coconut.unmatched  #173 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #173 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #173 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #173 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #173 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_1[1]  #173 (line in Coconut source)
                _coconut_case_match_check_1 = True  #173 (line in Coconut source)
    if _coconut_case_match_check_1:  #173 (line in Coconut source)
        values = _coconut_match_set_name_values  #173 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #173 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, values))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #173 (line in Coconut source)
        return values  #174 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #175 (line in Coconut source)
        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #175 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #175 (line in Coconut source)
            problem = _coconut.unmatched  #175 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #175 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #175 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_2[0]  #175 (line in Coconut source)
                _coconut_case_match_check_1 = True  #175 (line in Coconut source)
        if _coconut_case_match_check_1:  #175 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #175 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #175 (line in Coconut source)
            return _coconut_tail_call_of(iter)([Left(problem),])  #176 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #170 (line in Coconut source)
                _coconut.match_already_handled()  #170 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #170 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #170 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_1))[0]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #170 (line in Coconut source)
                    _coconut.match_already_handled()  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #170 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #170 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #165 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def decodeContainerValuesBytes(  #179 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #180 (line in Coconut source)
    schema: Schema,  #181 (line in Coconut source)
    contents: bytes  #182 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[Schema, Results[(_coconut.typing.Tuple[_coconut_typevar_A_7, bytes])]])]:  #183 (line in Coconut source)
    """
    decodeContainerValuesBytes :: FromAvro a => Schema -> ByteString -> Either String (Schema, [Either String (a, ByteString)])
    -- a container's schema, and its values with each one's bytes
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(extractContainerValuesBytes)(_coconut_complex_partial(  #188 (line in Coconut source)
        deconflict, {1: schema}, 2, ()), lambda inner: _coconut_base_compose(getValue(inner), (_coconut_partial(readAvro, tp), 0, False)), contents)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeContainerValuesBytes)  #179 (line in Coconut source)


__all__ = [  #193 (line in Coconut source)
    "FromAvro",  #194 (line in Coconut source)
    "fromAvro",  #195 (line in Coconut source)
    "ToAvro",  #196 (line in Coconut source)
    "toAvro",  #197 (line in Coconut source)
    "InOption",  #198 (line in Coconut source)
    "HasAvroSchema",  #199 (line in Coconut source)
    "schemaFor",  #200 (line in Coconut source)
    "schemaOf",  #201 (line in Coconut source)
    "avroNamed",  #202 (line in Coconut source)
    "FieldInfo",  #203 (line in Coconut source)
    "Codec",  #204 (line in Coconut source)
    "nullCodec",  #205 (line in Coconut source)
    "deflateCodec",  #206 (line in Coconut source)
    "bzip2Codec",  #207 (line in Coconut source)
    "xzCodec",  #208 (line in Coconut source)
    "ReadSchema",  #209 (line in Coconut source)
    "deconflict",  #210 (line in Coconut source)
    "readSchemaFromSchema",  #211 (line in Coconut source)
    "encodeValue",  #212 (line in Coconut source)
    "encodeValueWithSchema",  #213 (line in Coconut source)
    "decodeValue",  #214 (line in Coconut source)
    "decodeValueWithSchema",  #215 (line in Coconut source)
    "newSyncBytes",  #216 (line in Coconut source)
    "Results",  #217 (line in Coconut source)
    "encodeContainer",  #218 (line in Coconut source)
    "encodeContainerWithSchema",  #219 (line in Coconut source)
    "encodeContainerWithSync",  #220 (line in Coconut source)
    "decodeContainer",  #221 (line in Coconut source)
    "decodeContainerWithEmbeddedSchema",  #222 (line in Coconut source)
    "decodeContainerWithReaderSchema",  #223 (line in Coconut source)
    "decodeContainerValuesBytes",  #224 (line in Coconut source)
    "decodeRawBlocks"]  #225 (line in Coconut source)
__all__.extend(_Schema.__all__)  # NOQA (re-exported; pyright reads this form)  #227 (line in Coconut source)
