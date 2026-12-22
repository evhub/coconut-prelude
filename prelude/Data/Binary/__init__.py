#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63b5c840

# Compiled with Coconut version 3.4.0-post_dev17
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.util import type_parts  #38 (line in Coconut source)
from prelude.util import field_types  #38 (line in Coconut source)
from prelude.util import _union_of  #38 (line in Coconut source)
from prelude.util import _union_variants  #38 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #39 (line in Coconut source)
from prelude.Data.Binary.Get import getWord8  #39 (line in Coconut source)
from prelude.Data.Binary.Get import getInt32be  #39 (line in Coconut source)
from prelude.Data.Binary.Get import getInt64be  #39 (line in Coconut source)
from prelude.Data.Binary.Get import getByteString  #39 (line in Coconut source)
from prelude.Data.Binary.Get import runGet  #39 (line in Coconut source)
from prelude.Data.Binary.Get import runGetOrFail  #39 (line in Coconut source)
from prelude.Data.Binary.Get import _get_int  #39 (line in Coconut source)
from prelude.Data.Binary.Put import PutM  #49 (line in Coconut source)
from prelude.Data.Binary.Put import Put  #49 (line in Coconut source)
from prelude.Data.Binary.Put import asPutM  #49 (line in Coconut source)
from prelude.Data.Binary.Put import putWord8  #49 (line in Coconut source)
from prelude.Data.Binary.Put import putInt32be  #49 (line in Coconut source)
from prelude.Data.Binary.Put import putInt64be  #49 (line in Coconut source)
from prelude.Data.Binary.Put import putByteString  #49 (line in Coconut source)
from prelude.Data.Binary.Put import putBuilder  #49 (line in Coconut source)
from prelude.Data.Binary.Put import runPut  #49 (line in Coconut source)
from prelude.Data.ByteString.Builder import _fixed  #60 (line in Coconut source)
from prelude.Data.Int import FixedInt  #61 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #62 (line in Coconut source)
from prelude.Data.Sequence import Seq  #63 (line in Coconut source)
import prelude.Data.ByteString as _B  #64 (line in Coconut source)


# Encoding:


