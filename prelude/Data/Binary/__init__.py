#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d6c5afb

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #30 (line in Coconut source)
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


class _Format(_coconut.typing.NamedTuple("_Format", [("put_method", 'str'), ("get_method", 'str'), ("name", 'str'), ("put_float", '_coconut.typing.Callable[[float], Put]'), ("get_float", 'Get[float]')])):  #75 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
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
    return (isinstance)(origin, type) and (issubclass)(origin, classes)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #101 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _put_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #105 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #105 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        _coconut_case_x_0 = x  #108 (line in Coconut source)
        if (defines)(_coconut_case_x_0, fmt.put_method):  #112 (line in Coconut source)
            return asPutM(method(_coconut_case_x_0, fmt.put_method)())  #113 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #114 (line in Coconut source)
        _coconut_case_origin_0 = origin  #114 (line in Coconut source)
        if _coconut_case_origin_0 is not type(_coconut_case_x_1) and (  #119 (line in Coconut source)
            not _is_class(_coconut_case_origin_0, object) or _coconut_case_origin_0 in (T.Any, object)):  #120 (line in Coconut source)
            return _put_as(fmt, type(_coconut_case_x_1), (), _coconut_case_x_1)  #121 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_case_x_2 = _coconut_sentinel  #122 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_1, FixedInt):  #122 (line in Coconut source)
            return putBuilder(_fixed(_coconut_case_origin_1._bits // 8, "big", _coconut_case_origin_1._signed, _coconut_case_x_2))  #123 (line in Coconut source)
        _coconut_case_item_0 = origin  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #124 (line in Coconut source)
            return putWord8(1 if _coconut_case_x_3 else 0)  #124 (line in Coconut source)
        _coconut_case_item_1 = origin  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #125 (line in Coconut source)
            if -(2**31) <= _coconut_case_x_4 < 2**31:  #125 (line in Coconut source)
                return (_then)(putWord8(0), putInt32be(_coconut_case_x_4))  #125 (line in Coconut source)
        _coconut_case_item_2 = origin  #126 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #126 (line in Coconut source)
            return (_then)((_then)(putWord8(1), putWord8(1 if _coconut_case_x_5 > 0 else 0xff)), _put_bytes(  #127 (line in Coconut source)
                abs(_coconut_case_x_5).to_bytes((_coconut_case_x_5.bit_length() + 7) // 8, "little")))  #128 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_case_x_6 = _coconut_sentinel  #130 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_2, Natural) and _coconut_case_x_6 < 2**64:  #134 (line in Coconut source)
            return (_then)(putWord8(0), putWord64be(int(_coconut_case_x_6)))  #135 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_x_7 = _coconut_sentinel  #136 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_3, Natural):  #136 (line in Coconut source)
            return (_then)(putWord8(1), _put_bytes(  #137 (line in Coconut source)
                int(_coconut_case_x_7).to_bytes((_coconut_case_x_7.bit_length() + 7) // 8, "little")))  #138 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_x_8 = _coconut_sentinel  #140 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_4, Fixed):  #140 (line in Coconut source)
            return _put(fmt, _coconut_case_x_8.__fromEnum__())  #140 (line in Coconut source)
        _coconut_case_item_3 = origin  #141 (line in Coconut source)
        if _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #141 (line in Coconut source)
            return fmt.put_float(_coconut_case_x_9)  #141 (line in Coconut source)
        _coconut_case_item_4 = origin  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #142 (line in Coconut source)
            return _put_bytes(_coconut_case_x_10.encode("utf-8"))  #142 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_x_11 = _coconut_sentinel  #143 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_5, (bytes, bytearray)):  #143 (line in Coconut source)
            return _put_bytes(bytes(_coconut_case_x_11))  #143 (line in Coconut source)
        if x is None:  #144 (line in Coconut source)
            return _putNothing  #144 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #145 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #145 (line in Coconut source)
            return putWord8(0)  #145 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #146 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Just)(x)[0]  #146 (line in Coconut source)
            return (_then)(putWord8(1), _put(fmt, _coconut_case_y_0, _arg(args, 0)))  #146 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #147 (line in Coconut source)
            l = _coconut.fields_of(Left)(x)[0]  #147 (line in Coconut source)
            return (_then)(putWord8(0), _put(fmt, l, _arg(args, 0)))  #147 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #148 (line in Coconut source)
            r = _coconut.fields_of(Right)(x)[0]  #148 (line in Coconut source)
            return (_then)(putWord8(1), _put(fmt, r, _arg(args, 1)))  #148 (line in Coconut source)
        _coconut_case_item_5 = origin  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #149 (line in Coconut source)
            return (_then)(_put(  #149 (line in Coconut source)
                fmt,  #150 (line in Coconut source)
                _coconut_case_x_12.numerator), _put(fmt,  #149 (line in Coconut source)
                _coconut_case_x_12.denominator))  #150 (line in Coconut source)
        _coconut_case_item_6 = origin  #152 (line in Coconut source)
        _coconut_case_item_7 = args  #152 (line in Coconut source)
        if _coconut.bool():  #152 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #152 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #152 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
            tp = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
            return _put_elems(fmt, tp, _coconut_case_x_13)  #152 (line in Coconut source)
        _coconut_case_item_9 = origin  #153 (line in Coconut source)
        if _coconut.bool():  #153 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #153 (line in Coconut source)
            return _put_all(  #153 (line in Coconut source)
                (_put(fmt, y, _arg(args, i)) for i, y in enumerate(_coconut_case_x_14)))  #154 (line in Coconut source)
        _coconut_case_item_10 = origin  #156 (line in Coconut source)
        if _coconut.bool():  #156 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #156 (line in Coconut source)
            return _put_elems(fmt, _arg(args, 0), [_coconut_case_x_15.head, *_coconut_case_x_15.tail])  #156 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_x_16 = _coconut_sentinel  #157 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_6, "_fields") and _coconut_case_origin_6 is not Seq or _union_variants(_coconut_case_origin_6):  #161 (line in Coconut source)
            return _put_data(fmt, _coconut_case_origin_6, args, _coconut_case_x_16)  #162 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #163 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #163 (line in Coconut source)
            return (_then)(putInt64be(len(_coconut_case_x_17)), _put_all(  #164 (line in Coconut source)
                ((_then)(_put(fmt, k, _arg(args, 0)), _put(fmt, v, _arg(args, 1)))  #165 (line in Coconut source)
                for k, v in sorted(_coconut_case_x_17.items(), key=_coconut.operator.itemgetter((0))))))  #166 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_abc.Set, _coconut.typing.cast(_abc.Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #168 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #168 (line in Coconut source)
            _coconut_case_x_18 = _coconut_sentinel  #168 (line in Coconut source)
            return _put_elems(  #168 (line in Coconut source)
                fmt, _arg(args, 0), sorted(_coconut_case_x_18))  #169 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #171 (line in Coconut source)
            _coconut_case_x_19 = _coconut_sentinel  #171 (line in Coconut source)
            return _put_elems(fmt, _arg(args, 0), _coconut_case_x_19)  #171 (line in Coconut source)
        _coconut_case_x_20 = _coconut_sentinel  #172 (line in Coconut source)
        return noInstance(fmt.name, _coconut_case_x_20)  #172 (line in Coconut source)


else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args, x', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": 'Put'})  #106 (line in Coconut source)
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
                    if (defines)(x, fmt.put_method):  #112 (line in Coconut source)

                        return _coconut_tail_call_of(asPutM)(method(x, fmt.put_method)())  #113 (line in Coconut source)
                    else:  #112 (line in Coconut source)
                        _coconut_match_check_0 = False  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #114 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #114 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)
                    if origin is not type(x) and (  #119 (line in Coconut source)
                        not _is_class(origin, object) or origin in (T.Any, object)):  #120 (line in Coconut source)

                        try:  #121 (line in Coconut source)
                            _coconut_tre_check_0 = _put_as is _coconut_recursive_func_0  #121 (line in Coconut source)
                        except _coconut.NameError:  #121 (line in Coconut source)
                            _coconut_tre_check_0 = False  #121 (line in Coconut source)
                        if _coconut_tre_check_0:  #121 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fmt, type(x), (), x)  #114 (line in Coconut source)
                            continue  #114 (line in Coconut source)
                        else:  #121 (line in Coconut source)
                            return _coconut_tail_call_of(_put_as)(fmt, type(x), (), x)  #121 (line in Coconut source)

                    else:  #119 (line in Coconut source)
                        _coconut_match_check_0 = False  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #122 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_0 = True  #122 (line in Coconut source)
                if _coconut_match_check_0:  #122 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #122 (line in Coconut source)
                    x = _coconut_match_set_name_x  #122 (line in Coconut source)
                    if (_is_class)(origin, FixedInt):  #122 (line in Coconut source)

                        return _coconut_tail_call_of(putBuilder)(_fixed(origin._bits // 8, "big", origin._signed, x))  #123 (line in Coconut source)
                    else:  #122 (line in Coconut source)
                        _coconut_match_check_0 = False  #122 (line in Coconut source)

            if not _coconut_match_check_0:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                    if _coconut_match_args[1] == bool:  #124 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_match_check_0:  #124 (line in Coconut source)
                    x = _coconut_match_set_name_x  #124 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(1 if x else 0)  #124 (line in Coconut source)

            if not _coconut_match_check_0:  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #125 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    x = _coconut_match_set_name_x  #125 (line in Coconut source)
                    if -(2**31) <= x < 2**31:  #125 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), putInt32be(x))  #125 (line in Coconut source)
                    else:  #125 (line in Coconut source)
                        _coconut_match_check_0 = False  #125 (line in Coconut source)

            if not _coconut_match_check_0:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #126 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)

                    return _coconut_tail_call_of((_then))((_then)(putWord8(1), putWord8(1 if x > 0 else 0xff)), _put_bytes(  #127 (line in Coconut source)
                        abs(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #130 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)
                    if (_is_class)(origin, Natural) and x < 2**64:  #134 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), putWord64be(int(x)))  #135 (line in Coconut source)
                    else:  #134 (line in Coconut source)
                        _coconut_match_check_0 = False  #130 (line in Coconut source)

            if not _coconut_match_check_0:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #136 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #136 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_match_check_0:  #136 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #136 (line in Coconut source)
                    x = _coconut_match_set_name_x  #136 (line in Coconut source)
                    if (_is_class)(origin, Natural):  #136 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(1), _put_bytes(  #137 (line in Coconut source)
                            int(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #138 (line in Coconut source)
                    else:  #136 (line in Coconut source)
                        _coconut_match_check_0 = False  #136 (line in Coconut source)

            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #140 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #140 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #140 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #140 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #140 (line in Coconut source)
                    x = _coconut_match_set_name_x  #140 (line in Coconut source)
                    if (_is_class)(origin, Fixed):  #140 (line in Coconut source)

                        return _coconut_tail_call_of(_put)(fmt, x.__fromEnum__())  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        _coconut_match_check_0 = False  #140 (line in Coconut source)

            if not _coconut_match_check_0:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    if _coconut_match_args[1] == float:  #141 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #141 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #141 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_match_check_0:  #141 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #141 (line in Coconut source)
                    x = _coconut_match_set_name_x  #141 (line in Coconut source)

                    return _coconut_tail_call_of(fmt.put_float)(x)  #141 (line in Coconut source)

            if not _coconut_match_check_0:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    if _coconut_match_args[1] == str:  #142 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    x = _coconut_match_set_name_x  #142 (line in Coconut source)

                    return _coconut_tail_call_of(_put_bytes)(x.encode("utf-8"))  #142 (line in Coconut source)

            if not _coconut_match_check_0:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #143 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #143 (line in Coconut source)
                    x = _coconut_match_set_name_x  #143 (line in Coconut source)
                    if (_is_class)(origin, (bytes, bytearray)):  #143 (line in Coconut source)

                        return _coconut_tail_call_of(_put_bytes)(bytes(x))  #143 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        _coconut_match_check_0 = False  #143 (line in Coconut source)

            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 4:  #144 (line in Coconut source)
                    if _coconut_match_args[3] is None:  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)

                    return _putNothing  #144 (line in Coconut source)

            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 4:  #145 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[3]  #145 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Nothing):  #145 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #145 (line in Coconut source)
                            if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(0)  #145 (line in Coconut source)

            if not _coconut_match_check_0:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #146 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #146 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3]  #146 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Just):  #146 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #146 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_15[0]  #146 (line in Coconut source)
                            if not _coconut_match_kwargs:  #146 (line in Coconut source)
                                _coconut_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_match_check_0:  #146 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #146 (line in Coconut source)
                    args = _coconut_match_set_name_args  #146 (line in Coconut source)
                    y = _coconut_match_set_name_y  #146 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, y, _arg(args, 0)))  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #147 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #147 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3]  #147 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Left):  #147 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #147 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_17[0]  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #147 (line in Coconut source)
                    args = _coconut_match_set_name_args  #147 (line in Coconut source)
                    l = _coconut_match_set_name_l  #147 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(0), _put(fmt, l, _arg(args, 0)))  #147 (line in Coconut source)

            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #148 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #148 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3]  #148 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Right):  #148 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Right, 'Right', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #148 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_19[0]  #148 (line in Coconut source)
                            if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #148 (line in Coconut source)
                    args = _coconut_match_set_name_args  #148 (line in Coconut source)
                    r = _coconut_match_set_name_r  #148 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, r, _arg(args, 1)))  #148 (line in Coconut source)

            if not _coconut_match_check_0:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                    if _coconut_match_args[1] == _Fraction:  #149 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #149 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(_put(  #149 (line in Coconut source)
                        fmt, x.  #150 (line in Coconut source)
                        numerator), _put(  #149 (line in Coconut source)
                        fmt, x.denominator))  #150 (line in Coconut source)

            if not _coconut_match_check_0:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #152 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #152 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[2]  #152 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut_match_temp_21[1] == Ellipsis):  #152 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_21[0]  #152 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_0 = True  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #152 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #152 (line in Coconut source)
                    x = _coconut_match_set_name_x  #152 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #152 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _put_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, tp, x)  #152 (line in Coconut source)

            if not _coconut_match_check_0:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #153 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #153 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #153 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_23  #153 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_0 = True  #153 (line in Coconut source)
                if _coconut_match_check_0:  #153 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #153 (line in Coconut source)
                    args = _coconut_match_set_name_args  #153 (line in Coconut source)
                    x = _coconut_match_set_name_x  #153 (line in Coconut source)

                    return _coconut_tail_call_of(_put_all)(  #153 (line in Coconut source)
                        (_put(fmt, y, _arg(args, i)) for i, y in enumerate(x)))  #154 (line in Coconut source)

            if not _coconut_match_check_0:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                    if _coconut_match_args[1] == NonEmpty:  #156 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #156 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #156 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_25  #156 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
                if _coconut_match_check_0:  #156 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #156 (line in Coconut source)
                    args = _coconut_match_set_name_args  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), [x.head, *x.tail])  #156 (line in Coconut source)

            if not _coconut_match_check_0:  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #157 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #157 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #157 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_27  #157 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_28  #157 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_29  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_0 = True  #157 (line in Coconut source)
                if _coconut_match_check_0:  #157 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #157 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #157 (line in Coconut source)
                    args = _coconut_match_set_name_args  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)
                    if (hasattr)(origin, "_fields") and origin is not Seq or _union_variants(origin):  #161 (line in Coconut source)

                        return _coconut_tail_call_of(_put_data)(fmt, origin, args, x)  #162 (line in Coconut source)
                    else:  #161 (line in Coconut source)
                        _coconut_match_check_0 = False  #157 (line in Coconut source)

            if not _coconut_match_check_0:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #163 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #163 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_31  #163 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, _abc.Mapping):  #163 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
                if _coconut_match_check_0:  #163 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #163 (line in Coconut source)
                    args = _coconut_match_set_name_args  #163 (line in Coconut source)
                    x = _coconut_match_set_name_x  #163 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putInt64be(len(x)), _put_all(  #164 (line in Coconut source)
                        ((_then)(_put(fmt, k, _arg(args, 0)), _put(fmt, v, _arg(args, 1)))  #165 (line in Coconut source)
                        for k, v in sorted(x.items(), key=_coconut.operator.itemgetter((0))))))  #166 (line in Coconut source)

            if not _coconut_match_check_0:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #168 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #168 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_33  #168 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, _abc.Set):  #168 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_0 = True  #168 (line in Coconut source)
                if _coconut_match_check_0:  #168 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #168 (line in Coconut source)
                    args = _coconut_match_set_name_args  #168 (line in Coconut source)
                    x = _coconut_match_set_name_x  #168 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(  #168 (line in Coconut source)
                        fmt, _arg(args, 0), sorted(x))  #169 (line in Coconut source)

            if not _coconut_match_check_0:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #171 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #171 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #171 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_35  #171 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_36, _abc.Iterable):  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
                if _coconut_match_check_0:  #171 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #171 (line in Coconut source)
                    args = _coconut_match_set_name_args  #171 (line in Coconut source)
                    x = _coconut_match_set_name_x  #171 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), x)  #171 (line in Coconut source)

            if not _coconut_match_check_0:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #172 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #172 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_0 = True  #172 (line in Coconut source)
                if _coconut_match_check_0:  #172 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #172 (line in Coconut source)
                    x = _coconut_match_set_name_x  #172 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)(fmt.name, x)  #172 (line in Coconut source)



            if _coconut_match_check_0 is False:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _put_as:', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)
            return None  #105 (line in Coconut source)

    _coconut_recursive_func_0 = _put_as  #105 (line in Coconut source)



_putNothing: Put = PutM.__mempty__()  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _then(a: Put, b: Put) -> Put:  #178 (line in Coconut source)
    return _coconut_tail_call_of(a.__mappend__)(b)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #178 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _put_all(puts: _coconut.typing.Iterable[Put]) -> Put:  #181 (line in Coconut source)
    return _coconut_tail_call_of(asPutM)(mconcat(puts))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #181 (line in Coconut source)


def _arg(args: T.Tuple[T.Any, ...], i: int) -> T.Any:  #184 (line in Coconut source)
    """The type of a container's elements, if it's known."""  #185 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #184 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _put_bytes(bs: bytes) -> Put:  #189 (line in Coconut source)
    return _coconut_tail_call_of((_then))(putInt64be(len(bs)), putByteString(bs))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_bytes)  #189 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _put_elems(fmt: _Format, tp: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> Put:  #192 (line in Coconut source)
    _coconut_where_elems_0 = list(xs)  #194 (line in Coconut source)


    return _coconut_tail_call_of((_then))(putInt64be(len(_coconut_where_elems_0)), _put_all((_put(fmt, x, tp) for x in _coconut_where_elems_0)))  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_elems)  #192 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def putList(xs: _coconut.typing.Iterable[T.Any]) -> Put:  #197 (line in Coconut source)
    """
    putList :: Binary t => [t] -> Put
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_put_elems)(_binary, T.Any, xs)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putList)  #197 (line in Coconut source)


def _variants(cls: T.Any) -> T.Tuple[T.Any, ...]:  #204 (line in Coconut source)
    """The variants of a union, or of the one that cls is a variant of (just cls, if there isn't one)."""  #205 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_0__ := _union_of(cls)) is None else __coconut_none_coalesce_0__)) or (cls,)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #204 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _tag_size(variants: T.Tuple[T.Any, ...]) -> int:  #209 (line in Coconut source)
    """How many bytes the number of a variant takes."""  #210 (line in Coconut source)
    if len(variants) == 1:  #213 (line in Coconut source)
        return 0  #213 (line in Coconut source)
    return _coconut_tail_call_of(((lambda bits: (bits + 7) // 8)))((len(variants) - 1).bit_length())  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_size)  #209 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _put_data(fmt: _Format, owner: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #218 (line in Coconut source)
    _coconut_where_cls_0: T.Any = type(x)  #222 (line in Coconut source)
    _coconut_where_variants_0 = _variants(_coconut_where_cls_0)  #223 (line in Coconut source)
    _coconut_where_size_0 = _tag_size(_coconut_where_variants_0)  #224 (line in Coconut source)


# Decoding:


    return _coconut_tail_call_of((_then))(putBuilder(_fixed(_coconut_where_size_0, "big", False, _coconut_where_variants_0.index(_coconut_where_cls_0))), _put_all(  #219 (line in Coconut source)
        (_put(fmt, getattr(x, name), tp) for name, tp in field_types(_coconut_where_cls_0, args, owner).items())))  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_data)  #218 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def get(tp: TypeForm[_coconut_typevar_A_0]) -> Get[_coconut_typevar_A_0]:  #230 (line in Coconut source)
    """
    get :: Binary t => Get t
    -- decodes a tp
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_get)(_binary, tp)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _get(fmt: _Format, tp: T.Any) -> Get[T.Any]:  #238 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #240 (line in Coconut source)


    return _coconut_tail_call_of(_get_as)(fmt, _coconut_where_origin_1, _coconut_where_args_1)  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #238 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def _get_integer(tag: int) -> Get[int]:  #243 (line in Coconut source)
    if tag == 0:  #244 (line in Coconut source)
        return getInt32be  #244 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(lambda sign:  #244 (line in Coconut source)
        _get_bytes.__fmap__(  #245 (line in Coconut source)
            lambda bs: (1 if sign == 1 else -1) * int.from_bytes(bs, "little")))  #246 (line in Coconut source)


#: a size and then that many bytes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_integer)  #243 (line in Coconut source)


_get_bytes: Get[bytes] = getInt64be.__bind__(getByteString)  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #252 (line in Coconut source)


if TYPE_CHECKING:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def _get_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...]) -> Get[T.Any]:  #255 (line in Coconut source)
        """get, given the type's origin and arguments."""  #255 (line in Coconut source)

        _coconut_case_origin_7 = origin  #258 (line in Coconut source)
        if (defines)(_coconut_case_origin_7, fmt.get_method):  #261 (line in Coconut source)
            return method(_coconut_case_origin_7, fmt.get_method)(*args)  #262 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #263 (line in Coconut source)
        if _coconut_case_origin_8 is None or _coconut_case_origin_8 is type(None):  #263 (line in Coconut source)
            return Get.__pure__(None)  #263 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #264 (line in Coconut source)
        if not _is_class(_coconut_case_origin_9, object) or _coconut_case_origin_9 in (T.Any, object):  #264 (line in Coconut source)
            raise TypeError(  #265 (line in Coconut source)
                f"no {fmt.name} instance for {_coconut_case_origin_9!r} (decoding needs a specific type)")  #266 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #268 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_10, FixedInt):  #268 (line in Coconut source)
            return _get_int(_coconut_case_origin_10._bits // 8, "big", _coconut_case_origin_10._signed).__fmap__(_coconut_case_origin_10)  #269 (line in Coconut source)
        _coconut_case_item_11 = origin  #270 (line in Coconut source)
        if _coconut.bool():  #270 (line in Coconut source)
            return getWord8.__bind__(_get_bool)  #270 (line in Coconut source)
        _coconut_case_item_12 = origin  #271 (line in Coconut source)
        if _coconut.bool():  #271 (line in Coconut source)
            return getWord8.__bind__(_get_integer)  #271 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #272 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_11, Natural):  #272 (line in Coconut source)
            return getWord8.__bind__(lambda tag:  #272 (line in Coconut source)
                getWord64be if tag == 0 else _get_bytes.__fmap__(_coconut_complex_partial(int.from_bytes, {1: "little"}, 2, ()))  #273 (line in Coconut source)
                ).__fmap__(_coconut_case_origin_11)  #274 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #275 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_12, Fixed):  #278 (line in Coconut source)
            return _get(fmt, int).__fmap__(_coconut_case_origin_12.MkFixed)  #279 (line in Coconut source)
        _coconut_case_item_13 = origin  #280 (line in Coconut source)
        if _coconut.bool():  #280 (line in Coconut source)
            return fmt.get_float  #280 (line in Coconut source)
        _coconut_case_item_14 = origin  #281 (line in Coconut source)
        if _coconut.bool():  #281 (line in Coconut source)
            return _get_bytes.__fmap__(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #281 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_sentinel  #282 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_13, (bytes, bytearray)):  #285 (line in Coconut source)
            return _get_bytes.__fmap__(_coconut_case_origin_13)  #286 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_sentinel  #287 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_14, Maybe):  #287 (line in Coconut source)
            return getWord8.__bind__(lambda tag:  #287 (line in Coconut source)
                Get.__pure__(nothing) if tag == 0 else _get(fmt, _arg(args, 0)).__fmap__(Just))  #288 (line in Coconut source)
        _coconut_case_origin_15 = _coconut_sentinel  #290 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_15, Either):  #290 (line in Coconut source)
            return getWord8.__bind__(lambda tag:  #290 (line in Coconut source)
                _get(fmt, _arg(args, 0)).__fmap__(Left) if tag == 0 else _get(  #291 (line in Coconut source)
                    fmt, _arg(args, 1)  #292 (line in Coconut source)
                ).__fmap__(Right))  #293 (line in Coconut source)
        _coconut_case_item_15 = origin  #295 (line in Coconut source)
        if _coconut.bool():  #295 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #296 (line in Coconut source)
            else:  #296 (line in Coconut source)
                @_coconut_tco  #296 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #296 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
                    _coconut_match_check_1 = False  #296 (line in Coconut source)
                    if TYPE_CHECKING:  #296 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #296 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_sentinel  #296 (line in Coconut source)
                        n = _coconut_sentinel  #296 (line in Coconut source)
                        d = _coconut_sentinel  #296 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_args[0]  #296 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #296 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_38[0]  #296 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_38[1]  #296 (line in Coconut source)
                            if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                _coconut_match_check_1 = True  #296 (line in Coconut source)
                    if _coconut_match_check_1:  #296 (line in Coconut source)
                        n = _coconut_match_set_name_n  #296 (line in Coconut source)
                        d = _coconut_match_set_name_d  #296 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #296 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #296 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                    return _coconut_tail_call_of(_Fraction)(n, d)  #296 (line in Coconut source)

            return _get_all(fmt, [int, int]).__fmap__(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #295 (line in Coconut source)
        _coconut_case_item_16 = origin  #296 (line in Coconut source)
        _coconut_case_item_17 = args  #296 (line in Coconut source)
        if _coconut.bool():  #296 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #296 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #296 (line in Coconut source)
            _coconut_case_item_18 = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #296 (line in Coconut source)
            tp = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #296 (line in Coconut source)
            return _get_elems(fmt, tp).__fmap__(tuple)  #296 (line in Coconut source)
        _coconut_case_item_19 = origin  #297 (line in Coconut source)
        if _coconut.bool():  #297 (line in Coconut source)
            return _get_all(fmt, args).__fmap__(tuple)  #297 (line in Coconut source)
        _coconut_case_item_20 = origin  #298 (line in Coconut source)
        if _coconut.bool():  #298 (line in Coconut source)
            return _get_elems(fmt, _arg(args, 0)).__bind__(_get_nonempty)  #298 (line in Coconut source)
        _coconut_case_item_21 = origin  #299 (line in Coconut source)
        if _coconut.bool():  #299 (line in Coconut source)
            return _get_elems(fmt, _arg(args, 0)).__fmap__(lambda xs: Seq(*xs))  #299 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_sentinel  #300 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_16, "_fields"):  #303 (line in Coconut source)
            return _get_data(fmt, _coconut_case_origin_16, args, _coconut_case_origin_16)  #304 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_sentinel  #305 (line in Coconut source)
        if _union_variants(_coconut_case_origin_17):  #305 (line in Coconut source)
            return _get_variant(  #305 (line in Coconut source)
                fmt, _variants(_coconut_case_origin_17), args, _coconut_case_origin_17)  #306 (line in Coconut source)
        _coconut_case_origin_18 = _coconut_sentinel  #308 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_18, _abc.Mapping):  #308 (line in Coconut source)
            return getInt64be.__bind__(lambda n: _get_many(n, _get_all(fmt, [_arg(args, 0), _arg(args, 1)]), None)).__fmap__(lambda pairs:  #309 (line in Coconut source)
                _coconut_frozendict({k: v for k, v in pairs}))  #310 (line in Coconut source)
        _coconut_case_origin_19 = _coconut_sentinel  #312 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_19, _abc.Set):  #312 (line in Coconut source)
            return _get_elems(  #312 (line in Coconut source)
                fmt, _arg(args, 0)  #313 (line in Coconut source)
                ).__fmap__(frozenset)  #314 (line in Coconut source)
        _coconut_case_origin_20 = _coconut_sentinel  #315 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_20, _abc.Iterable):  #318 (line in Coconut source)
            return _get_elems(fmt, _arg(args, 0))  #319 (line in Coconut source)
        _coconut_case_origin_21 = _coconut_sentinel  #320 (line in Coconut source)
        return noInstance(fmt.name, _coconut_case_origin_21)  #320 (line in Coconut source)


else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Get[T.Any]'})  #256 (line in Coconut source)
    def _get_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
        """get, given the type's origin and arguments."""  #255 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #255 (line in Coconut source)
        if not _coconut_match_check_2:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #258 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #258 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #258 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_39  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_40  #258 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_41  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_match_check_2:  #258 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #258 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #258 (line in Coconut source)
                args = _coconut_match_set_name_args  #258 (line in Coconut source)
                if (defines)(origin, fmt.get_method):  #261 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, fmt.get_method))(*args)  #262 (line in Coconut source)
                else:  #261 (line in Coconut source)
                    _coconut_match_check_2 = False  #258 (line in Coconut source)

        if not _coconut_match_check_2:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_2 = True  #263 (line in Coconut source)
            if _coconut_match_check_2:  #263 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #263 (line in Coconut source)
                if origin is None or origin is type(None):  #263 (line in Coconut source)

                    return _coconut_tail_call_of(Get.__pure__)(None)  #263 (line in Coconut source)
                else:  #263 (line in Coconut source)
                    _coconut_match_check_2 = False  #263 (line in Coconut source)

        if not _coconut_match_check_2:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_2 = True  #264 (line in Coconut source)
            if _coconut_match_check_2:  #264 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #264 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #264 (line in Coconut source)
                if not _is_class(origin, object) or origin in (T.Any, object):  #264 (line in Coconut source)

                    raise TypeError(  #265 (line in Coconut source)
                        f"no {fmt.name} instance for {origin!r} (decoding needs a specific type)")  #266 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut_match_check_2 = False  #264 (line in Coconut source)

        if not _coconut_match_check_2:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_2 = True  #268 (line in Coconut source)
            if _coconut_match_check_2:  #268 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #268 (line in Coconut source)
                if (_is_class)(origin, FixedInt):  #268 (line in Coconut source)

                    return _coconut_tail_call_of(_get_int(origin._bits // 8, "big", origin._signed).__fmap__)(origin)  #269 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_2 = False  #268 (line in Coconut source)

        if not _coconut_match_check_2:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 3:  #270 (line in Coconut source)
                if _coconut_match_args[1] == bool:  #270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #270 (line in Coconut source)
                        _coconut_match_check_2 = True  #270 (line in Coconut source)
            if _coconut_match_check_2:  #270 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_bool)  #270 (line in Coconut source)

        if not _coconut_match_check_2:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 3:  #271 (line in Coconut source)
                if _coconut_match_args[1] == int:  #271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                        _coconut_match_check_2 = True  #271 (line in Coconut source)
            if _coconut_match_check_2:  #271 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_integer)  #271 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #272 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #272 (line in Coconut source)
                if (_is_class)(origin, Natural):  #272 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__(lambda tag:  #272 (line in Coconut source)
                        getWord64be if tag == 0 else _get_bytes.__fmap__(_coconut_complex_partial(int.from_bytes, {1: "little"}, 2, ()))  #273 (line in Coconut source)
                        ).__fmap__)(origin)  #274 (line in Coconut source)
                else:  #272 (line in Coconut source)
                    _coconut_match_check_2 = False  #272 (line in Coconut source)

        if not _coconut_match_check_2:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_2 = True  #275 (line in Coconut source)
            if _coconut_match_check_2:  #275 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #275 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #275 (line in Coconut source)
                if (_is_class)(origin, Fixed):  #278 (line in Coconut source)

                    return _coconut_tail_call_of(_get(fmt, int).__fmap__)(origin.MkFixed)  #279 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_2 = False  #275 (line in Coconut source)

        if not _coconut_match_check_2:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                if _coconut_match_args[1] == float:  #280 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_2 = True  #280 (line in Coconut source)
            if _coconut_match_check_2:  #280 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #280 (line in Coconut source)

                return fmt.get_float  #280 (line in Coconut source)

        if not _coconut_match_check_2:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 3:  #281 (line in Coconut source)
                if _coconut_match_args[1] == str:  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_2 = True  #281 (line in Coconut source)
            if _coconut_match_check_2:  #281 (line in Coconut source)

                return _coconut_tail_call_of(_get_bytes.__fmap__)(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #281 (line in Coconut source)

        if not _coconut_match_check_2:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #282 (line in Coconut source)
                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                    _coconut_match_check_2 = True  #282 (line in Coconut source)
            if _coconut_match_check_2:  #282 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #282 (line in Coconut source)
                if (_is_class)(origin, (bytes, bytearray)):  #285 (line in Coconut source)

                    return _coconut_tail_call_of(_get_bytes.__fmap__)(origin)  #286 (line in Coconut source)
                else:  #285 (line in Coconut source)
                    _coconut_match_check_2 = False  #282 (line in Coconut source)

        if not _coconut_match_check_2:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #287 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #287 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #287 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_42  #287 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_43  #287 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_44  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_2 = True  #287 (line in Coconut source)
            if _coconut_match_check_2:  #287 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #287 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #287 (line in Coconut source)
                args = _coconut_match_set_name_args  #287 (line in Coconut source)
                if (_is_class)(origin, Maybe):  #287 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #287 (line in Coconut source)
                        Get.__pure__(nothing) if tag == 0 else _get(fmt, _arg(args, 0)).__fmap__(Just))  #288 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    _coconut_match_check_2 = False  #287 (line in Coconut source)

        if not _coconut_match_check_2:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #290 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #290 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #290 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_45  #290 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_46  #290 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_47  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_2 = True  #290 (line in Coconut source)
            if _coconut_match_check_2:  #290 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #290 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #290 (line in Coconut source)
                args = _coconut_match_set_name_args  #290 (line in Coconut source)
                if (_is_class)(origin, Either):  #290 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #290 (line in Coconut source)
                        _get(fmt, _arg(args, 0)).__fmap__(Left) if tag == 0 else _get(  #291 (line in Coconut source)
                            fmt, _arg(args, 1)  #292 (line in Coconut source)
                        ).__fmap__(Right))  #293 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    _coconut_match_check_2 = False  #290 (line in Coconut source)

        if not _coconut_match_check_2:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                if _coconut_match_args[1] == _Fraction:  #295 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_2 = True  #295 (line in Coconut source)
            if _coconut_match_check_2:  #295 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #295 (line in Coconut source)

                if TYPE_CHECKING:  #296 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    @_coconut_tco  #296 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #296 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
                        _coconut_match_check_1 = False  #296 (line in Coconut source)
                        if TYPE_CHECKING:  #296 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #296 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_sentinel  #296 (line in Coconut source)
                            n = _coconut_sentinel  #296 (line in Coconut source)
                            d = _coconut_sentinel  #296 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_args[0]  #296 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #296 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_38[0]  #296 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_38[1]  #296 (line in Coconut source)
                                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                    _coconut_match_check_1 = True  #296 (line in Coconut source)
                        if _coconut_match_check_1:  #296 (line in Coconut source)
                            n = _coconut_match_set_name_n  #296 (line in Coconut source)
                            d = _coconut_match_set_name_d  #296 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #296 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
                        if _coconut_match_check_1 is False:  #296 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                        return _coconut_tail_call_of(_Fraction)(n, d)  #296 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, [int, int]).__fmap__)(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #295 (line in Coconut source)

        if not _coconut_match_check_2:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #296 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #296 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2]  #296 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2) and (_coconut_match_temp_48[1] == Ellipsis):  #296 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[0]  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_2 = True  #296 (line in Coconut source)
            if _coconut_match_check_2:  #296 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #296 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #296 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #296 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, tp).__fmap__)(tuple)  #296 (line in Coconut source)

        if not _coconut_match_check_2:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #297 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #297 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #297 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_49  #297 (line in Coconut source)
                    if not _coconut_match_kwargs:  #297 (line in Coconut source)
                        _coconut_match_check_2 = True  #297 (line in Coconut source)
            if _coconut_match_check_2:  #297 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #297 (line in Coconut source)
                args = _coconut_match_set_name_args  #297 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, args).__fmap__)(tuple)  #297 (line in Coconut source)

        if not _coconut_match_check_2:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                if _coconut_match_args[1] == NonEmpty:  #298 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #298 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #298 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_50  #298 (line in Coconut source)
                    if not _coconut_match_kwargs:  #298 (line in Coconut source)
                        _coconut_match_check_2 = True  #298 (line in Coconut source)
            if _coconut_match_check_2:  #298 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #298 (line in Coconut source)
                args = _coconut_match_set_name_args  #298 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__bind__)(_get_nonempty)  #298 (line in Coconut source)

        if not _coconut_match_check_2:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                if _coconut_match_args[1] == Seq:  #299 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #299 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #299 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_51  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_2 = True  #299 (line in Coconut source)
            if _coconut_match_check_2:  #299 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #299 (line in Coconut source)
                args = _coconut_match_set_name_args  #299 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__fmap__)(lambda xs: Seq(*xs))  #299 (line in Coconut source)

        if not _coconut_match_check_2:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #300 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #300 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #300 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_52  #300 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_53  #300 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_54  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_2 = True  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #300 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #300 (line in Coconut source)
                args = _coconut_match_set_name_args  #300 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #303 (line in Coconut source)

                    return _coconut_tail_call_of(_get_data)(fmt, origin, args, origin)  #304 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_2 = False  #300 (line in Coconut source)

        if not _coconut_match_check_2:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #305 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #305 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #305 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_55  #305 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_56  #305 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_57  #305 (line in Coconut source)
                if not _coconut_match_kwargs:  #305 (line in Coconut source)
                    _coconut_match_check_2 = True  #305 (line in Coconut source)
            if _coconut_match_check_2:  #305 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #305 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #305 (line in Coconut source)
                args = _coconut_match_set_name_args  #305 (line in Coconut source)
                if _union_variants(origin):  #305 (line in Coconut source)

                    return _coconut_tail_call_of(_get_variant)(  #305 (line in Coconut source)
                        fmt, _variants(origin), args, origin)  #306 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    _coconut_match_check_2 = False  #305 (line in Coconut source)

        if not _coconut_match_check_2:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #308 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #308 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #308 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_58  #308 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_59  #308 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_60  #308 (line in Coconut source)
                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                    _coconut_match_check_2 = True  #308 (line in Coconut source)
            if _coconut_match_check_2:  #308 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #308 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #308 (line in Coconut source)
                args = _coconut_match_set_name_args  #308 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #308 (line in Coconut source)

                    return _coconut_tail_call_of(getInt64be.__bind__(lambda n: _get_many(n, _get_all(fmt, [_arg(args, 0), _arg(args, 1)]), None)).__fmap__)(lambda pairs:  #309 (line in Coconut source)
                        _coconut_frozendict({k: v for k, v in pairs}))  #310 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut_match_check_2 = False  #308 (line in Coconut source)

        if not _coconut_match_check_2:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #312 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #312 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #312 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_61  #312 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_62  #312 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_63  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_2 = True  #312 (line in Coconut source)
            if _coconut_match_check_2:  #312 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #312 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #312 (line in Coconut source)
                args = _coconut_match_set_name_args  #312 (line in Coconut source)
                if (_is_class)(origin, _abc.Set):  #312 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems(  #312 (line in Coconut source)
                        fmt, _arg(args, 0)  #313 (line in Coconut source)
                        ).__fmap__)(frozenset)  #314 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    _coconut_match_check_2 = False  #312 (line in Coconut source)

        if not _coconut_match_check_2:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #315 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #315 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #315 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_64  #315 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_65  #315 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_66  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_match_check_2:  #315 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #315 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #315 (line in Coconut source)
                args = _coconut_match_set_name_args  #315 (line in Coconut source)
                if (_is_class)(origin, _abc.Iterable):  #318 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems)(fmt, _arg(args, 0))  #319 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    _coconut_match_check_2 = False  #315 (line in Coconut source)

        if not _coconut_match_check_2:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #320 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_2 = True  #320 (line in Coconut source)
            if _coconut_match_check_2:  #320 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #320 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #320 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(fmt.name, origin)  #320 (line in Coconut source)



        if _coconut_match_check_2 is False:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_as:', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)




@_coconut_tco  #323 (line in Coconut source)
def _get_bool(n: int) -> Get[bool]:  #323 (line in Coconut source)
    if n in (0, 1):  #326 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(n == 1)  #325 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)(f"Could not map value {n} to Bool")  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_bool)  #323 (line in Coconut source)


if TYPE_CHECKING:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    def _get_nonempty(xs: T.List[T.Any]) -> Get[NonEmpty[T.Any]]:  #331 (line in Coconut source)

        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #333 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #333 (line in Coconut source)
            return Get.__pure__(NonEmpty(x, _coconut_case_xs_0))  #333 (line in Coconut source)
        return Get.__fail__("NonEmpty.fromList: empty list")  #334 (line in Coconut source)


else:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Get[NonEmpty[T.Any]]'})  #332 (line in Coconut source)
    def _get_nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #331 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #331 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #331 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #331 (line in Coconut source)
        if not _coconut_match_check_3:  #333 (line in Coconut source)
            if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #333 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) >= 1):  #333 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_67[0]  #333 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut.list(_coconut_match_temp_67)[1:]  #333 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_68  #333 (line in Coconut source)
                    if not _coconut_match_kwargs:  #333 (line in Coconut source)
                        _coconut_match_check_3 = True  #333 (line in Coconut source)
            if _coconut_match_check_3:  #333 (line in Coconut source)
                x = _coconut_match_set_name_x  #333 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #333 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #333 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(NonEmpty(x, xs))  #333 (line in Coconut source)

        if not _coconut_match_check_3:  #334 (line in Coconut source)
            if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_3 = True  #334 (line in Coconut source)
            if _coconut_match_check_3:  #334 (line in Coconut source)

                return _coconut_tail_call_of(Get.__fail__)("NonEmpty.fromList: empty list")  #334 (line in Coconut source)



        if _coconut_match_check_3 is False:  #331 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_nonempty:', _coconut_match_args, _coconut_match_kwargs)  #331 (line in Coconut source)




@_coconut_tco  #337 (line in Coconut source)
def _get_many(n: int, m: Get[T.Any], got: T.Any) -> Get[T.List[T.Any]]:  #337 (line in Coconut source)
    """Runs m n times; got is the results so far, last to first, as a linked list."""  #338 (line in Coconut source)
    if n > 0:  #341 (line in Coconut source)
        return _coconut_tail_call_of(m.__bind__)(lambda x: _get_many(n - 1, m, (x, got)))  #340 (line in Coconut source)
    return _coconut_tail_call_of(Get.__pure__)(list(unfold(ident, got))[::-1])  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_many)  #337 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _get_elems(fmt: _Format, tp: T.Any) -> Get[T.List[T.Any]]:  #346 (line in Coconut source)
    return _coconut_tail_call_of(getInt64be.__bind__)(lambda n: _get_many(n, _get(fmt, tp), None))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_elems)  #346 (line in Coconut source)


def _get_all(fmt: _Format, tps: _coconut.typing.Sequence[T.Any]) -> Get[T.List[T.Any]]:  #350 (line in Coconut source)
    """One of each type."""  #351 (line in Coconut source)
    return reduce(  #352 (line in Coconut source)
        lambda m, tp: m.__bind__(lambda xs: _get(fmt, tp).__fmap__(lambda x: xs + [x,])),  #353 (line in Coconut source)
        tps,  #354 (line in Coconut source)
        T.cast(Get[T.List[T.Any]], Get.__pure__([])))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_all)  #350 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _get_data(  #359 (line in Coconut source)
    fmt: _Format,  #360 (line in Coconut source)
    cls: T.Any,  #361 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #362 (line in Coconut source)
    owner: T.Any  #363 (line in Coconut source)
    ) -> Get[T.Any]:  #364 (line in Coconut source)
    """A cls, which is owner or a variant of it."""  #365 (line in Coconut source)
    return _coconut_tail_call_of(_get_all(fmt, (tuple)(field_types(cls, args, owner).values())).__fmap__)(  #366 (line in Coconut source)
        lambda xs: cls(*xs))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_data)  #359 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _get_variant(  #371 (line in Coconut source)
    fmt: _Format,  #372 (line in Coconut source)
    variants: T.Tuple[T.Any, ...],  #373 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #374 (line in Coconut source)
    owner: T.Any  #375 (line in Coconut source)
    ) -> Get[T.Any]:  #376 (line in Coconut source)
    return _coconut_tail_call_of(_get_int(_tag_size(variants), "big", False).__bind__)(lambda tag:  #377 (line in Coconut source)
        _get_data(fmt, variants[tag], args, owner) if tag < len(variants)  #378 (line in Coconut source)
        else Get.__fail__("Unknown encoding for constructor"))  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_variant)  #371 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _put_scaled(x: float) -> Put:  #383 (line in Coconut source)
    _coconut_where_m_0, _coconut_where_e_0 = decodeFloat(x)  #385 (line in Coconut source)


    return _coconut_tail_call_of((_then))(_put(_binary, _coconut_where_m_0), putInt64be(_coconut_where_e_0))  #384 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_scaled)  #383 (line in Coconut source)


