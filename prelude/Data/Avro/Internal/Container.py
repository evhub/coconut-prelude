#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93f6a7eb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Avro/Internal/Container.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro.Internal.Container (the avro package): files that hold many values, in
blocks that can be compressed, with their schema before them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from io import BytesIO as _BytesIO  #6 (line in Coconut source)
from os import urandom as _urandom  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Data.Aeson import encode  #12 (line in Coconut source)
from prelude.Data.Avro.Codec import Codec  #13 (line in Coconut source)
from prelude.Data.Avro.Codec import parseCodec  #13 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import exactly  #14 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import get_blocks  #14 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import get_bytes  #14 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import get_long  #14 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import get_string  #14 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import put_long  #17 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import toAvro  #17 (line in Coconut source)
from prelude.Data.Avro.Schema.ReadSchema import ReadSchema  #18 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Bytes  #19 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Map  #19 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Schema  #19 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import SchemaError  #19 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import parseSchema  #19 (line in Coconut source)

nrSyncBytes: int = 16  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
_MAGIC = b"Obj\x01"  #22 (line in Coconut source)


class ContainerHeader(_coconut.NamedTuple("ContainerHeader", [("syncBytes", 'bytes'), ("codec", 'Codec'), ("containedSchema", 'Schema')])):  #25 (line in Coconut source)
    """
    data ContainerHeader
    """  #28 (line in Coconut source)


    # newSyncBytes :: IO ByteString
    # -- random bytes, which are after each block of a container
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('syncBytes', 'codec', 'containedSchema')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        syncBytes: bytes  #25 (line in Coconut source)
        codec: Codec  #25 (line in Coconut source)
        containedSchema: Schema  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (syncBytes, codec, containedSchema,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('syncBytes', 'codec', 'containedSchema'))  #25 (line in Coconut source)

newSyncBytes: IO[bytes] = IO(lambda: _urandom(nrSyncBytes))  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)

def right(result: Either[str, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #36 (line in Coconut source)
    _coconut_case_match_to_0 = result  #37 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #38 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #38 (line in Coconut source)
        x = _coconut.unmatched  #38 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #38 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #38 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #38 (line in Coconut source)
            _coconut_case_match_check_0 = True  #38 (line in Coconut source)
    if _coconut_case_match_check_0:  #38 (line in Coconut source)
        x = _coconut_match_set_name_x  #38 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #38 (line in Coconut source)
        return x  #39 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #40 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #40 (line in Coconut source)
            problem = _coconut.unmatched  #40 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #40 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #40 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_1[0]  #40 (line in Coconut source)
                _coconut_case_match_check_0 = True  #40 (line in Coconut source)
        if _coconut_case_match_check_0:  #40 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #40 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #40 (line in Coconut source)
            raise SchemaError(problem)  #41 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #37 (line in Coconut source)
        if TYPE_CHECKING:  #37 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #37 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #37 (line in Coconut source)
                _coconut.match_already_handled()  #37 (line in Coconut source)
            else:  #37 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #37 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #37 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #37 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #36 (line in Coconut source)


def getContainerHeader(source: _BytesIO) -> ContainerHeader:  #44 (line in Coconut source)
    """
    getContainerHeader :: Get ContainerHeader
    """  #47 (line in Coconut source)
    if source.read(len(_MAGIC)) != _MAGIC:  #48 (line in Coconut source)
        raise SchemaError("this isn't a container of Avro's")  #49 (line in Coconut source)
    metadata = dict(get_blocks(lambda s: (get_string(s), get_bytes(s)), source))  #50 (line in Coconut source)
    sync = exactly(nrSyncBytes, source)  #51 (line in Coconut source)
    if "avro.schema" not in metadata:  #52 (line in Coconut source)
        raise SchemaError("this container has no schema")  #53 (line in Coconut source)
    return ContainerHeader(  #54 (line in Coconut source)
        sync,  #55 (line in Coconut source)
        right(parseCodec(metadata.get("avro.codec", b"null").decode("latin-1"))),  #56 (line in Coconut source)
        right(parseSchema(metadata["avro.schema"])))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getContainerHeader)  #44 (line in Coconut source)


def _get_block(header: ContainerHeader, source: _BytesIO) -> (_coconut.typing.Tuple[int, bytes]):  #61 (line in Coconut source)
    size = get_long(source)  #62 (line in Coconut source)
    compressed = get_bytes(source)  #63 (line in Coconut source)
    if exactly(nrSyncBytes, source) != header.syncBytes:  #64 (line in Coconut source)
        raise SchemaError("a block doesn't end with the container's sync bytes")  #65 (line in Coconut source)
    try:  #66 (line in Coconut source)
        return size, header.codec.codecDecompress(compressed)  #67 (line in Coconut source)
    except Exception as problem:  #68 (line in Coconut source)
        raise SchemaError(f"can't decompress a block: {problem}") from problem  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_block)  #61 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)