class _Format(_coconut.typing.NamedTuple("_Format", [("put_method", 'str'), ("get_method", 'str'), ("name", 'str'), ("put_float", '_coconut.typing.Callable[[float], Put]'), ("get_float", 'Get[float]')])):  #70 (line in Coconut source)
    """
    What sets apart the encodings that share these instances (binary's and
    cereal's): the methods that a type can define, and how floats look.
    """  #74 (line in Coconut source)


    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('put_method', 'get_method', 'name', 'put_float', 'get_float')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        put_method: str  #70 (line in Coconut source)
        get_method: str  #70 (line in Coconut source)
        name: str  #70 (line in Coconut source)
        put_float: _coconut.typing.Callable[[float], Put]  #70 (line in Coconut source)
        get_float: Get[float]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (put_method, get_method, name, put_float, get_float,) = _coconut.data_field_getters(5)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('put_method', 'get_method', 'name', 'put_float', 'get_float'))  #70 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def put(x: T.Any, tp: T.Any=T.Any) -> Put:  #77 (line in Coconut source)
    """
    put :: Binary t => t -> Put
    -- encodes x as a tp (by default, as whatever type it is)
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(_put)(_binary, x, tp)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _put(fmt: _Format, x: T.Any, tp: T.Any=T.Any) -> Put:  #85 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #87 (line in Coconut source)


    return _coconut_tail_call_of(_put_as)(fmt, _coconut_where_origin_0, _coconut_where_args_0, x)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #85 (line in Coconut source)


def _is_class(origin: T.Any, *classes: type) -> bool:  #90 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, classes)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #90 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def _put_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #94 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args, x', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": 'Put'})  #95 (line in Coconut source)
    def _put_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #94 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #94 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #94 (line in Coconut source)
        while True:  #94 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #94 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                    fmt = _coconut_sentinel  #97 (line in Coconut source)
                    x = _coconut_sentinel  #97 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #97 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #97 (line in Coconut source)
                    x = _coconut_match_set_name_x  #97 (line in Coconut source)
                    if (defines)(x, fmt.put_method):  #97 (line in Coconut source)

                        return _coconut_tail_call_of(asPutM)(method(x, fmt.put_method)())  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_check_0 = False  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                    fmt = _coconut_sentinel  #98 (line in Coconut source)
                    origin = _coconut_sentinel  #98 (line in Coconut source)
                    x = _coconut_sentinel  #98 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #98 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #98 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                    if origin is not type(x) and (not _is_class(origin, object) or origin in (T.Any, object)):  #99 (line in Coconut source)

                        try:  #100 (line in Coconut source)
                            _coconut_tre_check_0 = _put_as is _coconut_recursive_func_0  #100 (line in Coconut source)
                        except _coconut.NameError:  #100 (line in Coconut source)
                            _coconut_tre_check_0 = False  #100 (line in Coconut source)
                        if _coconut_tre_check_0:  #100 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fmt, type(x), (), x)  #98 (line in Coconut source)
                            continue  #98 (line in Coconut source)
                        else:  #100 (line in Coconut source)
                            return _coconut_tail_call_of(_put_as)(fmt, type(x), (), x)  #100 (line in Coconut source)

                    else:  #99 (line in Coconut source)
                        _coconut_match_check_0 = False  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                    origin = _coconut_sentinel  #101 (line in Coconut source)
                    x = _coconut_sentinel  #101 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #101 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #101 (line in Coconut source)
                    x = _coconut_match_set_name_x  #101 (line in Coconut source)
                    if (_is_class)(origin, FixedInt):  #101 (line in Coconut source)

                        return _coconut_tail_call_of(putBuilder)(_fixed(origin._bits // 8, "big", origin._signed, x))  #102 (line in Coconut source)
                    else:  #101 (line in Coconut source)
                        _coconut_match_check_0 = False  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
                    x = _coconut_sentinel  #103 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    if _coconut_match_args[1] == bool:  #103 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
                if _coconut_match_check_0:  #103 (line in Coconut source)
                    x = _coconut_match_set_name_x  #103 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(1 if x else 0)  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
                if TYPE_CHECKING:  #104 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #104 (line in Coconut source)
                    x = _coconut_sentinel  #104 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #104 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
                if _coconut_match_check_0:  #104 (line in Coconut source)
                    x = _coconut_match_set_name_x  #104 (line in Coconut source)
                    if -(2**31) <= x < 2**31:  #104 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), putInt32be(x))  #104 (line in Coconut source)
                    else:  #104 (line in Coconut source)
                        _coconut_match_check_0 = False  #104 (line in Coconut source)

            if not _coconut_match_check_0:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
                if TYPE_CHECKING:  #105 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
                    x = _coconut_sentinel  #105 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #105 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    x = _coconut_match_set_name_x  #105 (line in Coconut source)

                    return _coconut_tail_call_of((_then))((_then)(putWord8(1), putWord8(1 if x > 0 else 0xff)), _put_bytes(  #106 (line in Coconut source)
                        abs(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                    fmt = _coconut_sentinel  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    if _coconut_match_args[1] == float:  #109 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #109 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #109 (line in Coconut source)
                    x = _coconut_match_set_name_x  #109 (line in Coconut source)

                    return _coconut_tail_call_of(fmt.put_float)(x)  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                    x = _coconut_sentinel  #110 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    if _coconut_match_args[1] == str:  #110 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)

                    return _coconut_tail_call_of(_put_bytes)(x.encode("utf-8"))  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                    origin = _coconut_sentinel  #111 (line in Coconut source)
                    x = _coconut_sentinel  #111 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #111 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)
                    if (_is_class)(origin, (bytes, bytearray)):  #111 (line in Coconut source)

                        return _coconut_tail_call_of(_put_bytes)(bytes(x))  #111 (line in Coconut source)
                    else:  #111 (line in Coconut source)
                        _coconut_match_check_0 = False  #111 (line in Coconut source)

            if not _coconut_match_check_0:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
                if TYPE_CHECKING:  #112 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                if _coconut_match_args_len == 4:  #112 (line in Coconut source)
                    if _coconut_match_args[3] is None:  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)

                    return _putNothing  #112 (line in Coconut source)

            if not _coconut_match_check_0:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #113 (line in Coconut source)
                if _coconut_match_args_len == 4:  #113 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[3]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Nothing):  #113 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  #113 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(0)  #113 (line in Coconut source)

            if not _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #114 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #114 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #114 (line in Coconut source)
                    fmt = _coconut_sentinel  #114 (line in Coconut source)
                    args = _coconut_sentinel  #114 (line in Coconut source)
                    y = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #114 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3]  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Just):  #114 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  #114 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_12[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #114 (line in Coconut source)
                    args = _coconut_match_set_name_args  #114 (line in Coconut source)
                    y = _coconut_match_set_name_y  #114 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, y, _arg(args, 0)))  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #115 (line in Coconut source)
                    fmt = _coconut_sentinel  #115 (line in Coconut source)
                    args = _coconut_sentinel  #115 (line in Coconut source)
                    l = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #115 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3]  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Left):  #115 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  #115 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_14[0]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #115 (line in Coconut source)
                    args = _coconut_match_set_name_args  #115 (line in Coconut source)
                    l = _coconut_match_set_name_l  #115 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(0), _put(fmt, l, _arg(args, 0)))  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #116 (line in Coconut source)
                    fmt = _coconut_sentinel  #116 (line in Coconut source)
                    args = _coconut_sentinel  #116 (line in Coconut source)
                    r = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #116 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[3]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Right):  #116 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1)  #116 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_16[0]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #116 (line in Coconut source)
                    args = _coconut_match_set_name_args  #116 (line in Coconut source)
                    r = _coconut_match_set_name_r  #116 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, r, _arg(args, 1)))  #116 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #117 (line in Coconut source)
                    fmt = _coconut_sentinel  #117 (line in Coconut source)
                    x = _coconut_sentinel  #117 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    if _coconut_match_args[1] == _Fraction:  #117 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #117 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(_put(fmt, x.numerator), _put(fmt, x.denominator))  #117 (line in Coconut source)

            if not _coconut_match_check_0:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #118 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
                    fmt = _coconut_sentinel  #118 (line in Coconut source)
                    tp = _coconut_sentinel  #118 (line in Coconut source)
                    x = _coconut_sentinel  #118 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #118 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #118 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[2]  #118 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2) and (_coconut_match_temp_18[1] == Ellipsis):  #118 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_18[0]  #118 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_0 = True  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #118 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #118 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _put_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, tp, x)  #118 (line in Coconut source)

            if not _coconut_match_check_0:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if TYPE_CHECKING:  #119 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #119 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #119 (line in Coconut source)
                    fmt = _coconut_sentinel  #119 (line in Coconut source)
                    args = _coconut_sentinel  #119 (line in Coconut source)
                    x = _coconut_sentinel  #119 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #119 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #119 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #119 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_20  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #119 (line in Coconut source)
                    args = _coconut_match_set_name_args  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)

                    return _coconut_tail_call_of(_put_all)((_put(fmt, y, _arg(args, i)) for i, y in enumerate(x)))  #119 (line in Coconut source)

            if not _coconut_match_check_0:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #120 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                    fmt = _coconut_sentinel  #120 (line in Coconut source)
                    args = _coconut_sentinel  #120 (line in Coconut source)
                    x = _coconut_sentinel  #120 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    if _coconut_match_args[1] == NonEmpty:  #120 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #120 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #120 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_22  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_match_check_0:  #120 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #120 (line in Coconut source)
                    args = _coconut_match_set_name_args  #120 (line in Coconut source)
                    x = _coconut_match_set_name_x  #120 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), [x.head, *x.tail])  #120 (line in Coconut source)

            if not _coconut_match_check_0:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #121 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #121 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #121 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #121 (line in Coconut source)
                    fmt = _coconut_sentinel  #121 (line in Coconut source)
                    origin = _coconut_sentinel  #121 (line in Coconut source)
                    args = _coconut_sentinel  #121 (line in Coconut source)
                    x = _coconut_sentinel  #121 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #121 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #121 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #121 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_24  #121 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_25  #121 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_26  #121 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_0 = True  #121 (line in Coconut source)
                if _coconut_match_check_0:  #121 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #121 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #121 (line in Coconut source)
                    args = _coconut_match_set_name_args  #121 (line in Coconut source)
                    x = _coconut_match_set_name_x  #121 (line in Coconut source)
                    if (hasattr)(origin, "_fields") and origin is not Seq or _union_variants(origin):  #122 (line in Coconut source)

                        return _coconut_tail_call_of(_put_data)(fmt, origin, args, x)  #123 (line in Coconut source)
                    else:  #122 (line in Coconut source)
                        _coconut_match_check_0 = False  #121 (line in Coconut source)

            if not _coconut_match_check_0:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
                if TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #124 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                    fmt = _coconut_sentinel  #124 (line in Coconut source)
                    args = _coconut_sentinel  #124 (line in Coconut source)
                    x = _coconut_sentinel  #124 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #124 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #124 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_29, _abc.Mapping):  #124 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_28  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_match_check_0:  #124 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #124 (line in Coconut source)
                    args = _coconut_match_set_name_args  #124 (line in Coconut source)
                    x = _coconut_match_set_name_x  #124 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putInt64be(len(x)), _put_all(  #125 (line in Coconut source)
                        ((_then)(_put(fmt, k, _arg(args, 0)), _put(fmt, v, _arg(args, 1))) for k, v in sorted(x.items(), key=_coconut.operator.itemgetter((0))))))  #126 (line in Coconut source)

            if not _coconut_match_check_0:  #128 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
                if TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #128 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #128 (line in Coconut source)
                    fmt = _coconut_sentinel  #128 (line in Coconut source)
                    args = _coconut_sentinel  #128 (line in Coconut source)
                    x = _coconut_sentinel  #128 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #128 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #128 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_31, _abc.Set):  #128 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_30  #128 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #128 (line in Coconut source)
                    args = _coconut_match_set_name_args  #128 (line in Coconut source)
                    x = _coconut_match_set_name_x  #128 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), sorted(x))  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                if TYPE_CHECKING:  #129 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #129 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
                    fmt = _coconut_sentinel  #129 (line in Coconut source)
                    args = _coconut_sentinel  #129 (line in Coconut source)
                    x = _coconut_sentinel  #129 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #129 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #129 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, _abc.Iterable):  #129 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_32  #129 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #129 (line in Coconut source)
                    args = _coconut_match_set_name_args  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), x)  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
                if TYPE_CHECKING:  #130 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                    fmt = _coconut_sentinel  #130 (line in Coconut source)
                    x = _coconut_sentinel  #130 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #130 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)(fmt.name, x)  #130 (line in Coconut source)



            if _coconut_match_check_0 is False:  #94 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _put_as:', _coconut_match_args)  #94 (line in Coconut source)
            return None  #94 (line in Coconut source)

    _coconut_recursive_func_0 = _put_as  #94 (line in Coconut source)



_putNothing: Put = PutM.__mempty__()  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _then(a: Put, b: Put) -> Put:  #136 (line in Coconut source)
    return _coconut_tail_call_of(a.__mappend__)(b)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _put_all(puts: _coconut.typing.Iterable[Put]) -> Put:  #139 (line in Coconut source)
    return _coconut_tail_call_of(asPutM)(mconcat(puts))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #139 (line in Coconut source)


def _arg(args: T.Tuple[T.Any, ...], i: int) -> T.Any:  #142 (line in Coconut source)
    """The type of a container's elements, if it's known."""  #143 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #142 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _put_bytes(bs: bytes) -> Put:  #147 (line in Coconut source)
    return _coconut_tail_call_of((_then))(putInt64be(len(bs)), putByteString(bs))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_bytes)  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _put_elems(fmt: _Format, tp: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> Put:  #150 (line in Coconut source)
    _coconut_where_elems_0 = list(xs)  #152 (line in Coconut source)


    return _coconut_tail_call_of((_then))(putInt64be(len(_coconut_where_elems_0)), _put_all((_put(fmt, x, tp) for x in _coconut_where_elems_0)))  #151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_elems)  #150 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def putList(xs: _coconut.typing.Iterable[T.Any]) -> Put:  #155 (line in Coconut source)
    """
    putList :: Binary t => [t] -> Put
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_put_elems)(_binary, T.Any, xs)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putList)  #155 (line in Coconut source)