_binary = _Format(  #388 (line in Coconut source)
    put_method="__putBinary__",  #389 (line in Coconut source)
    get_method="__getBinary__",  #390 (line in Coconut source)
    name="Binary",  #391 (line in Coconut source)
    put_float=_put_scaled,  #392 (line in Coconut source)
    get_float=getWord8.__bind__(_get_integer).__bind__(  #393 (line in Coconut source)
        lambda m: getInt64be.__fmap__(lambda e: encodeFloat(m, e))))  #394 (line in Coconut source)


# Whole values:


@_coconut_tco  #402 (line in Coconut source)
def encode(x: T.Any, tp: T.Any=T.Any) -> bytes:  #402 (line in Coconut source)
    """
    encode :: Binary a => a -> ByteString
    -- encodes x as a tp (by default, as whatever type it is)
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(runPut)(put(x, tp))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #402 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #410 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_1], bs: bytes) -> _coconut_typevar_A_1:  #410 (line in Coconut source)
    """
    decode :: Binary a => ByteString -> a
    -- raises an ErrorCall if bs isn't a tp (see decodeOrFail)
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(runGet)(get(tp), bs)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #410 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def decodeOrFail(tp: TypeForm[_coconut_typevar_A_2], bs: bytes) -> Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, _coconut_typevar_A_2])]:  #418 (line in Coconut source)
    """
    decodeOrFail :: Binary a => ByteString -> Either (ByteString, ByteOffset, String) (ByteString, ByteOffset, a)
    -- the unused input, how much was used, and the error or the result
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(runGetOrFail)(get(tp), bs)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeOrFail)  #418 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def encodeFile(path: str, x: T.Any, tp: T.Any=T.Any) -> IO[Unit]:  #426 (line in Coconut source)
    """
    encodeFile :: Binary a => FilePath -> a -> IO ()
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, encode(x, tp))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #426 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def decodeFile(tp: TypeForm[_coconut_typevar_A_3], path: str) -> IO[_coconut_typevar_A_3]:  #433 (line in Coconut source)
    """
    decodeFile :: Binary a => FilePath -> IO a
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_partial(decode, tp))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #433 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def decodeFileOrFail(tp: TypeForm[_coconut_typevar_A_4], path: str) -> IO[Either[(_coconut.typing.Tuple[int, str]), _coconut_typevar_A_4]]:  #440 (line in Coconut source)
    """
    decodeFileOrFail :: Binary a => FilePath -> IO (Either (ByteOffset, String) a)
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_base_compose(_coconut_partial(decodeOrFail, tp), (_file_result, 0, False)))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileOrFail)  #440 (line in Coconut source)