def _until_wrong(items: T.Iterator[_coconut_typevar_A_1]) -> T.Iterator[Either[str, _coconut_typevar_A_1]]:  #72 (line in Coconut source)
    """Each item, and then what's wrong, if something is."""  #73 (line in Coconut source)
    try:  #74 (line in Coconut source)
        yield from map(Right, items)  #75 (line in Coconut source)
    except SchemaError as problem:  #76 (line in Coconut source)
        yield Left(str(problem))  #77 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_wrong)  #72 (line in Coconut source)


def _blocks(header: ContainerHeader, source: _BytesIO) -> T.Iterator[(_coconut.typing.Tuple[int, bytes])]:  #80 (line in Coconut source)
    """All of the blocks, up to the end of the file."""  #81 (line in Coconut source)
    return map(  #82 (line in Coconut source)
        lambda _: _get_block(header, source),  #83 (line in Coconut source)
        iter(lambda: source.tell() < len(source.getbuffer()), False))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def decodeRawBlocks(  #88 (line in Coconut source)
    contents: bytes  #89 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[Schema, T.Iterator[Either[str, (_coconut.typing.Tuple[int, bytes])]]])]:  #90 (line in Coconut source)
    """
    decodeRawBlocks :: ByteString -> Either String (Schema, [Either String (Int, ByteString)])
    -- how many values there are in each block, and their bytes
    """  #94 (line in Coconut source)
    source = _BytesIO(contents)  #95 (line in Coconut source)
    try:  #96 (line in Coconut source)
        header = getContainerHeader(source)  #97 (line in Coconut source)
    except SchemaError as problem:  #98 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(problem))  #99 (line in Coconut source)
    return _coconut_tail_call_of(Right)((header.containedSchema, _until_wrong(_blocks(header, source))))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeRawBlocks)  #88 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def extractContainerValues(  #103 (line in Coconut source)
    deconflict: _coconut.typing.Callable[[Schema], Either[str, ReadSchema]],  #104 (line in Coconut source)
    get: _coconut.typing.Callable[[ReadSchema], _coconut.typing.Callable[[_BytesIO], _coconut_typevar_A_2]],  #105 (line in Coconut source)
    contents: bytes  #106 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[Schema, T.Iterator[Either[str, _coconut_typevar_A_2]]])]:  #107 (line in Coconut source)
    """
    extractContainerValues :: (Schema -> Either String schema) -> (schema -> Get a) -> ByteString -> Either String (Schema, [Either String a])
    -- the values up to the first one that's wrong, and what's wrong with it
    """  #111 (line in Coconut source)
    source = _BytesIO(contents)  #112 (line in Coconut source)
    try:  #113 (line in Coconut source)
        header = getContainerHeader(source)  #114 (line in Coconut source)
        read = get(right(deconflict(header.containedSchema)))  #115 (line in Coconut source)
    except SchemaError as problem:  #116 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(problem))  #117 (line in Coconut source)

    def values_in(size: int, block: bytes) -> T.Iterator[_coconut_typevar_A_2]:  #119 (line in Coconut source)
        inside = _BytesIO(block)  #120 (line in Coconut source)
        yield from (read(inside) for _ in range(size))  #121 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(values_in, None, lambda: {"int": lambda: int, "bytes": lambda: bytes, "T": lambda: T, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #119 (line in Coconut source)


    return _coconut_tail_call_of(Right)((  #123 (line in Coconut source)
        header.containedSchema,  #124 (line in Coconut source)
        _until_wrong(iter(flatten(  #125 (line in Coconut source)
            (values_in(*block) for block in _blocks(header, source)))))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractContainerValues)  #103 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def extractContainerValuesBytes(  #131 (line in Coconut source)
    deconflict: _coconut.typing.Callable[[Schema], Either[str, ReadSchema]],  #132 (line in Coconut source)
    get: _coconut.typing.Callable[[ReadSchema], _coconut.typing.Callable[[_BytesIO], _coconut_typevar_A_3]],  #133 (line in Coconut source)
    contents: bytes  #134 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[Schema, T.Iterator[Either[str, (_coconut.typing.Tuple[_coconut_typevar_A_3, bytes])]]])]:  #135 (line in Coconut source)
    """
    extractContainerValuesBytes :: (Schema -> Either String schema) -> (schema -> Get a) -> ByteString -> Either String (Schema, [Either String (a, ByteString)])
    -- each value with its bytes
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(extractContainerValues)(deconflict, lambda schema: _coconut_partial(_with_bytes, get(schema)), contents)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractContainerValuesBytes)  #131 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #143 (line in Coconut source)

def _with_bytes(read: _coconut.typing.Callable[[_BytesIO], _coconut_typevar_A_4], source: _BytesIO) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, bytes]):  #143 (line in Coconut source)
    start = source.tell()  #144 (line in Coconut source)
    x = read(source)  #145 (line in Coconut source)
    return x, source.getvalue()[start:source.tell()]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_bytes)  #143 (line in Coconut source)


def containerHeaderWithSync(codec: Codec, schema: Schema, sync: bytes) -> bytes:  #149 (line in Coconut source)
    """
    containerHeaderWithSync :: Codec -> Schema -> ByteString -> Builder
    """  #152 (line in Coconut source)
    return _MAGIC + toAvro(Map(Bytes()), {  #153 (line in Coconut source)
        "avro.schema": encode(schema), "avro.codec": codec.codecName.encode("ascii")  #154 (line in Coconut source)
        }) + sync  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(containerHeaderWithSync)  #149 (line in Coconut source)


def packContainerBlocksWithSync(  #158 (line in Coconut source)
    codec: Codec,  #159 (line in Coconut source)
    schema: Schema,  #160 (line in Coconut source)
    sync: bytes,  #161 (line in Coconut source)
    blocks: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, bytes])]  #162 (line in Coconut source)
    ) -> bytes:  #163 (line in Coconut source)
    """
    packContainerBlocksWithSync :: Codec -> Schema -> ByteString -> [(Int, ByteString)] -> ByteString
    """  #166 (line in Coconut source)
    return containerHeaderWithSync(codec, schema, sync) + b"".join([  #167 (line in Coconut source)
        put_long(size) + put_long(len(compressed)) + compressed + sync  #168 (line in Coconut source)
        for size, block in blocks  #169 (line in Coconut source)
        for compressed in (codec.codecCompress(block),)])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packContainerBlocksWithSync)  #158 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def packContainerBlocks(  #174 (line in Coconut source)
    codec: Codec,  #175 (line in Coconut source)
    schema: Schema,  #176 (line in Coconut source)
    blocks: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, bytes])]  #177 (line in Coconut source)
    ) -> IO[bytes]:  #178 (line in Coconut source)
    """
    packContainerBlocks :: Codec -> Schema -> [(Int, ByteString)] -> IO ByteString
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(newSyncBytes.__fmap__)(_coconut_complex_partial(packContainerBlocksWithSync, {0: codec, 1: schema, 3: blocks}, 4, ()))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packContainerBlocks)  #174 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def packContainerValuesWithSync(  #185 (line in Coconut source)
    codec: Codec,  #186 (line in Coconut source)
    schema: Schema,  #187 (line in Coconut source)
    sync: bytes,  #188 (line in Coconut source)
    blocks: _coconut.typing.Iterable[_coconut.typing.Sequence[bytes]]  #189 (line in Coconut source)
    ) -> bytes:  #190 (line in Coconut source)
    """
    packContainerValuesWithSync :: Codec -> Schema -> ByteString -> [[ByteString]] -> ByteString
    -- of values that have been written already
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(packContainerBlocksWithSync)(  #195 (line in Coconut source)
        codec, schema, sync, ((len(values), b"".join(values)) for values in blocks))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packContainerValuesWithSync)  #185 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def packContainerValues(codec: Codec, schema: Schema, blocks: _coconut.typing.Iterable[_coconut.typing.Sequence[bytes]]) -> IO[bytes]:  #200 (line in Coconut source)
    """
    packContainerValues :: Codec -> Schema -> [[ByteString]] -> IO ByteString
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(newSyncBytes.__fmap__)(_coconut_complex_partial(packContainerValuesWithSync, {0: codec, 1: schema, 3: blocks}, 4, ()))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packContainerValues)  #200 (line in Coconut source)


__all__ = [  #207 (line in Coconut source)
    "nrSyncBytes",  #208 (line in Coconut source)
    "ContainerHeader",  #209 (line in Coconut source)
    "newSyncBytes",  #210 (line in Coconut source)
    "getContainerHeader",  #211 (line in Coconut source)
    "decodeRawBlocks",  #212 (line in Coconut source)
    "extractContainerValues",  #213 (line in Coconut source)
    "extractContainerValuesBytes",  #214 (line in Coconut source)
    "containerHeaderWithSync",  #215 (line in Coconut source)
    "packContainerBlocksWithSync",  #216 (line in Coconut source)
    "packContainerBlocks",  #217 (line in Coconut source)
    "packContainerValuesWithSync",  #218 (line in Coconut source)
    "packContainerValues"]  #219 (line in Coconut source)