def _variants(cls: T.Any) -> T.Tuple[T.Any, ...]:  #162 (line in Coconut source)
    """The variants of a union, or of the one that cls is a variant of (just cls, if there isn't one)."""  #163 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_0__ := _union_of(cls)) is None else __coconut_none_coalesce_0__)) or (cls,)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #162 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _tag_size(variants: T.Tuple[T.Any, ...]) -> int:  #167 (line in Coconut source)
    """How many bytes the number of a variant takes."""  #168 (line in Coconut source)
    if len(variants) == 1:  #169 (line in Coconut source)
        return 0  #169 (line in Coconut source)
    return _coconut_tail_call_of(((lambda bits: (bits + 7) // 8)))((len(variants) - 1).bit_length())  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_size)  #167 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _put_data(fmt: _Format, owner: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #172 (line in Coconut source)
    _coconut_where_cls_0: T.Any = type(x)  #176 (line in Coconut source)
    _coconut_where_variants_0 = _variants(_coconut_where_cls_0)  #177 (line in Coconut source)
    _coconut_where_size_0 = _tag_size(_coconut_where_variants_0)  #178 (line in Coconut source)


# Decoding:


    return _coconut_tail_call_of((_then))(putBuilder(_fixed(_coconut_where_size_0, "big", False, _coconut_where_variants_0.index(_coconut_where_cls_0))), _put_all(  #173 (line in Coconut source)
        (_put(fmt, getattr(x, name), tp) for name, tp in field_types(_coconut_where_cls_0, args, owner).items())))  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_data)  #172 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def get(tp: T.Any) -> Get[T.Any]:  #184 (line in Coconut source)
    """
    get :: Binary t => Get t
    -- decodes a tp
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(_get)(_binary, tp)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _get(fmt: _Format, tp: T.Any) -> Get[T.Any]:  #192 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #194 (line in Coconut source)


    return _coconut_tail_call_of(_get_as)(fmt, _coconut_where_origin_1, _coconut_where_args_1)  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #192 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _get_integer(tag: int) -> Get[int]:  #197 (line in Coconut source)
    if tag == 0:  #198 (line in Coconut source)
        return getInt32be  #198 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(lambda sign:  #198 (line in Coconut source)
        _get_bytes.__fmap__(lambda bs: (1 if sign == 1 else -1) * int.from_bytes(bs, "little")))  #199 (line in Coconut source)


#: a size and then that many bytes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_integer)  #197 (line in Coconut source)


_get_bytes: Get[bytes] = getInt64be.__bind__(getByteString)  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def _get_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...]) -> Get[T.Any]:  #207 (line in Coconut source)
        """get, given the type's origin and arguments."""  #207 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Get[T.Any]'})  #208 (line in Coconut source)
    def _get_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)
        """get, given the type's origin and arguments."""  #207 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #207 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #207 (line in Coconut source)
        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #210 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #210 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #210 (line in Coconut source)
                fmt = _coconut_sentinel  #210 (line in Coconut source)
                origin = _coconut_sentinel  #210 (line in Coconut source)
                args = _coconut_sentinel  #210 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #210 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #210 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #210 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_35  #210 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_36  #210 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_37  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #210 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #210 (line in Coconut source)
                args = _coconut_match_set_name_args  #210 (line in Coconut source)
                if (defines)(origin, fmt.get_method):  #210 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, fmt.get_method))(*args)  #210 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    _coconut_match_check_1 = False  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #211 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #211 (line in Coconut source)
                origin = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #211 (line in Coconut source)
                if origin is None or origin is type(None):  #211 (line in Coconut source)

                    return _coconut_tail_call_of(Get.__pure__)(None)  #211 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    _coconut_match_check_1 = False  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #212 (line in Coconut source)
                fmt = _coconut_sentinel  #212 (line in Coconut source)
                origin = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #212 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #212 (line in Coconut source)
                if not _is_class(origin, object) or origin in (T.Any, object):  #212 (line in Coconut source)

                    raise TypeError("no {_coconut_format_0} instance for {_coconut_format_1!r} (decoding needs a specific type)".format(_coconut_format_0=(fmt.name), _coconut_format_1=(origin)))  #213 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_1 = False  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #214 (line in Coconut source)
                origin = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #214 (line in Coconut source)
                if (_is_class)(origin, FixedInt):  #214 (line in Coconut source)

                    return _coconut_tail_call_of(_get_int(origin._bits // 8, "big", origin._signed).__fmap__)(origin)  #215 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_1 = False  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #216 (line in Coconut source)
            if _coconut_match_args_len == 3:  #216 (line in Coconut source)
                if _coconut_match_args[1] == bool:  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_bool)  #216 (line in Coconut source)

        if not _coconut_match_check_1:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #217 (line in Coconut source)
            if _coconut_match_args_len == 3:  #217 (line in Coconut source)
                if _coconut_match_args[1] == int:  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_1 = True  #217 (line in Coconut source)
            if _coconut_match_check_1:  #217 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_integer)  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #218 (line in Coconut source)
                fmt = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #218 (line in Coconut source)
                if _coconut_match_args[1] == float:  #218 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #218 (line in Coconut source)

                return fmt.get_float  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
            if _coconut_match_args_len == 3:  #219 (line in Coconut source)
                if _coconut_match_args[1] == str:  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)

                return _coconut_tail_call_of(_get_bytes.__fmap__)(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #220 (line in Coconut source)
                origin = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #220 (line in Coconut source)
                if (_is_class)(origin, (bytes, bytearray)):  #220 (line in Coconut source)

                    return _coconut_tail_call_of(_get_bytes.__fmap__)(origin)  #220 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut_match_check_1 = False  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #221 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #221 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #221 (line in Coconut source)
                fmt = _coconut_sentinel  #221 (line in Coconut source)
                origin = _coconut_sentinel  #221 (line in Coconut source)
                args = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #221 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #221 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #221 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_38  #221 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_39  #221 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_40  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #221 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #221 (line in Coconut source)
                args = _coconut_match_set_name_args  #221 (line in Coconut source)
                if (_is_class)(origin, Maybe):  #221 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #221 (line in Coconut source)
                        Get.__pure__(nothing) if tag == 0 else _get(fmt, _arg(args, 0)).__fmap__(Just))  #222 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    _coconut_match_check_1 = False  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #224 (line in Coconut source)
                fmt = _coconut_sentinel  #224 (line in Coconut source)
                origin = _coconut_sentinel  #224 (line in Coconut source)
                args = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #224 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #224 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #224 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_41  #224 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_42  #224 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_43  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #224 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #224 (line in Coconut source)
                args = _coconut_match_set_name_args  #224 (line in Coconut source)
                if (_is_class)(origin, Either):  #224 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #224 (line in Coconut source)
                        _get(fmt, _arg(args, 0)).__fmap__(Left) if tag == 0 else _get(fmt, _arg(args, 1)).__fmap__(Right))  #225 (line in Coconut source)
                else:  #224 (line in Coconut source)
                    _coconut_match_check_1 = False  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #227 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #227 (line in Coconut source)
                fmt = _coconut_sentinel  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                if _coconut_match_args[1] == _Fraction:  #227 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #227 (line in Coconut source)

                if TYPE_CHECKING:  #228 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #228 (line in Coconut source)
                else:  #228 (line in Coconut source)
                    @_coconut_tco  #228 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #228 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
                        _coconut_match_check_2 = False  #228 (line in Coconut source)
                        if TYPE_CHECKING:  #228 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #228 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_sentinel  #228 (line in Coconut source)
                            n = _coconut_sentinel  #228 (line in Coconut source)
                            d = _coconut_sentinel  #228 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_args[0]  #228 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 2):  #228 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_44[0]  #228 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_44[1]  #228 (line in Coconut source)
                                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                    _coconut_match_check_2 = True  #228 (line in Coconut source)
                        if _coconut_match_check_2:  #228 (line in Coconut source)
                            n = _coconut_match_set_name_n  #228 (line in Coconut source)
                            d = _coconut_match_set_name_d  #228 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #228 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
                        if _coconut_match_check_2 is False:  #228 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))', _coconut_match_args)  #228 (line in Coconut source)
                        return _coconut_tail_call_of(_Fraction)(n, d)  #228 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, [int, int]).__fmap__)(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #228 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #228 (line in Coconut source)
                fmt = _coconut_sentinel  #228 (line in Coconut source)
                tp = _coconut_sentinel  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #228 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #228 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2]  #228 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_45) == 2) and (_coconut_match_temp_45[1] == Ellipsis):  #228 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_45[0]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #228 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #228 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #228 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, tp).__fmap__)(tuple)  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #229 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #229 (line in Coconut source)
                fmt = _coconut_sentinel  #229 (line in Coconut source)
                args = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #229 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #229 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #229 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_46  #229 (line in Coconut source)
                    if not _coconut_match_kwargs:  #229 (line in Coconut source)
                        _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #229 (line in Coconut source)
                args = _coconut_match_set_name_args  #229 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, args).__fmap__)(tuple)  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #230 (line in Coconut source)
                fmt = _coconut_sentinel  #230 (line in Coconut source)
                args = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                if _coconut_match_args[1] == NonEmpty:  #230 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #230 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #230 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_47  #230 (line in Coconut source)
                    if not _coconut_match_kwargs:  #230 (line in Coconut source)
                        _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #230 (line in Coconut source)
                args = _coconut_match_set_name_args  #230 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__bind__)(_get_nonempty)  #230 (line in Coconut source)

        if not _coconut_match_check_1:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #231 (line in Coconut source)
                fmt = _coconut_sentinel  #231 (line in Coconut source)
                args = _coconut_sentinel  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                if _coconut_match_args[1] == Seq:  #231 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #231 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #231 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_48  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #231 (line in Coconut source)
                args = _coconut_match_set_name_args  #231 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__fmap__)(lambda xs: Seq(*xs))  #231 (line in Coconut source)

        if not _coconut_match_check_1:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #232 (line in Coconut source)
                fmt = _coconut_sentinel  #232 (line in Coconut source)
                origin = _coconut_sentinel  #232 (line in Coconut source)
                args = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #232 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #232 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #232 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_49  #232 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_50  #232 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_51  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_1 = True  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #232 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #232 (line in Coconut source)
                args = _coconut_match_set_name_args  #232 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #232 (line in Coconut source)

                    return _coconut_tail_call_of(_get_data)(fmt, origin, args, origin)  #232 (line in Coconut source)
                else:  #232 (line in Coconut source)
                    _coconut_match_check_1 = False  #232 (line in Coconut source)

        if not _coconut_match_check_1:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #233 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #233 (line in Coconut source)
                fmt = _coconut_sentinel  #233 (line in Coconut source)
                origin = _coconut_sentinel  #233 (line in Coconut source)
                args = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #233 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #233 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #233 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_52  #233 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_53  #233 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_54  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_1 = True  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #233 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #233 (line in Coconut source)
                args = _coconut_match_set_name_args  #233 (line in Coconut source)
                if _union_variants(origin):  #233 (line in Coconut source)

                    return _coconut_tail_call_of(_get_variant)(fmt, _variants(origin), args, origin)  #233 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut_match_check_1 = False  #233 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #234 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #234 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #234 (line in Coconut source)
                fmt = _coconut_sentinel  #234 (line in Coconut source)
                origin = _coconut_sentinel  #234 (line in Coconut source)
                args = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #234 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #234 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #234 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_55  #234 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_56  #234 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_57  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #234 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #234 (line in Coconut source)
                args = _coconut_match_set_name_args  #234 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #234 (line in Coconut source)

                    return _coconut_tail_call_of(getInt64be.__bind__(lambda n: _get_many(n, _get_all(fmt, [_arg(args, 0), _arg(args, 1)]), None)).__fmap__)(lambda pairs:  #235 (line in Coconut source)
                        _coconut_frozendict({k: v for k, v in pairs}))  #236 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_1 = False  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #238 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #238 (line in Coconut source)
                fmt = _coconut_sentinel  #238 (line in Coconut source)
                origin = _coconut_sentinel  #238 (line in Coconut source)
                args = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #238 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #238 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #238 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_58  #238 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_59  #238 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_60  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #238 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #238 (line in Coconut source)
                args = _coconut_match_set_name_args  #238 (line in Coconut source)
                if (_is_class)(origin, _abc.Set):  #238 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__fmap__)(frozenset)  #238 (line in Coconut source)
                else:  #238 (line in Coconut source)
                    _coconut_match_check_1 = False  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #239 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #239 (line in Coconut source)
                fmt = _coconut_sentinel  #239 (line in Coconut source)
                origin = _coconut_sentinel  #239 (line in Coconut source)
                args = _coconut_sentinel  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #239 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #239 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #239 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_61  #239 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_62  #239 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_63  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_1 = True  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #239 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #239 (line in Coconut source)
                args = _coconut_match_set_name_args  #239 (line in Coconut source)
                if (_is_class)(origin, _abc.Iterable):  #239 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems)(fmt, _arg(args, 0))  #239 (line in Coconut source)
                else:  #239 (line in Coconut source)
                    _coconut_match_check_1 = False  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #240 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #240 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #240 (line in Coconut source)
                fmt = _coconut_sentinel  #240 (line in Coconut source)
                origin = _coconut_sentinel  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #240 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_1 = True  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #240 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #240 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(fmt.name, origin)  #240 (line in Coconut source)



        if _coconut_match_check_1 is False:  #207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_as:', _coconut_match_args)  #207 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def _get_bool(n: int) -> Get[bool]:  #243 (line in Coconut source)
    if n in (0, 1):  #244 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(n == 1)  #244 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)("Could not map value {_coconut_format_0} to Bool".format(_coconut_format_0=(n)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_bool)  #243 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    def _get_nonempty(xs: T.List[T.Any]) -> Get[NonEmpty[T.Any]]:  #247 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Get[NonEmpty[T.Any]]'})  #248 (line in Coconut source)
    def _get_nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #247 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        if not _coconut_match_check_3:  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #249 (line in Coconut source)
                x = _coconut_sentinel  #249 (line in Coconut source)
                xs = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #249 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) >= 1):  #249 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_64[0]  #249 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut.list(_coconut_match_temp_64[1:])  #249 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_65  #249 (line in Coconut source)
                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                        _coconut_match_check_3 = True  #249 (line in Coconut source)
            if _coconut_match_check_3:  #249 (line in Coconut source)
                x = _coconut_match_set_name_x  #249 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #249 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #249 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(NonEmpty(x, xs))  #249 (line in Coconut source)

        if not _coconut_match_check_3:  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #250 (line in Coconut source)
            if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_3 = True  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)

                return _coconut_tail_call_of(Get.__fail__)("NonEmpty.fromList: empty list")  #250 (line in Coconut source)



        if _coconut_match_check_3 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_nonempty:', _coconut_match_args)  #247 (line in Coconut source)