if TYPE_CHECKING:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def _file_result(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> Either[(_coconut.typing.Tuple[int, str]), T.Any]:  #447 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #447 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #447 (line in Coconut source)
                pass  #447 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #447 (line in Coconut source)
                _coconut.match_unhandled(result)  #447 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(result)[0]  #447 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #447 (line in Coconut source)
                    pass  #447 (line in Coconut source)
                else:  #447 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #447 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #447 (line in Coconut source)
                _coconut.match_unhandled(result)  #447 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(result)[0]  #447 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #447 (line in Coconut source)
                    pass  #447 (line in Coconut source)
                else:  #447 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #447 (line in Coconut source)
            else:  #447 (line in Coconut source)
                _coconut.match_must_be_total(result)  #447 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #449 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #450 (line in Coconut source)
        if _coconut.isinstance(result, Left) and _coconut.bool():  #449 (line in Coconut source)
            _coconut_case_item_22 = _coconut.fields_of(Left)(result)[0]  #449 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #449 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) == 3  #449 (line in Coconut source)
            offset = _coconut_case_item_22[1]  # pyright: ignore[reportGeneralTypeIssues]  #449 (line in Coconut source)
            msg = _coconut_case_item_22[2]  # pyright: ignore[reportGeneralTypeIssues]  #449 (line in Coconut source)
            return Left((offset, msg))  #449 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #450 (line in Coconut source)
            _coconut_case_item_23 = _coconut.fields_of(Right)(result)[0]  #450 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_23, (_coconut.str, _coconut.bytes))  #450 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 3  #450 (line in Coconut source)
            x = _coconut_case_item_23[2]  # pyright: ignore[reportGeneralTypeIssues]  #450 (line in Coconut source)
            return Right(x)  #450 (line in Coconut source)


        raise _coconut.NotImplementedError  #447 (line in Coconut source)
else:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]', "return": 'Either[(_coconut.typing.Tuple[int, str]), T.Any]'})  #448 (line in Coconut source)
    def _file_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
        if not _coconut_match_check_4:  #449 (line in Coconut source)
            if _coconut_match_args_len == 1:  #449 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #449 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Left):  #449 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Left, 'Left', 1)  # type: _coconut_matched_fields  #449 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #449 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70[0]  #449 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_71) == 3):  #449 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_71[1]  #449 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_71[2]  #449 (line in Coconut source)
                            if not _coconut_match_kwargs:  #449 (line in Coconut source)
                                _coconut_match_check_4 = True  #449 (line in Coconut source)
            if _coconut_match_check_4:  #449 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #449 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #449 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)):  #449 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #449 (line in Coconut source)

                return _coconut_tail_call_of(Left)((offset, msg))  #449 (line in Coconut source)

        if not _coconut_match_check_4:  #450 (line in Coconut source)
            if _coconut_match_args_len == 1:  #450 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #450 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Right):  #450 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, Right, 'Right', 1)  # type: _coconut_matched_fields  #450 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #450 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73[0]  #450 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 3):  #450 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[2]  #450 (line in Coconut source)
                            if not _coconut_match_kwargs:  #450 (line in Coconut source)
                                _coconut_match_check_4 = True  #450 (line in Coconut source)
            if _coconut_match_check_4:  #450 (line in Coconut source)
                x = _coconut_match_set_name_x  #450 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #450 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #450 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #450 (line in Coconut source)



        if _coconut_match_check_4 is False:  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result:', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)




