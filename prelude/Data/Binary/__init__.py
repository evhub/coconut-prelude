#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x470f38c3

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/Binary/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Binary: encoding values as compact binary data and decoding them (the
binary package), in the same format as Haskell's. Data.Binary.Put and
Data.Binary.Get are for writing and reading other formats.

    encode([Just("a"), nothing])
    decode(T.List[Maybe[str]], encode([Just("a"), nothing])) == [Just("a"), nothing]

As with Data.Aeson, functions that decode take the type to decode. Types are
encoded as Haskell's instances encode the matching type:

    int                      Integer
    Data.Int's and .Word's   that many bytes, big-endian (Int is 64 bits)
    float                    Double (a decodeFloat pair)
    str, bytes               Text and ByteString: the size and then the bytes
    lists, tuple[A, ...],
     sets, mappings          the size and then the elements (in order)
    tuples, None             the elements, one after another
    unions and data types    the variant's number (if it has any siblings) and
                             then the fields, as an instance derived from
                             Generic does

A field of a data type is encoded as the type it's annotated with, so an int
in a field annotated Word8 takes one byte. Define __putBinary__(self),
returning a Put, and a static __getBinary__(*type_args), returning a Get, to
use another format for a type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import collections.abc as _abc  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)
from fractions import Fraction as _Fraction  #31 (line in Coconut source)

from prelude.base.instances import defines  #33 (line in Coconut source)
from prelude.base.instances import method  #33 (line in Coconut source)
from prelude.base.instances import noInstance  #33 (line in Coconut source)
from prelude.base.classes import mconcat  #34 (line in Coconut source)
from prelude.base.io import IO  #35 (line in Coconut source)
from prelude.base.num import decodeFloat  #36 (line in Coconut source)
from prelude.base.num import encodeFloat  #36 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import Nothing  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.base.types import Either  #37 (line in Coconut source)
from prelude.base.types import Left  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.typevars import TypeForm  #38 (line in Coconut source)
from prelude.util import type_parts  #39 (line in Coconut source)
from prelude.util import field_types  #39 (line in Coconut source)
from prelude.util import _union_of  #39 (line in Coconut source)
from prelude.util import _union_variants  #39 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #40 (line in Coconut source)
from prelude.Data.Binary.Get import getWord8  #40 (line in Coconut source)
from prelude.Data.Binary.Get import getInt32be  #40 (line in Coconut source)
from prelude.Data.Binary.Get import getInt64be  #40 (line in Coconut source)
from prelude.Data.Binary.Get import getWord64be  #40 (line in Coconut source)
from prelude.Data.Binary.Get import getByteString  #40 (line in Coconut source)
from prelude.Data.Binary.Get import runGet  #40 (line in Coconut source)
from prelude.Data.Binary.Get import runGetOrFail  #40 (line in Coconut source)
from prelude.Data.Binary.Get import _get_int  #40 (line in Coconut source)
from prelude.Data.Binary.Put import PutM  #51 (line in Coconut source)
from prelude.Data.Binary.Put import Put  #51 (line in Coconut source)
from prelude.Data.Binary.Put import asPutM  #51 (line in Coconut source)
from prelude.Data.Binary.Put import putWord8  #51 (line in Coconut source)
from prelude.Data.Binary.Put import putInt32be  #51 (line in Coconut source)
from prelude.Data.Binary.Put import putInt64be  #51 (line in Coconut source)
from prelude.Data.Binary.Put import putWord64be  #51 (line in Coconut source)
from prelude.Data.Binary.Put import putByteString  #51 (line in Coconut source)
from prelude.Data.Binary.Put import putBuilder  #51 (line in Coconut source)
from prelude.Data.Binary.Put import runPut  #51 (line in Coconut source)
from prelude.Data.ByteString.Builder import _fixed  #63 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #64 (line in Coconut source)
from prelude.Data.Int import FixedInt  #65 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #66 (line in Coconut source)
from prelude.Data.Sequence import Seq  #67 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #68 (line in Coconut source)
import prelude.Data.ByteString as _B  #69 (line in Coconut source)


# Encoding:


class _Format(_coconut.NamedTuple("_Format", [("put_method", 'str'), ("get_method", 'str'), ("name", 'str'), ("put_float", '_coconut.typing.Callable[[float], Put]'), ("get_float", 'Get[float]')])):  #75 (line in Coconut source)
    """
    What sets apart the encodings that share these instances (binary's and
    cereal's): the methods that a type can define, and how floats look.
    """  #85 (line in Coconut source)


    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('put_method', 'get_method', 'name', 'put_float', 'get_float')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        put_method: str  #75 (line in Coconut source)
        get_method: str  #75 (line in Coconut source)
        name: str  #75 (line in Coconut source)
        put_float: _coconut.typing.Callable[[float], Put]  #75 (line in Coconut source)
        get_float: Get[float]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (put_method, get_method, name, put_float, get_float,) = _coconut.data_field_getters(5)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('put_method', 'get_method', 'name', 'put_float', 'get_float'))  #75 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def put(x: T.Any, tp: T.Any=T.Any) -> Put:  #88 (line in Coconut source)
    """
    put :: Binary t => t -> Put
    -- encodes x as a tp (by default, as whatever type it is)
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_put)(_binary, x, tp)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _put(fmt: _Format, x: T.Any, tp: T.Any=T.Any) -> Put:  #96 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #98 (line in Coconut source)


    return _coconut_tail_call_of(_put_as)(fmt, _coconut_where_origin_0, _coconut_where_args_0, x)  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #96 (line in Coconut source)


def _is_class(origin: T.Any, *classes: T.Any) -> bool:  #101 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, classes)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #101 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _put_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #105 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #105 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_x_0 = x  #108 (line in Coconut source)
        if (defines)(_coconut_case_x_0, fmt.put_method):  #113 (line in Coconut source)
            return asPutM(method(_coconut_case_x_0, fmt.put_method)())  #114 (line in Coconut source)
        _coconut_case_origin_0 = origin  #115 (line in Coconut source)
        _coconut_case_x_1 = x  #115 (line in Coconut source)
        if _coconut_case_origin_0 is not type(_coconut_case_x_1) and (  #120 (line in Coconut source)
            not _is_class(_coconut_case_origin_0, object) or _coconut_case_origin_0 in (T.Any, object)):  #121 (line in Coconut source)
            return _put_as(fmt, type(_coconut_case_x_1), (), _coconut_case_x_1)  #122 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_case_x_2 = _coconut_sentinel  #123 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_1, FixedInt):  #123 (line in Coconut source)
            return putBuilder(_fixed(_coconut_case_origin_1._bits // 8, "big", _coconut_case_origin_1._signed, _coconut_case_x_2))  #124 (line in Coconut source)
        _coconut_case_item_0 = origin  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #125 (line in Coconut source)
            return putWord8(1 if _coconut_case_x_3 else 0)  #125 (line in Coconut source)
        _coconut_case_item_1 = origin  #126 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #126 (line in Coconut source)
            if -(2**31) <= _coconut_case_x_4 < 2**31:  #126 (line in Coconut source)
                return (_then)(putWord8(0), putInt32be(_coconut_case_x_4))  #126 (line in Coconut source)
        _coconut_case_item_2 = origin  #127 (line in Coconut source)
        if _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #127 (line in Coconut source)
            return (_then)((_then)(putWord8(1), putWord8(1 if _coconut_case_x_5 > 0 else 0xff)), _put_bytes(  #128 (line in Coconut source)
                abs(_coconut_case_x_5).to_bytes((_coconut_case_x_5.bit_length() + 7) // 8, "little")))  #129 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_case_x_6 = _coconut_sentinel  #131 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_2, Natural) and _coconut_case_x_6 < 2**64:  #136 (line in Coconut source)
            return (_then)(putWord8(0), putWord64be(int(_coconut_case_x_6)))  #137 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_x_7 = _coconut_sentinel  #138 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_3, Natural):  #138 (line in Coconut source)
            return (_then)(putWord8(1), _put_bytes(  #139 (line in Coconut source)
                int(_coconut_case_x_7).to_bytes((_coconut_case_x_7.bit_length() + 7) // 8, "little")))  #140 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_x_8 = _coconut_sentinel  #142 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_4, Fixed):  #142 (line in Coconut source)
            return _put(fmt, _coconut_case_x_8.__fromEnum__())  #142 (line in Coconut source)
        _coconut_case_item_3 = origin  #143 (line in Coconut source)
        if _coconut.bool():  #143 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #143 (line in Coconut source)
            return fmt.put_float(_coconut_case_x_9)  #143 (line in Coconut source)
        _coconut_case_item_4 = origin  #144 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #144 (line in Coconut source)
            return _put_bytes(_coconut_case_x_10.encode("utf-8"))  #144 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_x_11 = _coconut_sentinel  #145 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_5, (bytes, bytearray)):  #145 (line in Coconut source)
            return _put_bytes(bytes(_coconut_case_x_11))  #145 (line in Coconut source)
        if x is None:  #146 (line in Coconut source)
            return _putNothing  #146 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #147 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #147 (line in Coconut source)
            return putWord8(0)  #147 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #148 (line in Coconut source)
            _coconut_case_y_0 = _coconut_sentinel  #148 (line in Coconut source)
            return (_then)(putWord8(1), _put(fmt, _coconut_case_y_0, _arg(args, 0)))  #148 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #149 (line in Coconut source)
            l = _coconut_sentinel  #149 (line in Coconut source)
            return (_then)(putWord8(0), _put(fmt, l, _arg(args, 0)))  #149 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #150 (line in Coconut source)
            r = _coconut_sentinel  #150 (line in Coconut source)
            return (_then)(putWord8(1), _put(fmt, r, _arg(args, 1)))  #150 (line in Coconut source)
        _coconut_case_item_5 = origin  #151 (line in Coconut source)
        if _coconut.bool():  #151 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #151 (line in Coconut source)
            return (_then)(_put(  #151 (line in Coconut source)
                fmt,  #152 (line in Coconut source)
                _coconut_case_x_12.numerator), _put(fmt,  #151 (line in Coconut source)
                _coconut_case_x_12.denominator))  #152 (line in Coconut source)
        _coconut_case_item_6 = origin  #154 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #154 (line in Coconut source)
        _coconut_case_item_7 = args  #154 (line in Coconut source)
        if _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #154 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #154 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #154 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #154 (line in Coconut source)
            tp = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #154 (line in Coconut source)
            return _put_elems(fmt, tp, _coconut_case_x_13)  #154 (line in Coconut source)
        _coconut_case_item_9 = origin  #155 (line in Coconut source)
        if _coconut.bool():  #155 (line in Coconut source)
            _coconut_case_args_0 = _coconut_case_x_14 = _coconut_sentinel  #155 (line in Coconut source)
            return _put_all(  #155 (line in Coconut source)
                (_put(fmt, y, _arg(_coconut_case_args_0, i)) for i, y in enumerate(_coconut_case_x_14)))  #156 (line in Coconut source)
        _coconut_case_item_10 = origin  #158 (line in Coconut source)
        if _coconut.bool():  #158 (line in Coconut source)
            _coconut_case_args_1 = _coconut_case_x_15 = _coconut_sentinel  #158 (line in Coconut source)
            return _put_elems(fmt, _arg(_coconut_case_args_1, 0), [_coconut_case_x_15.head, *_coconut_case_x_15.tail])  #158 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_2 = _coconut_case_x_16 = _coconut_sentinel  #159 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_6, "_fields") and _coconut_case_origin_6 is not Seq or _union_variants(_coconut_case_origin_6):  #164 (line in Coconut source)
            return _put_data(fmt, _coconut_case_origin_6, _coconut_case_args_2, _coconut_case_x_16)  #165 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #166 (line in Coconut source)
            _coconut_case_args_3 = _coconut_case_x_17 = _coconut_sentinel  #166 (line in Coconut source)
            return (_then)(putInt64be(len(_coconut_case_x_17)), _put_all(  #167 (line in Coconut source)
                ((_then)(_put(fmt, k, _arg(_coconut_case_args_3, 0)), _put(fmt, v, _arg(_coconut_case_args_3, 1)))  #168 (line in Coconut source)
                for k, v in sorted(_coconut_case_x_17.items(), key=_coconut.operator.itemgetter((0))))))  #169 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_abc.Set, _coconut.typing.cast(_abc.Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #171 (line in Coconut source)
            _coconut_case_args_4 = _coconut_case_x_18 = _coconut_sentinel  #171 (line in Coconut source)
            return _put_elems(  #171 (line in Coconut source)
                fmt, _arg(_coconut_case_args_4, 0), sorted(_coconut_case_x_18))  #172 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #174 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #174 (line in Coconut source)
            _coconut_case_args_5 = _coconut_case_x_19 = _coconut_sentinel  #174 (line in Coconut source)
            return _put_elems(fmt, _arg(_coconut_case_args_5, 0), _coconut_case_x_19)  #174 (line in Coconut source)
        _coconut_case_x_20 = _coconut_sentinel  #175 (line in Coconut source)
        return noInstance(fmt.name, _coconut_case_x_20)  #175 (line in Coconut source)


else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args, x', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": 'Put'})  #105 (line in Coconut source)
    def _put_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #105 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #105 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #105 (line in Coconut source)
        while True:  #105 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #108 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  #108 (line in Coconut source)
                    if (defines)(x, fmt.put_method):  #113 (line in Coconut source)

                        return _coconut_tail_call_of(asPutM)(method(x, fmt.put_method)())  #114 (line in Coconut source)
                    else:  #113 (line in Coconut source)
                        _coconut_match_check_0 = False  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #115 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #115 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    if origin is not type(x) and (  #120 (line in Coconut source)
                        not _is_class(origin, object) or origin in (T.Any, object)):  #121 (line in Coconut source)

                        try:  #122 (line in Coconut source)
                            _coconut_tre_check_0 = _put_as is _coconut_recursive_func_0  #122 (line in Coconut source)
                        except _coconut.NameError:  #122 (line in Coconut source)
                            _coconut_tre_check_0 = False  #122 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #122 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fmt, type(x), (), x)  #115 (line in Coconut source)
                            continue  #115 (line in Coconut source)
                        else:  #122 (line in Coconut source)
                            return _coconut_tail_call_of(_put_as)(fmt, type(x), (), x)  #122 (line in Coconut source)

                    else:  #120 (line in Coconut source)
                        _coconut_match_check_0 = False  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #123 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_0 = True  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #123 (line in Coconut source)
                    x = _coconut_match_set_name_x  #123 (line in Coconut source)
                    if (_is_class)(origin, FixedInt):  #123 (line in Coconut source)

                        return _coconut_tail_call_of(putBuilder)(_fixed(origin._bits // 8, "big", origin._signed, x))  #124 (line in Coconut source)
                    else:  #123 (line in Coconut source)
                        _coconut_match_check_0 = False  #123 (line in Coconut source)

            if not _coconut_match_check_0:  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                    if _coconut_match_args[1] == bool:  #125 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    x = _coconut_match_set_name_x  #125 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(1 if x else 0)  #125 (line in Coconut source)

            if not _coconut_match_check_0:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #126 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)
                    if -(2**31) <= x < 2**31:  #126 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), putInt32be(x))  #126 (line in Coconut source)
                    else:  #126 (line in Coconut source)
                        _coconut_match_check_0 = False  #126 (line in Coconut source)

            if not _coconut_match_check_0:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #127 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
                if _coconut_match_check_0:  #127 (line in Coconut source)
                    x = _coconut_match_set_name_x  #127 (line in Coconut source)

                    return _coconut_tail_call_of((_then))((_then)(putWord8(1), putWord8(1 if x > 0 else 0xff)), _put_bytes(  #128 (line in Coconut source)
                        abs(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #131 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #131 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)
                    if (_is_class)(origin, Natural) and x < 2**64:  #136 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), putWord64be(int(x)))  #137 (line in Coconut source)
                    else:  #136 (line in Coconut source)
                        _coconut_match_check_0 = False  #131 (line in Coconut source)

            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #138 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #138 (line in Coconut source)
                    x = _coconut_match_set_name_x  #138 (line in Coconut source)
                    if (_is_class)(origin, Natural):  #138 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(1), _put_bytes(  #139 (line in Coconut source)
                            int(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #140 (line in Coconut source)
                    else:  #138 (line in Coconut source)
                        _coconut_match_check_0 = False  #138 (line in Coconut source)

            if not _coconut_match_check_0:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #142 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #142 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #142 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #142 (line in Coconut source)
                    x = _coconut_match_set_name_x  #142 (line in Coconut source)
                    if (_is_class)(origin, Fixed):  #142 (line in Coconut source)

                        return _coconut_tail_call_of(_put)(fmt, x.__fromEnum__())  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        _coconut_match_check_0 = False  #142 (line in Coconut source)

            if not _coconut_match_check_0:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    if _coconut_match_args[1] == float:  #143 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #143 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #143 (line in Coconut source)
                    x = _coconut_match_set_name_x  #143 (line in Coconut source)

                    return _coconut_tail_call_of(fmt.put_float)(x)  #143 (line in Coconut source)

            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    if _coconut_match_args[1] == str:  #144 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    x = _coconut_match_set_name_x  #144 (line in Coconut source)

                    return _coconut_tail_call_of(_put_bytes)(x.encode("utf-8"))  #144 (line in Coconut source)

            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #145 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #145 (line in Coconut source)
                    x = _coconut_match_set_name_x  #145 (line in Coconut source)
                    if (_is_class)(origin, (bytes, bytearray)):  #145 (line in Coconut source)

                        return _coconut_tail_call_of(_put_bytes)(bytes(x))  #145 (line in Coconut source)
                    else:  #145 (line in Coconut source)
                        _coconut_match_check_0 = False  #145 (line in Coconut source)

            if not _coconut_match_check_0:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 4:  #146 (line in Coconut source)
                    if _coconut_match_args[3] is None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_match_check_0:  #146 (line in Coconut source)

                    return _putNothing  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 4:  #147 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[3]  #147 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #147 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_0 = True  #147 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #147 (line in Coconut source)
                            _coconut_match_check_0 = None  #147 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(0)  #147 (line in Coconut source)

            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #148 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #148 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3]  #148 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #148 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #148 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_15[0]  #148 (line in Coconut source)
                            if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                _coconut_match_check_0 = True  #148 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #148 (line in Coconut source)
                            _coconut_match_check_0 = None  #148 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, Just, 'Just', 1, ())  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #148 (line in Coconut source)
                    args = _coconut_match_set_name_args  #148 (line in Coconut source)
                    y = _coconut_match_set_name_y  #148 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, y, _arg(args, 0)))  #148 (line in Coconut source)

            if not _coconut_match_check_0:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #149 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #149 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3]  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #149 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #149 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_17[0]  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_0 = True  #149 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #149 (line in Coconut source)
                            _coconut_match_check_0 = None  #149 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, Left, 'Left', 1, ())  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #149 (line in Coconut source)
                    args = _coconut_match_set_name_args  #149 (line in Coconut source)
                    l = _coconut_match_set_name_l  #149 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(0), _put(fmt, l, _arg(args, 0)))  #149 (line in Coconut source)

            if not _coconut_match_check_0:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #150 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #150 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3]  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #150 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Right, 'Right', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_19[0]  #150 (line in Coconut source)
                            if not _coconut_match_kwargs:  #150 (line in Coconut source)
                                _coconut_match_check_0 = True  #150 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #150 (line in Coconut source)
                            _coconut_match_check_0 = None  #150 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, Right, 'Right', 1, ())  #150 (line in Coconut source)
                if _coconut_match_check_0:  #150 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #150 (line in Coconut source)
                    args = _coconut_match_set_name_args  #150 (line in Coconut source)
                    r = _coconut_match_set_name_r  #150 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, r, _arg(args, 1)))  #150 (line in Coconut source)

            if not _coconut_match_check_0:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                    if _coconut_match_args[1] == _Fraction:  #151 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #151 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
                if _coconut_match_check_0:  #151 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(_put(  #151 (line in Coconut source)
                        fmt, x.  #152 (line in Coconut source)
                        numerator), _put(  #151 (line in Coconut source)
                        fmt, x.denominator))  #152 (line in Coconut source)

            if not _coconut_match_check_0:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #154 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #154 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[2]  #154 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut_match_temp_21[1] == Ellipsis):  #154 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_21[0]  #154 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22  #154 (line in Coconut source)
                            if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                _coconut_match_check_0 = True  #154 (line in Coconut source)
                if _coconut_match_check_0:  #154 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #154 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #154 (line in Coconut source)
                    x = _coconut_match_set_name_x  #154 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #154 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(fmt, ==tuple, (tp, ==Ellipsis), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, tp, x)  #154 (line in Coconut source)

            if not _coconut_match_check_0:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #155 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #155 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #155 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_23  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
                if _coconut_match_check_0:  #155 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #155 (line in Coconut source)
                    args = _coconut_match_set_name_args  #155 (line in Coconut source)
                    x = _coconut_match_set_name_x  #155 (line in Coconut source)

                    return _coconut_tail_call_of(_put_all)(  #155 (line in Coconut source)
                        (_put(fmt, y, _arg(args, i)) for i, y in enumerate(x)))  #156 (line in Coconut source)

            if not _coconut_match_check_0:  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                    if _coconut_match_args[1] == NonEmpty:  #158 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #158 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #158 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_25  #158 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                if _coconut_match_check_0:  #158 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #158 (line in Coconut source)
                    args = _coconut_match_set_name_args  #158 (line in Coconut source)
                    x = _coconut_match_set_name_x  #158 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), [x.head, *x.tail])  #158 (line in Coconut source)

            if not _coconut_match_check_0:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #159 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #159 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #159 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_27  #159 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_28  #159 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_29  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_0 = True  #159 (line in Coconut source)
                if _coconut_match_check_0:  #159 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #159 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #159 (line in Coconut source)
                    args = _coconut_match_set_name_args  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  #159 (line in Coconut source)
                    if (hasattr)(origin, "_fields") and origin is not Seq or _union_variants(origin):  #164 (line in Coconut source)

                        return _coconut_tail_call_of(_put_data)(fmt, origin, args, x)  #165 (line in Coconut source)
                    else:  #164 (line in Coconut source)
                        _coconut_match_check_0 = False  #159 (line in Coconut source)

            if not _coconut_match_check_0:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #166 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #166 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #166 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_31  #166 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, _abc.Mapping):  #166 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_0 = True  #166 (line in Coconut source)
                if _coconut_match_check_0:  #166 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #166 (line in Coconut source)
                    args = _coconut_match_set_name_args  #166 (line in Coconut source)
                    x = _coconut_match_set_name_x  #166 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putInt64be(len(x)), _put_all(  #167 (line in Coconut source)
                        ((_then)(_put(fmt, k, _arg(args, 0)), _put(fmt, v, _arg(args, 1)))  #168 (line in Coconut source)
                        for k, v in sorted(x.items(), key=_coconut.operator.itemgetter((0))))))  #169 (line in Coconut source)

            if not _coconut_match_check_0:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #171 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #171 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #171 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_33  #171 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, _abc.Set):  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
                if _coconut_match_check_0:  #171 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #171 (line in Coconut source)
                    args = _coconut_match_set_name_args  #171 (line in Coconut source)
                    x = _coconut_match_set_name_x  #171 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(  #171 (line in Coconut source)
                        fmt, _arg(args, 0), sorted(x))  #172 (line in Coconut source)

            if not _coconut_match_check_0:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #174 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #174 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_35  #174 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_36, _abc.Iterable):  #174 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                if _coconut_match_check_0:  #174 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #174 (line in Coconut source)
                    args = _coconut_match_set_name_args  #174 (line in Coconut source)
                    x = _coconut_match_set_name_x  #174 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), x)  #174 (line in Coconut source)

            if not _coconut_match_check_0:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #175 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
                if _coconut_match_check_0:  #175 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #175 (line in Coconut source)
                    x = _coconut_match_set_name_x  #175 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)(fmt.name, x)  #175 (line in Coconut source)



            if not _coconut_match_check_0:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _put_as', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #105 (line in Coconut source)
            return None  #105 (line in Coconut source)

    _coconut_recursive_func_0 = _put_as  #105 (line in Coconut source)



_putNothing: Put = PutM.__mempty__()  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _then(a: Put, b: Put) -> Put:  #181 (line in Coconut source)
    return _coconut_tail_call_of(a.__mappend__)(b)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #181 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _put_all(puts: _coconut.typing.Iterable[Put]) -> Put:  #184 (line in Coconut source)
    return _coconut_tail_call_of(asPutM)(mconcat(puts))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #184 (line in Coconut source)


def _arg(args: T.Tuple[T.Any, ...], i: int) -> T.Any:  #187 (line in Coconut source)
    """The type of a container's elements, if it's known."""  #188 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #187 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _put_bytes(bs: bytes) -> Put:  #192 (line in Coconut source)
    return _coconut_tail_call_of((_then))(putInt64be(len(bs)), putByteString(bs))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_bytes)  #192 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _put_elems(fmt: _Format, tp: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> Put:  #195 (line in Coconut source)
    _coconut_where_elems_0 = list(xs)  #197 (line in Coconut source)


    return _coconut_tail_call_of((_then))(putInt64be(len(_coconut_where_elems_0)), _put_all((_put(fmt, x, tp) for x in _coconut_where_elems_0)))  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_elems)  #195 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def putList(xs: _coconut.typing.Iterable[T.Any]) -> Put:  #200 (line in Coconut source)
    """
    putList :: Binary t => [t] -> Put
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_put_elems)(_binary, T.Any, xs)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putList)  #200 (line in Coconut source)