@_coconut_tco  #253 (line in Coconut source)
def _get_many(n: int, m: Get[T.Any], got: T.Any) -> Get[T.List[T.Any]]:  #253 (line in Coconut source)
    """Runs m n times; got is the results so far, last to first, as a linked list."""  #254 (line in Coconut source)
    if n > 0:  #255 (line in Coconut source)
        return _coconut_tail_call_of(m.__bind__)(lambda x: _get_many(n - 1, m, (x, got)))  #255 (line in Coconut source)
    return _coconut_tail_call_of(Get.__pure__)(list(unfold(ident, got))[::-1])  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_many)  #253 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _get_elems(fmt: _Format, tp: T.Any) -> Get[T.List[T.Any]]:  #258 (line in Coconut source)
    return _coconut_tail_call_of(getInt64be.__bind__)(lambda n: _get_many(n, _get(fmt, tp), None))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_elems)  #258 (line in Coconut source)


def _get_all(fmt: _Format, tps: _coconut.typing.Sequence[T.Any]) -> Get[T.List[T.Any]]:  #262 (line in Coconut source)
    """One of each type."""  #263 (line in Coconut source)
    return reduce(  #264 (line in Coconut source)
        lambda m, tp: m.__bind__(lambda xs: _get(fmt, tp).__fmap__(lambda x: xs + [x,])),  #265 (line in Coconut source)
        tps,  #266 (line in Coconut source)
        T.cast(Get[T.List[T.Any]], Get.__pure__([])))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_all)  #262 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _get_data(fmt: _Format, cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Get[T.Any]:  #271 (line in Coconut source)
    """A cls, which is owner or a variant of it."""  #272 (line in Coconut source)
    return _coconut_tail_call_of(_get_all(fmt, (tuple)(field_types(cls, args, owner).values())).__fmap__)(lambda xs: cls(*xs))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_data)  #271 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _get_variant(fmt: _Format, variants: T.Tuple[T.Any, ...], args: T.Tuple[T.Any, ...], owner: T.Any) -> Get[T.Any]:  #276 (line in Coconut source)
    return _coconut_tail_call_of(_get_int(_tag_size(variants), "big", False).__bind__)(lambda tag:  #277 (line in Coconut source)
        _get_data(fmt, variants[tag], args, owner) if tag < len(variants)  #278 (line in Coconut source)
        else Get.__fail__("Unknown encoding for constructor"))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_variant)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _put_scaled(x: float) -> Put:  #283 (line in Coconut source)
    _coconut_where_m_0, _coconut_where_e_0 = decodeFloat(x)  #285 (line in Coconut source)


    return _coconut_tail_call_of((_then))(_put(_binary, _coconut_where_m_0), putInt64be(_coconut_where_e_0))  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_scaled)  #283 (line in Coconut source)


