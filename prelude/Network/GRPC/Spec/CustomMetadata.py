#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2e8d1ad8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/GRPC/Spec/CustomMetadata.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Spec.CustomMetadata (the grpc-spec package): what a request or a
response can say besides its messages.

    CustomMetadata("x-request-id", b"17")
    CustomMetadata("x-signature-bin", b"\\x00\\xff")

A name that ends in "-bin" can have any bytes as its value; otherwise they're
printable ASCII. Anything else is an error here, and the "safe" functions give
Nothing for it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import base64 as _base64  #13 (line in Coconut source)
import binascii as _binascii  #14 (line in Coconut source)
import re as _re  #15 (line in Coconut source)

from prelude.base.types import Either  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Left  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #19 (line in Coconut source)


#: type HeaderName = BinaryHeader | AsciiHeader   (which one is, here, up to how it ends)
if TYPE_CHECKING:  #23 (line in Coconut source)
    HeaderName = _coconut.TypeAliasType("HeaderName", 'str')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    HeaderName = _coconut_type_alias('HeaderName', 'str', _coconut.globals())  #23 (line in Coconut source)


_RESERVED = ("user-agent", "content-type", "te", "trailer")  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def isBinaryHeader(name: HeaderName) -> bool:  #28 (line in Coconut source)
    """Whether a header's value can be any bytes, which are sent in base 64."""  #29 (line in Coconut source)
    return _coconut_tail_call_of(name.endswith)("-bin")  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isBinaryHeader)  #28 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def safeHeaderName(name: str) -> Maybe[HeaderName]:  #33 (line in Coconut source)
    """
    safeHeaderName :: ByteString -> Maybe HeaderName
    -- unless it has other characters than small letters, digits, _, -, and .,
    --  or it's one of gRPC's or HTTP's own
    """  #38 (line in Coconut source)
    _coconut_where_isValid_0 = (  #40 (line in Coconut source)
        _re.fullmatch(r"[0-9a-z_.-]+", name) is not None  #41 (line in Coconut source)
        and not name.startswith("grpc-")  #42 (line in Coconut source)
        and name not in _RESERVED)  #43 (line in Coconut source)


    if _coconut_where_isValid_0:  #39 (line in Coconut source)
        return _coconut_tail_call_of(Just)(name)  #39 (line in Coconut source)
    return nothing  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeHeaderName)  #33 (line in Coconut source)


def isValidAsciiValue(value: bytes) -> bool:  #47 (line in Coconut source)
    """
    isValidAsciiValue :: ByteString -> Bool
    """  #50 (line in Coconut source)
    return all((0x20 <= c <= 0x7E for c in value))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidAsciiValue)  #47 (line in Coconut source)


def _problem(name: str, value: bytes) -> _coconut.typing.Optional[str]:  #54 (line in Coconut source)
    return (f"Invalid header name: {name!r}" if safeHeaderName(name) == nothing  #55 (line in Coconut source)
        else f"Invalid ASCII header: {value!r}"  #56 (line in Coconut source)
        if not isBinaryHeader(name) and not isValidAsciiValue(value)  #57 (line in Coconut source)
        else None)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_problem)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _kept(name: str, value: bytes) -> bytes:  #62 (line in Coconut source)
    if isBinaryHeader(name):  #63 (line in Coconut source)
        return value  #63 (line in Coconut source)
    return _coconut_tail_call_of(value.strip)(b" ")  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept)  #62 (line in Coconut source)