def _variants(cls: T.Any) -> T.Tuple[T.Any, ...]:  #207 (line in Coconut source)
    """The variants of a union, or of the one that cls is a variant of (just cls, if there isn't one)."""  #208 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_0__ := _union_of(cls)) is None else __coconut_none_coalesce_0__)) or (cls,)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #207 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _tag_size(variants: T.Tuple[T.Any, ...]) -> int:  #212 (line in Coconut source)
    """How many bytes the number of a variant takes."""  #213 (line in Coconut source)
    if len(variants) == 1:  #216 (line in Coconut source)
        return 0  #216 (line in Coconut source)
    return _coconut_tail_call_of(((lambda bits: (bits + 7) // 8)))((len(variants) - 1).bit_length())  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_size)  #212 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _put_data(fmt: _Format, owner: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #221 (line in Coconut source)
    _coconut_where_cls_0: T.Any = type(x)  #226 (line in Coconut source)
    _coconut_where_variants_0 = _variants(_coconut_where_cls_0)  #227 (line in Coconut source)
    _coconut_where_size_0 = _tag_size(_coconut_where_variants_0)  #228 (line in Coconut source)


    # Decoding:


    return _coconut_tail_call_of((_then))(putBuilder(_fixed(_coconut_where_size_0, "big", False, _coconut_where_variants_0.index(_coconut_where_cls_0))), _put_all(  #222 (line in Coconut source)
        (_put(fmt, getattr(x, name), tp)  #223 (line in Coconut source)
        for name, tp in field_types(_coconut_where_cls_0, args, owner).items())))  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_data)  #221 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def get(tp: TypeForm[_coconut_typevar_A_0]) -> Get[_coconut_typevar_A_0]:  #234 (line in Coconut source)
    """
    get :: Binary t => Get t
    -- decodes a tp
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(_get)(_binary, tp)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _get(fmt: _Format, tp: T.Any) -> Get[T.Any]:  #242 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #244 (line in Coconut source)


    return _coconut_tail_call_of(_get_as)(fmt, _coconut_where_origin_1, _coconut_where_args_1)  #243 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #242 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _get_integer(tag: int) -> Get[int]:  #247 (line in Coconut source)
    if tag == 0:  #248 (line in Coconut source)
        return getInt32be  #248 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(lambda sign:  #248 (line in Coconut source)
        _get_bytes.__fmap__(  #249 (line in Coconut source)
            lambda bs: (1 if sign == 1 else -1) * int.from_bytes(bs, "little")))  #250 (line in Coconut source)


#: a size and then that many bytes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_integer)  #247 (line in Coconut source)


_get_bytes: Get[bytes] = getInt64be.__bind__(getByteString)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)


if TYPE_CHECKING:  #259 (line in Coconut source)
    @_coconut_tco  #259 (line in Coconut source)
    def _get_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...]) -> Get[T.Any]:  #259 (line in Coconut source)
        """get, given the type's origin and arguments."""  #259 (line in Coconut source)

        _coconut_case_origin_7 = origin  #262 (line in Coconut source)
        if (defines)(_coconut_case_origin_7, fmt.get_method):  #266 (line in Coconut source)
            return method(_coconut_case_origin_7, fmt.get_method)(*args)  #267 (line in Coconut source)
        _coconut_case_origin_8 = origin  #268 (line in Coconut source)
        if _coconut_case_origin_8 is None or _coconut_case_origin_8 is type(None):  #268 (line in Coconut source)
            return Get.__pure__(None)  #268 (line in Coconut source)
        _coconut_case_origin_9 = origin  #269 (line in Coconut source)
        if not _is_class(_coconut_case_origin_9, object) or _coconut_case_origin_9 in (T.Any, object):  #269 (line in Coconut source)
            raise TypeError(  #270 (line in Coconut source)
                f"no {fmt.name} instance for {_coconut_case_origin_9!r} (decoding needs a specific type)")  #271 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #273 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_10, FixedInt):  #273 (line in Coconut source)
            return _get_int(_coconut_case_origin_10._bits // 8, "big", _coconut_case_origin_10._signed).__fmap__(_coconut_case_origin_10)  #274 (line in Coconut source)
        _coconut_case_item_11 = origin  #275 (line in Coconut source)
        if _coconut.bool():  #275 (line in Coconut source)
            return getWord8.__bind__(_get_bool)  #275 (line in Coconut source)
        _coconut_case_item_12 = origin  #276 (line in Coconut source)
        if _coconut.bool():  #276 (line in Coconut source)
            return getWord8.__bind__(_get_integer)  #276 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #277 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_11, Natural):  #277 (line in Coconut source)
            return getWord8.__bind__(lambda tag:  #277 (line in Coconut source)
                getWord64be if tag == 0 else _get_bytes.__fmap__(_coconut_complex_partial(int.from_bytes, {1: "little"}, 2, ()))  #278 (line in Coconut source)
                ).__fmap__(_coconut_case_origin_11)  #279 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #280 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_12, Fixed):  #284 (line in Coconut source)
            return _get(fmt, int).__fmap__(_coconut_case_origin_12.MkFixed)  #285 (line in Coconut source)
        _coconut_case_item_13 = origin  #286 (line in Coconut source)
        if _coconut.bool():  #286 (line in Coconut source)
            return fmt.get_float  #286 (line in Coconut source)
        _coconut_case_item_14 = origin  #287 (line in Coconut source)
        if _coconut.bool():  #287 (line in Coconut source)
            return _get_bytes.__fmap__(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #287 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_sentinel  #288 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_13, (bytes, bytearray)):  #292 (line in Coconut source)
            return _get_bytes.__fmap__(_coconut_case_origin_13)  #293 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_sentinel  #294 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_14, Maybe):  #294 (line in Coconut source)
            return getWord8.__bind__(lambda tag:  #294 (line in Coconut source)
                Get.__pure__(nothing) if tag == 0 else _get(fmt, _arg(args, 0)).__fmap__(Just))  #295 (line in Coconut source)
        _coconut_case_origin_15 = _coconut_sentinel  #297 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_15, Either):  #297 (line in Coconut source)
            return getWord8.__bind__(lambda tag:  #297 (line in Coconut source)
                _get(fmt, _arg(args, 0)).__fmap__(Left) if tag == 0 else _get(  #298 (line in Coconut source)
                    fmt, _arg(args, 1)  #299 (line in Coconut source)
                ).__fmap__(Right))  #300 (line in Coconut source)
        _coconut_case_item_15 = origin  #302 (line in Coconut source)
        if _coconut.bool():  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #303 (line in Coconut source)
            else:  #302 (line in Coconut source)
                @_coconut_tco  #302 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #302 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
                    if TYPE_CHECKING:  #302 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #302 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_sentinel  #302 (line in Coconut source)
                        n = _coconut_sentinel  #302 (line in Coconut source)
                        d = _coconut_sentinel  #302 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #302 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #302 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2)):  #302 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_38[0]  #302 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_38[1]  #302 (line in Coconut source)
                    if _coconut_match_kwargs:  #302 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
                    n = _coconut_match_set_name_n  #302 (line in Coconut source)
                    d = _coconut_match_set_name_d  #302 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #302 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
                    return _coconut_tail_call_of(_Fraction)(n, d)  #303 (line in Coconut source)

            return _get_all(fmt, [int, int]).__fmap__(  #302 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #303 (line in Coconut source)
        _coconut_case_item_16 = origin  #305 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #305 (line in Coconut source)
        _coconut_case_item_17 = args  #305 (line in Coconut source)
        if _coconut.bool():  #305 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #305 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #305 (line in Coconut source)
            _coconut_case_item_18 = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #305 (line in Coconut source)
            tp = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #305 (line in Coconut source)
            return _get_elems(fmt, tp).__fmap__(tuple)  #305 (line in Coconut source)
        _coconut_case_item_19 = origin  #306 (line in Coconut source)
        if _coconut.bool():  #306 (line in Coconut source)
            _coconut_case_args_6 = _coconut_sentinel  #306 (line in Coconut source)
            return _get_all(fmt, _coconut_case_args_6).__fmap__(tuple)  #306 (line in Coconut source)
        _coconut_case_item_20 = origin  #307 (line in Coconut source)
        if _coconut.bool():  #307 (line in Coconut source)
            _coconut_case_args_7 = _coconut_sentinel  #307 (line in Coconut source)
            return _get_elems(fmt, _arg(_coconut_case_args_7, 0)).__bind__(_get_nonempty)  #307 (line in Coconut source)
        _coconut_case_item_21 = origin  #308 (line in Coconut source)
        if _coconut.bool():  #308 (line in Coconut source)
            _coconut_case_args_8 = _coconut_sentinel  #308 (line in Coconut source)
            return _get_elems(fmt, _arg(_coconut_case_args_8, 0)).__fmap__(lambda xs: Seq(*xs))  #308 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_case_args_9 = _coconut_sentinel  #309 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_16, "_fields"):  #313 (line in Coconut source)
            return _get_data(fmt, _coconut_case_origin_16, _coconut_case_args_9, _coconut_case_origin_16)  #314 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_case_args_10 = _coconut_sentinel  #315 (line in Coconut source)
        if _union_variants(_coconut_case_origin_17):  #315 (line in Coconut source)
            return _get_variant(  #315 (line in Coconut source)
                fmt, _variants(_coconut_case_origin_17), _coconut_case_args_10, _coconut_case_origin_17)  #316 (line in Coconut source)
        _coconut_case_origin_18 = _coconut_case_args_11 = _coconut_sentinel  #318 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_18, _abc.Mapping):  #318 (line in Coconut source)
            return getInt64be.__bind__(lambda n: _get_many(n, _get_all(fmt, [_arg(_coconut_case_args_11, 0), _arg(_coconut_case_args_11, 1)]), None)).__fmap__(lambda pairs:  #319 (line in Coconut source)
                _coconut_frozendict({k: v for k, v in pairs}))  #320 (line in Coconut source)
        _coconut_case_origin_19 = _coconut_case_args_12 = _coconut_sentinel  #322 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_19, _abc.Set):  #322 (line in Coconut source)
            return _get_elems(  #322 (line in Coconut source)
                fmt, _arg(_coconut_case_args_12, 0)  #323 (line in Coconut source)
                ).__fmap__(frozenset)  #324 (line in Coconut source)
        _coconut_case_origin_20 = _coconut_case_args_13 = _coconut_sentinel  #325 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_20, _abc.Iterable):  #329 (line in Coconut source)
            return _get_elems(fmt, _arg(_coconut_case_args_13, 0))  #330 (line in Coconut source)
        _coconut_case_origin_21 = _coconut_sentinel  #331 (line in Coconut source)
        return noInstance(fmt.name, _coconut_case_origin_21)  #331 (line in Coconut source)


else:  #259 (line in Coconut source)
    @_coconut_tco  #259 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Get[T.Any]'})  #259 (line in Coconut source)
    def _get_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
        """get, given the type's origin and arguments."""  #259 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #259 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #259 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #259 (line in Coconut source)
        if not _coconut_match_check_1:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #262 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #262 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #262 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_39  #262 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_40  #262 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_41  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_1 = True  #262 (line in Coconut source)
            if _coconut_match_check_1:  #262 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #262 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #262 (line in Coconut source)
                args = _coconut_match_set_name_args  #262 (line in Coconut source)
                if (defines)(origin, fmt.get_method):  #266 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, fmt.get_method))(*args)  #267 (line in Coconut source)
                else:  #266 (line in Coconut source)
                    _coconut_match_check_1 = False  #262 (line in Coconut source)

        if not _coconut_match_check_1:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_1 = True  #268 (line in Coconut source)
            if _coconut_match_check_1:  #268 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #268 (line in Coconut source)
                if origin is None or origin is type(None):  #268 (line in Coconut source)

                    return _coconut_tail_call_of(Get.__pure__)(None)  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_1 = False  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_1 = True  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #269 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #269 (line in Coconut source)
                if not _is_class(origin, object) or origin in (T.Any, object):  #269 (line in Coconut source)

                    raise TypeError(  #270 (line in Coconut source)
                        f"no {fmt.name} instance for {origin!r} (decoding needs a specific type)")  #271 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_1 = False  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #273 (line in Coconut source)
                if (_is_class)(origin, FixedInt):  #273 (line in Coconut source)

                    return _coconut_tail_call_of(_get_int(origin._bits // 8, "big", origin._signed).__fmap__)(origin)  #274 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut_match_check_1 = False  #273 (line in Coconut source)

        if not _coconut_match_check_1:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 3:  #275 (line in Coconut source)
                if _coconut_match_args[1] == bool:  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_bool)  #275 (line in Coconut source)

        if not _coconut_match_check_1:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 3:  #276 (line in Coconut source)
                if _coconut_match_args[1] == int:  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_1 = True  #276 (line in Coconut source)
            if _coconut_match_check_1:  #276 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_integer)  #276 (line in Coconut source)

        if not _coconut_match_check_1:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_1 = True  #277 (line in Coconut source)
            if _coconut_match_check_1:  #277 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #277 (line in Coconut source)
                if (_is_class)(origin, Natural):  #277 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__(lambda tag:  #277 (line in Coconut source)
                        getWord64be if tag == 0 else _get_bytes.__fmap__(_coconut_complex_partial(int.from_bytes, {1: "little"}, 2, ()))  #278 (line in Coconut source)
                        ).__fmap__)(origin)  #279 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut_match_check_1 = False  #277 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #280 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #280 (line in Coconut source)
                if (_is_class)(origin, Fixed):  #284 (line in Coconut source)

                    return _coconut_tail_call_of(_get(fmt, int).__fmap__)(origin.MkFixed)  #285 (line in Coconut source)
                else:  #284 (line in Coconut source)
                    _coconut_match_check_1 = False  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                if _coconut_match_args[1] == float:  #286 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #286 (line in Coconut source)

                return fmt.get_float  #286 (line in Coconut source)

        if not _coconut_match_check_1:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 3:  #287 (line in Coconut source)
                if _coconut_match_args[1] == str:  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_1 = True  #287 (line in Coconut source)
            if _coconut_match_check_1:  #287 (line in Coconut source)

                return _coconut_tail_call_of(_get_bytes.__fmap__)(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #287 (line in Coconut source)

        if not _coconut_match_check_1:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #288 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #288 (line in Coconut source)
                if (_is_class)(origin, (bytes, bytearray)):  #292 (line in Coconut source)

                    return _coconut_tail_call_of(_get_bytes.__fmap__)(origin)  #293 (line in Coconut source)
                else:  #292 (line in Coconut source)
                    _coconut_match_check_1 = False  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #294 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #294 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #294 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_42  #294 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_43  #294 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_44  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                    _coconut_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #294 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #294 (line in Coconut source)
                args = _coconut_match_set_name_args  #294 (line in Coconut source)
                if (_is_class)(origin, Maybe):  #294 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #294 (line in Coconut source)
                        Get.__pure__(nothing) if tag == 0 else _get(fmt, _arg(args, 0)).__fmap__(Just))  #295 (line in Coconut source)
                else:  #294 (line in Coconut source)
                    _coconut_match_check_1 = False  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #297 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #297 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #297 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_45  #297 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_46  #297 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_47  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_1 = True  #297 (line in Coconut source)
            if _coconut_match_check_1:  #297 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #297 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #297 (line in Coconut source)
                args = _coconut_match_set_name_args  #297 (line in Coconut source)
                if (_is_class)(origin, Either):  #297 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #297 (line in Coconut source)
                        _get(fmt, _arg(args, 0)).__fmap__(Left) if tag == 0 else _get(  #298 (line in Coconut source)
                            fmt, _arg(args, 1)  #299 (line in Coconut source)
                        ).__fmap__(Right))  #300 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_1 = False  #297 (line in Coconut source)

        if not _coconut_match_check_1:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #302 (line in Coconut source)
                if _coconut_match_args[1] == _Fraction:  #302 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #302 (line in Coconut source)
                    if not _coconut_match_kwargs:  #302 (line in Coconut source)
                        _coconut_match_check_1 = True  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #302 (line in Coconut source)

                if TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #303 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    @_coconut_tco  #302 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #302 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
                        if TYPE_CHECKING:  #302 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #302 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_sentinel  #302 (line in Coconut source)
                            n = _coconut_sentinel  #302 (line in Coconut source)
                            d = _coconut_sentinel  #302 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #302 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_args[0]  #302 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2)):  #302 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_38[0]  #302 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_38[1]  #302 (line in Coconut source)
                        if _coconut_match_kwargs:  #302 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
                        n = _coconut_match_set_name_n  #302 (line in Coconut source)
                        d = _coconut_match_set_name_d  #302 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #302 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
                        return _coconut_tail_call_of(_Fraction)(n, d)  #303 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, [int, int]).__fmap__)(  #302 (line in Coconut source)
                    ((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #303 (line in Coconut source)

        if not _coconut_match_check_1:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #305 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #305 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #305 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2]  #305 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2) and (_coconut_match_temp_48[1] == Ellipsis):  #305 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[0]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_1 = True  #305 (line in Coconut source)
            if _coconut_match_check_1:  #305 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #305 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #305 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #305 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(fmt, ==tuple, (tp, ==Ellipsis))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #305 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, tp).__fmap__)(tuple)  #305 (line in Coconut source)

        if not _coconut_match_check_1:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #306 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #306 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #306 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_49  #306 (line in Coconut source)
                    if not _coconut_match_kwargs:  #306 (line in Coconut source)
                        _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #306 (line in Coconut source)
                args = _coconut_match_set_name_args  #306 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, args).__fmap__)(tuple)  #306 (line in Coconut source)

        if not _coconut_match_check_1:  #307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                if _coconut_match_args[1] == NonEmpty:  #307 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #307 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #307 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_50  #307 (line in Coconut source)
                    if not _coconut_match_kwargs:  #307 (line in Coconut source)
                        _coconut_match_check_1 = True  #307 (line in Coconut source)
            if _coconut_match_check_1:  #307 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #307 (line in Coconut source)
                args = _coconut_match_set_name_args  #307 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__bind__)(_get_nonempty)  #307 (line in Coconut source)

        if not _coconut_match_check_1:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                if _coconut_match_args[1] == Seq:  #308 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #308 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #308 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_51  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_1 = True  #308 (line in Coconut source)
            if _coconut_match_check_1:  #308 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #308 (line in Coconut source)
                args = _coconut_match_set_name_args  #308 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__fmap__)(lambda xs: Seq(*xs))  #308 (line in Coconut source)

        if not _coconut_match_check_1:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #309 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #309 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #309 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_52  #309 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_53  #309 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_54  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_1 = True  #309 (line in Coconut source)
            if _coconut_match_check_1:  #309 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #309 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #309 (line in Coconut source)
                args = _coconut_match_set_name_args  #309 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #313 (line in Coconut source)

                    return _coconut_tail_call_of(_get_data)(fmt, origin, args, origin)  #314 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_check_1 = False  #309 (line in Coconut source)

        if not _coconut_match_check_1:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #315 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #315 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #315 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_55  #315 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_56  #315 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_57  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_1 = True  #315 (line in Coconut source)
            if _coconut_match_check_1:  #315 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #315 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #315 (line in Coconut source)
                args = _coconut_match_set_name_args  #315 (line in Coconut source)
                if _union_variants(origin):  #315 (line in Coconut source)

                    return _coconut_tail_call_of(_get_variant)(  #315 (line in Coconut source)
                        fmt, _variants(origin), args, origin)  #316 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut_match_check_1 = False  #315 (line in Coconut source)

        if not _coconut_match_check_1:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #318 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #318 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #318 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_58  #318 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_59  #318 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_60  #318 (line in Coconut source)
                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                    _coconut_match_check_1 = True  #318 (line in Coconut source)
            if _coconut_match_check_1:  #318 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #318 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #318 (line in Coconut source)
                args = _coconut_match_set_name_args  #318 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #318 (line in Coconut source)

                    return _coconut_tail_call_of(getInt64be.__bind__(lambda n: _get_many(n, _get_all(fmt, [_arg(args, 0), _arg(args, 1)]), None)).__fmap__)(lambda pairs:  #319 (line in Coconut source)
                        _coconut_frozendict({k: v for k, v in pairs}))  #320 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    _coconut_match_check_1 = False  #318 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #322 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #322 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #322 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_61  #322 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_62  #322 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_63  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_1 = True  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #322 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #322 (line in Coconut source)
                args = _coconut_match_set_name_args  #322 (line in Coconut source)
                if (_is_class)(origin, _abc.Set):  #322 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems(  #322 (line in Coconut source)
                        fmt, _arg(args, 0)  #323 (line in Coconut source)
                        ).__fmap__)(frozenset)  #324 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    _coconut_match_check_1 = False  #322 (line in Coconut source)

        if not _coconut_match_check_1:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #325 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #325 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #325 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_64  #325 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_65  #325 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_66  #325 (line in Coconut source)
                if not _coconut_match_kwargs:  #325 (line in Coconut source)
                    _coconut_match_check_1 = True  #325 (line in Coconut source)
            if _coconut_match_check_1:  #325 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #325 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #325 (line in Coconut source)
                args = _coconut_match_set_name_args  #325 (line in Coconut source)
                if (_is_class)(origin, _abc.Iterable):  #329 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems)(fmt, _arg(args, 0))  #330 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut_match_check_1 = False  #325 (line in Coconut source)

        if not _coconut_match_check_1:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #331 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #331 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #331 (line in Coconut source)
                if not _coconut_match_kwargs:  #331 (line in Coconut source)
                    _coconut_match_check_1 = True  #331 (line in Coconut source)
            if _coconut_match_check_1:  #331 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #331 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #331 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(fmt.name, origin)  #331 (line in Coconut source)



        if _coconut_match_check_1 is False:  #259 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_as', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)




@_coconut_tco  #334 (line in Coconut source)
def _get_bool(n: int) -> Get[bool]:  #334 (line in Coconut source)
    if n in (0, 1):  #336 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(n == 1)  #335 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)(f"Could not map value {n} to Bool")  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_bool)  #334 (line in Coconut source)


if TYPE_CHECKING:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def _get_nonempty(xs: T.List[T.Any]) -> Get[NonEmpty[T.Any]]:  #341 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #343 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #343 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #343 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #343 (line in Coconut source)
            return Get.__pure__(NonEmpty(x, _coconut_case_xs_0))  #343 (line in Coconut source)
        return Get.__fail__("NonEmpty.fromList: empty list")  #344 (line in Coconut source)


else:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Get[NonEmpty[T.Any]]'})  #341 (line in Coconut source)
    def _get_nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #341 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #341 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #341 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #341 (line in Coconut source)
        if not _coconut_match_check_2:  #343 (line in Coconut source)
            if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #343 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_67, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_67) >= 1):  #343 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_67[0]  #343 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut.list(_coconut_match_temp_67)[1:]  #343 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_68  #343 (line in Coconut source)
                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                        _coconut_match_check_2 = True  #343 (line in Coconut source)
            if _coconut_match_check_2:  #343 (line in Coconut source)
                x = _coconut_match_set_name_x  #343 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #343 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #343 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #343 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(NonEmpty(x, xs))  #343 (line in Coconut source)

        if not _coconut_match_check_2:  #344 (line in Coconut source)
            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_2 = True  #344 (line in Coconut source)
            if _coconut_match_check_2:  #344 (line in Coconut source)

                return _coconut_tail_call_of(Get.__fail__)("NonEmpty.fromList: empty list")  #344 (line in Coconut source)



        if _coconut_match_check_2 is False:  #341 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_nonempty', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)




@_coconut_tco  #347 (line in Coconut source)
def _get_many(n: int, m: Get[T.Any], got: T.Any) -> Get[T.List[T.Any]]:  #347 (line in Coconut source)
    """Runs m n times; got is the results so far, last to first, as a linked list."""  #348 (line in Coconut source)
    if n > 0:  #351 (line in Coconut source)
        return _coconut_tail_call_of(m.__bind__)(lambda x: _get_many(n - 1, m, (x, got)))  #350 (line in Coconut source)
    return _coconut_tail_call_of(Get.__pure__)(list(unfold(ident, got))[::-1])  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_many)  #347 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def _get_elems(fmt: _Format, tp: T.Any) -> Get[T.List[T.Any]]:  #356 (line in Coconut source)
    return _coconut_tail_call_of(getInt64be.__bind__)(lambda n: _get_many(n, _get(fmt, tp), None))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_elems)  #356 (line in Coconut source)


def _get_all(fmt: _Format, tps: _coconut.typing.Sequence[T.Any]) -> Get[T.List[T.Any]]:  #360 (line in Coconut source)
    """One of each type."""  #361 (line in Coconut source)
    return reduce(  #362 (line in Coconut source)
        lambda m, tp: m.__bind__(  #363 (line in Coconut source)
            lambda xs: _get(fmt, tp).__fmap__(lambda x: xs + [x,])),  #364 (line in Coconut source)
        tps,  #366 (line in Coconut source)
        T.cast(Get[T.List[T.Any]], Get.__pure__([])))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_all)  #360 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _get_data(  #371 (line in Coconut source)
    fmt: _Format,  #372 (line in Coconut source)
    cls: T.Any,  #373 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #374 (line in Coconut source)
    owner: T.Any  #375 (line in Coconut source)
    ) -> Get[T.Any]:  #376 (line in Coconut source)
    """A cls, which is owner or a variant of it."""  #377 (line in Coconut source)
    return _coconut_tail_call_of(_get_all(fmt, (tuple)(field_types(cls, args, owner).values())).__fmap__)(  #378 (line in Coconut source)
        lambda xs: cls(*xs))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_data)  #371 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _get_variant(  #383 (line in Coconut source)
    fmt: _Format,  #384 (line in Coconut source)
    variants: T.Tuple[T.Any, ...],  #385 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #386 (line in Coconut source)
    owner: T.Any  #387 (line in Coconut source)
    ) -> Get[T.Any]:  #388 (line in Coconut source)
    return _coconut_tail_call_of(_get_int(_tag_size(variants), "big", False).__bind__)(lambda tag:  #389 (line in Coconut source)
        _get_data(fmt, variants[tag], args, owner) if tag < len(variants)  #390 (line in Coconut source)
        else Get.__fail__("Unknown encoding for constructor"))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_variant)  #383 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _put_scaled(x: float) -> Put:  #395 (line in Coconut source)
    _coconut_where_m_0, _coconut_where_e_0 = decodeFloat(x)  #397 (line in Coconut source)


    return _coconut_tail_call_of((_then))(_put(_binary, _coconut_where_m_0), putInt64be(_coconut_where_e_0))  #396 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_scaled)  #395 (line in Coconut source)