_binary = _Format(  #288 (line in Coconut source)
    put_method="__putBinary__",  #289 (line in Coconut source)
    get_method="__getBinary__",  #290 (line in Coconut source)
    name="Binary",  #291 (line in Coconut source)
    put_float=_put_scaled,  #292 (line in Coconut source)
    get_float=getWord8.__bind__(_get_integer).__bind__(lambda m: getInt64be.__fmap__(lambda e: encodeFloat(m, e))))  #293 (line in Coconut source)


# Whole values:


@_coconut_tco  #300 (line in Coconut source)
def encode(x: T.Any, tp: T.Any=T.Any) -> bytes:  #300 (line in Coconut source)
    """
    encode :: Binary a => a -> ByteString
    -- encodes x as a tp (by default, as whatever type it is)
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(runPut)(put(x, tp))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def decode(tp: T.Any, bs: bytes) -> T.Any:  #308 (line in Coconut source)
    """
    decode :: Binary a => ByteString -> a
    -- raises an ErrorCall if bs isn't a tp (see decodeOrFail)
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(runGet)(get(tp), bs)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #308 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def decodeOrFail(tp: T.Any, bs: bytes) -> Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]:  #316 (line in Coconut source)
    """
    decodeOrFail :: Binary a => ByteString -> Either (ByteString, ByteOffset, String) (ByteString, ByteOffset, a)
    -- the unused input, how much was used, and the error or the result
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(runGetOrFail)(get(tp), bs)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeOrFail)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def encodeFile(path: str, x: T.Any, tp: T.Any=T.Any) -> IO[Unit]:  #324 (line in Coconut source)
    """
    encodeFile :: Binary a => FilePath -> a -> IO ()
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, encode(x, tp))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def decodeFile(tp: T.Any, path: str) -> IO[T.Any]:  #331 (line in Coconut source)
    """
    decodeFile :: Binary a => FilePath -> IO a
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_partial(decode, tp))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def decodeFileOrFail(tp: T.Any, path: str) -> IO[Either[(_coconut.typing.Tuple[int, str]), T.Any]]:  #338 (line in Coconut source)
    """
    decodeFileOrFail :: Binary a => FilePath -> IO (Either (ByteOffset, String) a)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_base_compose(_coconut_partial(decodeOrFail, tp), (_file_result, 0, False)))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileOrFail)  #338 (line in Coconut source)