class CustomMetadata(_coconut.NamedTuple("CustomMetadata", [("customMetadataName", 'HeaderName'), ("customMetadataValue", 'bytes')])):  #67 (line in Coconut source)
    """
    data CustomMetadata = CustomMetadata {
        customMetadataName :: HeaderName,
        customMetadataValue :: ByteString
    }
    -- spaces around an ASCII value aren't part of it
    """  #74 (line in Coconut source)

    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('customMetadataName', 'customMetadataValue')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        customMetadataName: HeaderName  #67 (line in Coconut source)
        customMetadataValue: bytes  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (customMetadataName, customMetadataValue,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

    @_coconut_tco  #76 (line in Coconut source)
    def __new__(  #76 (line in Coconut source)
        cls,  #77 (line in Coconut source)
        customMetadataName: HeaderName,  #78 (line in Coconut source)
        customMetadataValue: bytes  #79 (line in Coconut source)
        ) -> CustomMetadata:  #80 (line in Coconut source)
        problem = _problem(customMetadataName, customMetadataValue)  #81 (line in Coconut source)
        if problem is None:  # type: ignore  #82 (line in Coconut source)
            return makedata(cls, customMetadataName, _kept(customMetadataName, customMetadataValue))  # type: ignore  #82 (line in Coconut source)
        return _coconut_tail_call_of(error)(problem)  # type: ignore  #82 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('customMetadataName', 'customMetadataValue'))  # type: ignore  #82 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def safeCustomMetadata(name: HeaderName, value: bytes) -> Maybe[CustomMetadata]:  #91 (line in Coconut source)
    """
    safeCustomMetadata :: HeaderName -> ByteString -> Maybe CustomMetadata
    """  #94 (line in Coconut source)
    if _problem(name, value) is None:  #95 (line in Coconut source)
        return _coconut_tail_call_of(Just)(CustomMetadata(name, value))  #95 (line in Coconut source)
    return nothing  #95 (line in Coconut source)


# What's sent:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeCustomMetadata)  #91 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def buildBinaryValue(value: bytes) -> bytes:  #101 (line in Coconut source)
    """
    buildBinaryValue :: ByteString -> ByteString
    -- in base 64, without padding
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_base64.b64encode(value).rstrip)(b"=")  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildBinaryValue)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def parseBinaryValue(value: bytes) -> Either[str, bytes]:  #109 (line in Coconut source)
    """
    parseBinaryValue :: ByteString -> Either String ByteString
    -- with or without padding; values that were joined by a comma stay so
    """  #113 (line in Coconut source)
    try:  #114 (line in Coconut source)
        return Right(b",".join([  #115 (line in Coconut source)
            _base64.b64decode(part + b"=" * (-len(part) % 4), validate=True)  #116 (line in Coconut source)
            for part in value.split(b",")]))  #117 (line in Coconut source)
    except (_binascii.Error, ValueError) as err:  #119 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBinaryValue)  #109 (line in Coconut source)


def buildCustomMetadata(md: CustomMetadata) -> Header:  #123 (line in Coconut source)
    """
    buildCustomMetadata :: CustomMetadata -> Header
    """  #126 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_value_0 = md  #131 (line in Coconut source)


    return (  #127 (line in Coconut source)
        mk(_coconut_where_name_0.encode()),  #128 (line in Coconut source)
        buildBinaryValue(_coconut_where_value_0) if isBinaryHeader(_coconut_where_name_0) else _coconut_where_value_0)  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildCustomMetadata)  #123 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def parseCustomMetadata(header: Header) -> Either[str, CustomMetadata]:  #134 (line in Coconut source)
    """
    parseCustomMetadata :: Header -> Either String CustomMetadata
    """  #137 (line in Coconut source)
    _coconut_where_name_1 = header[0].foldedCase.decode("latin-1")  #141 (line in Coconut source)
    _coconut_where_value_1 = header[1]  #142 (line in Coconut source)


    return _coconut_tail_call_of((  #138 (line in Coconut source)
        parseBinaryValue(_coconut_where_value_1) if isBinaryHeader(_coconut_where_name_1) else Right(_coconut_where_value_1)  #139 (line in Coconut source)
        ).__bind__)(_coconut_partial(_checked, _coconut_where_name_1))  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseCustomMetadata)  #134 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _checked(name: str, value: bytes) -> Either[str, CustomMetadata]:  #145 (line in Coconut source)
    if (problem := _problem(name, value)) is None:  #147 (line in Coconut source)
        return _coconut_tail_call_of(Right)(CustomMetadata(name, value))  #146 (line in Coconut source)
    return _coconut_tail_call_of(Left)(problem)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #145 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "buildBinaryValue",  #153 (line in Coconut source)
    "buildCustomMetadata",  #154 (line in Coconut source)
    "CustomMetadata",  #155 (line in Coconut source)
    "HeaderName",  #156 (line in Coconut source)
    "isBinaryHeader",  #157 (line in Coconut source)
    "isValidAsciiValue",  #158 (line in Coconut source)
    "parseBinaryValue",  #159 (line in Coconut source)
    "parseCustomMetadata",  #160 (line in Coconut source)
    "safeCustomMetadata",  #161 (line in Coconut source)
    "safeHeaderName"]  #162 (line in Coconut source)