_binary = _Format(  #400 (line in Coconut source)
    put_method="__putBinary__",  #401 (line in Coconut source)
    get_method="__getBinary__",  #402 (line in Coconut source)
    name="Binary",  #403 (line in Coconut source)
    put_float=_put_scaled,  #404 (line in Coconut source)
    get_float=getWord8.__bind__(_get_integer).__bind__(  #405 (line in Coconut source)
        lambda m: getInt64be.__fmap__(lambda e: encodeFloat(m, e))))  #406 (line in Coconut source)


# Whole values:


@_coconut_tco  #414 (line in Coconut source)
def encode(x: T.Any, tp: T.Any=T.Any) -> bytes:  #414 (line in Coconut source)
    """
    encode :: Binary a => a -> ByteString
    -- encodes x as a tp (by default, as whatever type it is)
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(runPut)(put(x, tp))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #414 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #422 (line in Coconut source)

@_coconut_tco  #426 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_1], bs: bytes) -> _coconut_typevar_A_1:  #422 (line in Coconut source)
    """
    decode :: Binary a => ByteString -> a
    -- raises an ErrorCall if bs isn't a tp (see decodeOrFail)
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(runGet)(get(tp), bs)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #422 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #430 (line in Coconut source)

@_coconut_tco  #437 (line in Coconut source)
def decodeOrFail(  #430 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_2],  #431 (line in Coconut source)
    bs: bytes  #432 (line in Coconut source)
    ) -> Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, _coconut_typevar_A_2])]:  #433 (line in Coconut source)
    """
    decodeOrFail :: Binary a => ByteString -> Either (ByteString, ByteOffset, String) (ByteString, ByteOffset, a)
    -- the unused input, how much was used, and the error or the result
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(runGetOrFail)(get(tp), bs)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeOrFail)  #430 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def encodeFile(path: str, x: T.Any, tp: T.Any=T.Any) -> IO[Unit]:  #441 (line in Coconut source)
    """
    encodeFile :: Binary a => FilePath -> a -> IO ()
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, encode(x, tp))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #441 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #448 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def decodeFile(tp: TypeForm[_coconut_typevar_A_3], path: str) -> IO[_coconut_typevar_A_3]:  #448 (line in Coconut source)
    """
    decodeFile :: Binary a => FilePath -> IO a
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_partial(decode, tp))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #448 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #455 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def decodeFileOrFail(tp: TypeForm[_coconut_typevar_A_4], path: str) -> IO[Either[(_coconut.typing.Tuple[int, str]), _coconut_typevar_A_4]]:  #455 (line in Coconut source)
    """
    decodeFileOrFail :: Binary a => FilePath -> IO (Either (ByteOffset, String) a)
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_base_compose(_coconut_partial(decodeOrFail, tp), (_file_result, 0, False)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileOrFail)  #455 (line in Coconut source)