if TYPE_CHECKING:  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    def _file_result(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> Either[(_coconut.typing.Tuple[int, str]), T.Any]:  #345 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #345 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> None:  #345 (line in Coconut source)
        if _coconut.isinstance(result, Left) and _coconut.isinstance(result, Right):  #345 (line in Coconut source)
            pass  #345 (line in Coconut source)
        elif _coconut.isinstance(result, Left):  #345 (line in Coconut source)
            _coconut.match_unhandled(result)  #345 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(result)[0]  #345 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #345 (line in Coconut source)
                pass  #345 (line in Coconut source)
            else:  #345 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #345 (line in Coconut source)
        elif _coconut.isinstance(result, Right):  #345 (line in Coconut source)
            _coconut.match_unhandled(result)  #345 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(result)[0]  #345 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #345 (line in Coconut source)
                pass  #345 (line in Coconut source)
            else:  #345 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #345 (line in Coconut source)
        else:  #345 (line in Coconut source)
            _coconut.match_must_be_total(result)  #345 (line in Coconut source)

else:  #345 (line in Coconut source)
    @_coconut_tco  #345 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]', "return": 'Either[(_coconut.typing.Tuple[int, str]), T.Any]'})  #346 (line in Coconut source)
    def _file_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #345 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #345 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #345 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #345 (line in Coconut source)
        if not _coconut_match_check_4:  #347 (line in Coconut source)
            if TYPE_CHECKING:  #347 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #347 (line in Coconut source)
                offset = _coconut_sentinel  #347 (line in Coconut source)
                msg = _coconut_sentinel  #347 (line in Coconut source)
            if _coconut_match_args_len == 1:  #347 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #347 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Left):  #347 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Left, 'Left', 1)  #347 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #347 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67[0]  #347 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 3):  #347 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_68[1]  #347 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_68[2]  #347 (line in Coconut source)
                            if not _coconut_match_kwargs:  #347 (line in Coconut source)
                                _coconut_match_check_4 = True  #347 (line in Coconut source)
            if _coconut_match_check_4:  #347 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #347 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #347 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #347 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #347 (line in Coconut source)

                return _coconut_tail_call_of(Left)((offset, msg))  #347 (line in Coconut source)

        if not _coconut_match_check_4:  #348 (line in Coconut source)
            if TYPE_CHECKING:  #348 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #348 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #348 (line in Coconut source)
                x = _coconut_sentinel  #348 (line in Coconut source)
            if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Right):  #348 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Right, 'Right', 1)  #348 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #348 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70[0]  #348 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_71) == 3):  #348 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_71[2]  #348 (line in Coconut source)
                            if not _coconut_match_kwargs:  #348 (line in Coconut source)
                                _coconut_match_check_4 = True  #348 (line in Coconut source)
            if _coconut_match_check_4:  #348 (line in Coconut source)
                x = _coconut_match_set_name_x  #348 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)):  #348 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #348 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #348 (line in Coconut source)



        if _coconut_match_check_4 is False:  #345 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result:', _coconut_match_args)  #345 (line in Coconut source)




class Binary(T.Protocol):  #351 (line in Coconut source)
    """
    class Binary t where
        put :: t -> Put
        get :: Get t
    """  #356 (line in Coconut source)
    def __putBinary__(self) -> Put:  #357 (line in Coconut source)
        ...  #357 (line in Coconut source)


    @staticmethod  #359 (line in Coconut source)
    def __getBinary__(*args: T.Any) -> Get[T.Any]:  #360 (line in Coconut source)
        ...  #360 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #360 (line in Coconut source)

__all__ = [  #363 (line in Coconut source)
    "Binary",  #364 (line in Coconut source)
    "put",  #365 (line in Coconut source)
    "get",  #366 (line in Coconut source)
    "putList",  #367 (line in Coconut source)
    "Get",  #368 (line in Coconut source)
    "Put",  #369 (line in Coconut source)
    "putWord8",  #370 (line in Coconut source)
    "getWord8",  #371 (line in Coconut source)
    "encode",  #372 (line in Coconut source)
    "decode",  #373 (line in Coconut source)
    "decodeOrFail",  #374 (line in Coconut source)
    "encodeFile",  #375 (line in Coconut source)
    "decodeFile",  #376 (line in Coconut source)
    "decodeFileOrFail"]  #377 (line in Coconut source)