class Binary(T.Protocol):  #453 (line in Coconut source)
    """
    class Binary t where
        put :: t -> Put
        get :: Get t
    """  #458 (line in Coconut source)
    def __putBinary__(self) -> Put:  #459 (line in Coconut source)
        ...  #459 (line in Coconut source)


    @staticmethod  #461 (line in Coconut source)
    def __getBinary__(*args: T.Any) -> Get[T.Any]:  #462 (line in Coconut source)
        ...  #462 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #462 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #462 (line in Coconut source)

__all__ = [  #465 (line in Coconut source)
    "Binary",  #466 (line in Coconut source)
    "put",  #467 (line in Coconut source)
    "get",  #468 (line in Coconut source)
    "putList",  #469 (line in Coconut source)
    "Get",  #470 (line in Coconut source)
    "Put",  #471 (line in Coconut source)
    "putWord8",  #472 (line in Coconut source)
    "getWord8",  #473 (line in Coconut source)
    "encode",  #474 (line in Coconut source)
    "decode",  #475 (line in Coconut source)
    "decodeOrFail",  #476 (line in Coconut source)
    "encodeFile",  #477 (line in Coconut source)
    "decodeFile",  #478 (line in Coconut source)
    "decodeFileOrFail"]  #479 (line in Coconut source)