if TYPE_CHECKING:  #462 (line in Coconut source)
    @_coconut_tco  #462 (line in Coconut source)
    def _file_result(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> Either[(_coconut.typing.Tuple[int, str]), T.Any]:  #462 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #462 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #462 (line in Coconut source)
                pass  #462 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #462 (line in Coconut source)
                _coconut.match_unhandled(result)  #462 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #462 (line in Coconut source)
                    pass  #462 (line in Coconut source)
                else:  #462 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #462 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #462 (line in Coconut source)
                _coconut.match_unhandled(result)  #462 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #462 (line in Coconut source)
                    pass  #462 (line in Coconut source)
                else:  #462 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #462 (line in Coconut source)
            else:  #462 (line in Coconut source)
                _coconut.match_must_be_total(result)  #462 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #467 (line in Coconut source)
        if _coconut.isinstance(result, Left) and _coconut.bool():  #466 (line in Coconut source)
            _coconut_case_item_22 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #466 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #466 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) == 3  #466 (line in Coconut source)
            offset = _coconut_case_item_22[1]  # pyright: ignore[reportGeneralTypeIssues]  #466 (line in Coconut source)
            msg = _coconut_case_item_22[2]  # pyright: ignore[reportGeneralTypeIssues]  #466 (line in Coconut source)
            return Left((offset, msg))  #466 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #467 (line in Coconut source)
            _coconut_case_item_23 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #467 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_23, (_coconut.str, _coconut.bytes))  #467 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 3  #467 (line in Coconut source)
            x = _coconut_case_item_23[2]  # pyright: ignore[reportGeneralTypeIssues]  #467 (line in Coconut source)
            return Right(x)  #467 (line in Coconut source)


        raise _coconut.NotImplementedError  #462 (line in Coconut source)
else:  #462 (line in Coconut source)
    @_coconut_tco  #462 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]', "return": 'Either[(_coconut.typing.Tuple[int, str]), T.Any]'})  #462 (line in Coconut source)
    def _file_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #462 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #462 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #462 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #462 (line in Coconut source)
        if not _coconut_match_check_3:  #466 (line in Coconut source)
            if _coconut_match_args_len == 1:  #466 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #466 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Left, 'Left', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #466 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70[0]  #466 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_71, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_71) == 3):  #466 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_71[1]  #466 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_71[2]  #466 (line in Coconut source)
                            if not _coconut_match_kwargs:  #466 (line in Coconut source)
                                _coconut_match_check_3 = True  #466 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #466 (line in Coconut source)
                        _coconut_match_check_3 = None  #466 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_69, Left, 'Left', 1, ())  #466 (line in Coconut source)
            if _coconut_match_check_3:  #466 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #466 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #466 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)):  #466 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Left((_, offset, msg)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #466 (line in Coconut source)

                return _coconut_tail_call_of(Left)((offset, msg))  #466 (line in Coconut source)

        if not _coconut_match_check_3:  #467 (line in Coconut source)
            if _coconut_match_args_len == 1:  #467 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #467 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #467 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, Right, 'Right', 1)  # type: _coconut_matched_fields  #467 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #467 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73[0]  #467 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_74, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_74) == 3):  #467 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[2]  #467 (line in Coconut source)
                            if not _coconut_match_kwargs:  #467 (line in Coconut source)
                                _coconut_match_check_3 = True  #467 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_73 is None:  #467 (line in Coconut source)
                        _coconut_match_check_3 = None  #467 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_72, Right, 'Right', 1, ())  #467 (line in Coconut source)
            if _coconut_match_check_3:  #467 (line in Coconut source)
                x = _coconut_match_set_name_x  #467 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #467 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((_, _, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #467 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #467 (line in Coconut source)



        if not _coconut_match_check_3:  #462 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #462 (line in Coconut source)




class Binary(T.Protocol):  #470 (line in Coconut source)
    """
    class Binary t where
        put :: t -> Put
        get :: Get t
    """  #475 (line in Coconut source)
    def __putBinary__(self) -> Put:  #476 (line in Coconut source)
        ...  #476 (line in Coconut source)


    @staticmethod  #478 (line in Coconut source)
    def __getBinary__(*args: T.Any) -> Get[T.Any]:  #479 (line in Coconut source)
        ...  #479 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #479 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #479 (line in Coconut source)

__all__ = [  #482 (line in Coconut source)
    "Binary",  #483 (line in Coconut source)
    "put",  #484 (line in Coconut source)
    "get",  #485 (line in Coconut source)
    "putList",  #486 (line in Coconut source)
    "Get",  #487 (line in Coconut source)
    "Put",  #488 (line in Coconut source)
    "putWord8",  #489 (line in Coconut source)
    "getWord8",  #490 (line in Coconut source)
    "encode",  #491 (line in Coconut source)
    "decode",  #492 (line in Coconut source)
    "decodeOrFail",  #493 (line in Coconut source)
    "encodeFile",  #494 (line in Coconut source)
    "decodeFile",  #495 (line in Coconut source)
    "decodeFileOrFail"]  #496 (line in Coconut source)
