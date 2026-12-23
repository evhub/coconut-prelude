#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7761bd73

# Compiled with Coconut version 3.4.0-post_dev35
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
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
    """  #79 (line in Coconut source)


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

@_coconut_tco  #82 (line in Coconut source)
def put(x: T.Any, tp: T.Any=T.Any) -> Put:  #82 (line in Coconut source)
    """
    put :: Binary t => t -> Put
    -- encodes x as a tp (by default, as whatever type it is)
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_put)(_binary, x, tp)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _put(fmt: _Format, x: T.Any, tp: T.Any=T.Any) -> Put:  #90 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #92 (line in Coconut source)


    return _coconut_tail_call_of(_put_as)(fmt, _coconut_where_origin_0, _coconut_where_args_0, x)  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #90 (line in Coconut source)


def _is_class(origin: T.Any, *classes: type) -> bool:  #95 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, classes)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #95 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def _put_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #99 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #99 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args, x', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": 'Put'})  #100 (line in Coconut source)
    def _put_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #99 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #99 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #99 (line in Coconut source)
        while True:  #99 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #99 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
            if not _coconut_match_check_0:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #102 (line in Coconut source)
                    fmt = _coconut_sentinel  #102 (line in Coconut source)
                    x = _coconut_sentinel  #102 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #102 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #102 (line in Coconut source)
                    x = _coconut_match_set_name_x  #102 (line in Coconut source)
                    if (defines)(x, fmt.put_method):  #102 (line in Coconut source)

                        return _coconut_tail_call_of(asPutM)(method(x, fmt.put_method)())  #102 (line in Coconut source)
                    else:  #102 (line in Coconut source)
                        _coconut_match_check_0 = False  #102 (line in Coconut source)

            if not _coconut_match_check_0:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #103 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #103 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #103 (line in Coconut source)
                    fmt = _coconut_sentinel  #103 (line in Coconut source)
                    origin = _coconut_sentinel  #103 (line in Coconut source)
                    x = _coconut_sentinel  #103 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #103 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #103 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_0 = True  #103 (line in Coconut source)
                if _coconut_match_check_0:  #103 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #103 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #103 (line in Coconut source)
                    x = _coconut_match_set_name_x  #103 (line in Coconut source)
                    if origin is not type(x) and (not _is_class(origin, object) or origin in (T.Any, object)):  #104 (line in Coconut source)

                        try:  #105 (line in Coconut source)
                            _coconut_tre_check_0 = _put_as is _coconut_recursive_func_0  #105 (line in Coconut source)
                        except _coconut.NameError:  #105 (line in Coconut source)
                            _coconut_tre_check_0 = False  #105 (line in Coconut source)
                        if _coconut_tre_check_0:  #105 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fmt, type(x), (), x)  #103 (line in Coconut source)
                            continue  #103 (line in Coconut source)
                        else:  #105 (line in Coconut source)
                            return _coconut_tail_call_of(_put_as)(fmt, type(x), (), x)  #105 (line in Coconut source)

                    else:  #104 (line in Coconut source)
                        _coconut_match_check_0 = False  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
                    origin = _coconut_sentinel  #106 (line in Coconut source)
                    x = _coconut_sentinel  #106 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #106 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)
                    if (_is_class)(origin, FixedInt):  #106 (line in Coconut source)

                        return _coconut_tail_call_of(putBuilder)(_fixed(origin._bits // 8, "big", origin._signed, x))  #107 (line in Coconut source)
                    else:  #106 (line in Coconut source)
                        _coconut_match_check_0 = False  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                    x = _coconut_sentinel  #108 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    if _coconut_match_args[1] == bool:  #108 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  #108 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(1 if x else 0)  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #109 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    x = _coconut_match_set_name_x  #109 (line in Coconut source)
                    if -(2**31) <= x < 2**31:  #109 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), putInt32be(x))  #109 (line in Coconut source)
                    else:  #109 (line in Coconut source)
                        _coconut_match_check_0 = False  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                    x = _coconut_sentinel  #110 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    if _coconut_match_args[1] == int:  #110 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)

                    return _coconut_tail_call_of((_then))((_then)(putWord8(1), putWord8(1 if x > 0 else 0xff)), _put_bytes(  #111 (line in Coconut source)
                        abs(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #112 (line in Coconut source)

            if not _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #114 (line in Coconut source)
                    origin = _coconut_sentinel  #114 (line in Coconut source)
                    x = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #114 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)
                    if (_is_class)(origin, Natural) and x < 2**64:  #114 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), putWord64be(int(x)))  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        _coconut_match_check_0 = False  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #115 (line in Coconut source)
                    origin = _coconut_sentinel  #115 (line in Coconut source)
                    x = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #115 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    if (_is_class)(origin, Natural):  #115 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(1), _put_bytes(int(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #116 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_check_0 = False  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #117 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #117 (line in Coconut source)
                    fmt = _coconut_sentinel  #117 (line in Coconut source)
                    origin = _coconut_sentinel  #117 (line in Coconut source)
                    x = _coconut_sentinel  #117 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #117 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #117 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #117 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)
                    if (_is_class)(origin, Fixed):  #117 (line in Coconut source)

                        return _coconut_tail_call_of(_put)(fmt, x.__fromEnum__())  #117 (line in Coconut source)
                    else:  #117 (line in Coconut source)
                        _coconut_match_check_0 = False  #117 (line in Coconut source)

            if not _coconut_match_check_0:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
                    fmt = _coconut_sentinel  #118 (line in Coconut source)
                    x = _coconut_sentinel  #118 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    if _coconut_match_args[1] == float:  #118 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #118 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)

                    return _coconut_tail_call_of(fmt.put_float)(x)  #118 (line in Coconut source)

            if not _coconut_match_check_0:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if TYPE_CHECKING:  #119 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #119 (line in Coconut source)
                    x = _coconut_sentinel  #119 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    if _coconut_match_args[1] == str:  #119 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)

                    return _coconut_tail_call_of(_put_bytes)(x.encode("utf-8"))  #119 (line in Coconut source)

            if not _coconut_match_check_0:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                    origin = _coconut_sentinel  #120 (line in Coconut source)
                    x = _coconut_sentinel  #120 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #120 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_match_check_0:  #120 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #120 (line in Coconut source)
                    x = _coconut_match_set_name_x  #120 (line in Coconut source)
                    if (_is_class)(origin, (bytes, bytearray)):  #120 (line in Coconut source)

                        return _coconut_tail_call_of(_put_bytes)(bytes(x))  #120 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        _coconut_match_check_0 = False  #120 (line in Coconut source)

            if not _coconut_match_check_0:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                if _coconut_match_args_len == 4:  #121 (line in Coconut source)
                    if _coconut_match_args[3] is None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
                if _coconut_match_check_0:  #121 (line in Coconut source)

                    return _putNothing  #121 (line in Coconut source)

            if not _coconut_match_check_0:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                if TYPE_CHECKING:  #122 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                if _coconut_match_args_len == 4:  #122 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[3]  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Nothing):  #122 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_0 = True  #122 (line in Coconut source)
                if _coconut_match_check_0:  #122 (line in Coconut source)

                    return _coconut_tail_call_of(putWord8)(0)  #122 (line in Coconut source)

            if not _coconut_match_check_0:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
                if TYPE_CHECKING:  #123 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #123 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #123 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #123 (line in Coconut source)
                    fmt = _coconut_sentinel  #123 (line in Coconut source)
                    args = _coconut_sentinel  #123 (line in Coconut source)
                    y = _coconut_sentinel  #123 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #123 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #123 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3]  #123 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Just):  #123 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #123 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_15[0]  #123 (line in Coconut source)
                            if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                _coconut_match_check_0 = True  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #123 (line in Coconut source)
                    args = _coconut_match_set_name_args  #123 (line in Coconut source)
                    y = _coconut_match_set_name_y  #123 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, y, _arg(args, 0)))  #123 (line in Coconut source)

            if not _coconut_match_check_0:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                if TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #124 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #124 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #124 (line in Coconut source)
                    fmt = _coconut_sentinel  #124 (line in Coconut source)
                    args = _coconut_sentinel  #124 (line in Coconut source)
                    l = _coconut_sentinel  #124 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #124 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3]  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Left):  #124 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #124 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_17[0]  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_match_check_0:  #124 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #124 (line in Coconut source)
                    args = _coconut_match_set_name_args  #124 (line in Coconut source)
                    l = _coconut_match_set_name_l  #124 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(0), _put(fmt, l, _arg(args, 0)))  #124 (line in Coconut source)

            if not _coconut_match_check_0:  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
                if TYPE_CHECKING:  #125 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #125 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #125 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #125 (line in Coconut source)
                    fmt = _coconut_sentinel  #125 (line in Coconut source)
                    args = _coconut_sentinel  #125 (line in Coconut source)
                    r = _coconut_sentinel  #125 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("fmt" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #125 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #125 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3]  #125 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Right):  #125 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Right, 'Right', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #125 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_19[0]  #125 (line in Coconut source)
                            if not _coconut_match_kwargs:  #125 (line in Coconut source)
                                _coconut_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #125 (line in Coconut source)
                    args = _coconut_match_set_name_args  #125 (line in Coconut source)
                    r = _coconut_match_set_name_r  #125 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putWord8(1), _put(fmt, r, _arg(args, 1)))  #125 (line in Coconut source)

            if not _coconut_match_check_0:  #126 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
                if TYPE_CHECKING:  #126 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #126 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #126 (line in Coconut source)
                    fmt = _coconut_sentinel  #126 (line in Coconut source)
                    x = _coconut_sentinel  #126 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                    if _coconut_match_args[1] == _Fraction:  #126 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #126 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #126 (line in Coconut source)
                    x = _coconut_match_set_name_x  #126 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(_put(fmt, x.numerator), _put(fmt, x.denominator))  #126 (line in Coconut source)

            if not _coconut_match_check_0:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
                if TYPE_CHECKING:  #127 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #127 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #127 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #127 (line in Coconut source)
                    fmt = _coconut_sentinel  #127 (line in Coconut source)
                    tp = _coconut_sentinel  #127 (line in Coconut source)
                    x = _coconut_sentinel  #127 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #127 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #127 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[2]  #127 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut_match_temp_21[1] == Ellipsis):  #127 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_21[0]  #127 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22  #127 (line in Coconut source)
                            if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                _coconut_match_check_0 = True  #127 (line in Coconut source)
                if _coconut_match_check_0:  #127 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #127 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #127 (line in Coconut source)
                    x = _coconut_match_set_name_x  #127 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #127 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _put_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #127 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, tp, x)  #127 (line in Coconut source)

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
                    if _coconut_match_args[1] == tuple:  #128 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #128 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #128 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_23  #128 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #128 (line in Coconut source)
                    args = _coconut_match_set_name_args  #128 (line in Coconut source)
                    x = _coconut_match_set_name_x  #128 (line in Coconut source)

                    return _coconut_tail_call_of(_put_all)((_put(fmt, y, _arg(args, i)) for i, y in enumerate(x)))  #128 (line in Coconut source)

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
                    if _coconut_match_args[1] == NonEmpty:  #129 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_args[0]  #129 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #129 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_25  #129 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #129 (line in Coconut source)
                    args = _coconut_match_set_name_args  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), [x.head, *x.tail])  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
                if TYPE_CHECKING:  #130 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #130 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #130 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                    fmt = _coconut_sentinel  #130 (line in Coconut source)
                    origin = _coconut_sentinel  #130 (line in Coconut source)
                    args = _coconut_sentinel  #130 (line in Coconut source)
                    x = _coconut_sentinel  #130 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #130 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #130 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #130 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_27  #130 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_28  #130 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_29  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #130 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #130 (line in Coconut source)
                    args = _coconut_match_set_name_args  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)
                    if (hasattr)(origin, "_fields") and origin is not Seq or _union_variants(origin):  #131 (line in Coconut source)

                        return _coconut_tail_call_of(_put_data)(fmt, origin, args, x)  #132 (line in Coconut source)
                    else:  #131 (line in Coconut source)
                        _coconut_match_check_0 = False  #130 (line in Coconut source)

            if not _coconut_match_check_0:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
                if TYPE_CHECKING:  #133 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #133 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #133 (line in Coconut source)
                    fmt = _coconut_sentinel  #133 (line in Coconut source)
                    args = _coconut_sentinel  #133 (line in Coconut source)
                    x = _coconut_sentinel  #133 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #133 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_31  #133 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, _abc.Mapping):  #133 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #133 (line in Coconut source)
                    args = _coconut_match_set_name_args  #133 (line in Coconut source)
                    x = _coconut_match_set_name_x  #133 (line in Coconut source)

                    return _coconut_tail_call_of((_then))(putInt64be(len(x)), _put_all(  #134 (line in Coconut source)
                        ((_then)(_put(fmt, k, _arg(args, 0)), _put(fmt, v, _arg(args, 1))) for k, v in sorted(x.items(), key=_coconut.operator.itemgetter((0))))))  #135 (line in Coconut source)

            if not _coconut_match_check_0:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #137 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #137 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
                    fmt = _coconut_sentinel  #137 (line in Coconut source)
                    args = _coconut_sentinel  #137 (line in Coconut source)
                    x = _coconut_sentinel  #137 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #137 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #137 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_33  #137 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, _abc.Set):  #137 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_0 = True  #137 (line in Coconut source)
                if _coconut_match_check_0:  #137 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #137 (line in Coconut source)
                    args = _coconut_match_set_name_args  #137 (line in Coconut source)
                    x = _coconut_match_set_name_x  #137 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), sorted(x))  #137 (line in Coconut source)

            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #138 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #138 (line in Coconut source)
                    fmt = _coconut_sentinel  #138 (line in Coconut source)
                    args = _coconut_sentinel  #138 (line in Coconut source)
                    x = _coconut_sentinel  #138 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #138 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #138 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_35  #138 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_36, _abc.Iterable):  #138 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #138 (line in Coconut source)
                    args = _coconut_match_set_name_args  #138 (line in Coconut source)
                    x = _coconut_match_set_name_x  #138 (line in Coconut source)

                    return _coconut_tail_call_of(_put_elems)(fmt, _arg(args, 0), x)  #138 (line in Coconut source)

            if not _coconut_match_check_0:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_sentinel  #139 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #139 (line in Coconut source)
                    fmt = _coconut_sentinel  #139 (line in Coconut source)
                    x = _coconut_sentinel  #139 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #139 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #139 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_match_check_0:  #139 (line in Coconut source)
                    fmt = _coconut_match_set_name_fmt  #139 (line in Coconut source)
                    x = _coconut_match_set_name_x  #139 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)(fmt.name, x)  #139 (line in Coconut source)



            if _coconut_match_check_0 is False:  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _put_as:', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)
            return None  #99 (line in Coconut source)

    _coconut_recursive_func_0 = _put_as  #99 (line in Coconut source)



_putNothing: Put = PutM.__mempty__()  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _then(a: Put, b: Put) -> Put:  #145 (line in Coconut source)
    return _coconut_tail_call_of(a.__mappend__)(b)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _put_all(puts: _coconut.typing.Iterable[Put]) -> Put:  #148 (line in Coconut source)
    return _coconut_tail_call_of(asPutM)(mconcat(puts))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #148 (line in Coconut source)


def _arg(args: T.Tuple[T.Any, ...], i: int) -> T.Any:  #151 (line in Coconut source)
    """The type of a container's elements, if it's known."""  #152 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #151 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _put_bytes(bs: bytes) -> Put:  #156 (line in Coconut source)
    return _coconut_tail_call_of((_then))(putInt64be(len(bs)), putByteString(bs))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_bytes)  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _put_elems(fmt: _Format, tp: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> Put:  #159 (line in Coconut source)
    _coconut_where_elems_0 = list(xs)  #161 (line in Coconut source)


    return _coconut_tail_call_of((_then))(putInt64be(len(_coconut_where_elems_0)), _put_all((_put(fmt, x, tp) for x in _coconut_where_elems_0)))  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_elems)  #159 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def putList(xs: _coconut.typing.Iterable[T.Any]) -> Put:  #164 (line in Coconut source)
    """
    putList :: Binary t => [t] -> Put
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_put_elems)(_binary, T.Any, xs)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putList)  #164 (line in Coconut source)


def _variants(cls: T.Any) -> T.Tuple[T.Any, ...]:  #171 (line in Coconut source)
    """The variants of a union, or of the one that cls is a variant of (just cls, if there isn't one)."""  #172 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_0__ := _union_of(cls)) is None else __coconut_none_coalesce_0__)) or (cls,)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #171 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _tag_size(variants: T.Tuple[T.Any, ...]) -> int:  #176 (line in Coconut source)
    """How many bytes the number of a variant takes."""  #177 (line in Coconut source)
    if len(variants) == 1:  #178 (line in Coconut source)
        return 0  #178 (line in Coconut source)
    return _coconut_tail_call_of(((lambda bits: (bits + 7) // 8)))((len(variants) - 1).bit_length())  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_size)  #176 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _put_data(fmt: _Format, owner: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #181 (line in Coconut source)
    _coconut_where_cls_0: T.Any = type(x)  #185 (line in Coconut source)
    _coconut_where_variants_0 = _variants(_coconut_where_cls_0)  #186 (line in Coconut source)
    _coconut_where_size_0 = _tag_size(_coconut_where_variants_0)  #187 (line in Coconut source)


# Decoding:


    return _coconut_tail_call_of((_then))(putBuilder(_fixed(_coconut_where_size_0, "big", False, _coconut_where_variants_0.index(_coconut_where_cls_0))), _put_all(  #182 (line in Coconut source)
        (_put(fmt, getattr(x, name), tp) for name, tp in field_types(_coconut_where_cls_0, args, owner).items())))  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_data)  #181 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def get(tp: TypeForm[_coconut_typevar_A_0]) -> Get[_coconut_typevar_A_0]:  #193 (line in Coconut source)
    """
    get :: Binary t => Get t
    -- decodes a tp
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_get)(_binary, tp)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _get(fmt: _Format, tp: T.Any) -> Get[T.Any]:  #201 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #203 (line in Coconut source)


    return _coconut_tail_call_of(_get_as)(fmt, _coconut_where_origin_1, _coconut_where_args_1)  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #201 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _get_integer(tag: int) -> Get[int]:  #206 (line in Coconut source)
    if tag == 0:  #207 (line in Coconut source)
        return getInt32be  #207 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(lambda sign:  #207 (line in Coconut source)
        _get_bytes.__fmap__(lambda bs: (1 if sign == 1 else -1) * int.from_bytes(bs, "little")))  #208 (line in Coconut source)


#: a size and then that many bytes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_integer)  #206 (line in Coconut source)


_get_bytes: Get[bytes] = getInt64be.__bind__(getByteString)  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _get_as(fmt: _Format, origin: T.Any, args: T.Tuple[T.Any, ...]) -> Get[T.Any]:  #216 (line in Coconut source)
        """get, given the type's origin and arguments."""  #216 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('0 fmt, origin, args', {"fmt": '_Format', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Get[T.Any]'})  #217 (line in Coconut source)
    def _get_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """get, given the type's origin and arguments."""  #216 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #216 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #219 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #219 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #219 (line in Coconut source)
                fmt = _coconut_sentinel  #219 (line in Coconut source)
                origin = _coconut_sentinel  #219 (line in Coconut source)
                args = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #219 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #219 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #219 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_38  #219 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_39  #219 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_40  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #219 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #219 (line in Coconut source)
                args = _coconut_match_set_name_args  #219 (line in Coconut source)
                if (defines)(origin, fmt.get_method):  #219 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, fmt.get_method))(*args)  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #219 (line in Coconut source)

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
                if origin is None or origin is type(None):  #220 (line in Coconut source)

                    return _coconut_tail_call_of(Get.__pure__)(None)  #220 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut_match_check_1 = False  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #221 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #221 (line in Coconut source)
                fmt = _coconut_sentinel  #221 (line in Coconut source)
                origin = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #221 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #221 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #221 (line in Coconut source)
                if not _is_class(origin, object) or origin in (T.Any, object):  #221 (line in Coconut source)

                    raise TypeError(f"no {fmt.name} instance for {origin!r} (decoding needs a specific type)")  #222 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    _coconut_match_check_1 = False  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #223 (line in Coconut source)
                origin = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #223 (line in Coconut source)
                if (_is_class)(origin, FixedInt):  #223 (line in Coconut source)

                    return _coconut_tail_call_of(_get_int(origin._bits // 8, "big", origin._signed).__fmap__)(origin)  #224 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut_match_check_1 = False  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
            if _coconut_match_args_len == 3:  #225 (line in Coconut source)
                if _coconut_match_args[1] == bool:  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                        _coconut_match_check_1 = True  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_bool)  #225 (line in Coconut source)

        if not _coconut_match_check_1:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #226 (line in Coconut source)
            if _coconut_match_args_len == 3:  #226 (line in Coconut source)
                if _coconut_match_args[1] == int:  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_1 = True  #226 (line in Coconut source)
            if _coconut_match_check_1:  #226 (line in Coconut source)

                return _coconut_tail_call_of(getWord8.__bind__)(_get_integer)  #226 (line in Coconut source)

        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #227 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #227 (line in Coconut source)
                origin = _coconut_sentinel  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #227 (line in Coconut source)
                if (_is_class)(origin, Natural):  #227 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__(lambda tag:  #227 (line in Coconut source)
                        getWord64be if tag == 0 else _get_bytes.__fmap__(_coconut_complex_partial(int.from_bytes, {1: "little"}, 2, ()))  #228 (line in Coconut source)
                        ).__fmap__)(origin)  #229 (line in Coconut source)
                else:  #227 (line in Coconut source)
                    _coconut_match_check_1 = False  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #230 (line in Coconut source)
                fmt = _coconut_sentinel  #230 (line in Coconut source)
                origin = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #230 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #230 (line in Coconut source)
                if (_is_class)(origin, Fixed):  #230 (line in Coconut source)

                    return _coconut_tail_call_of(_get(fmt, int).__fmap__)(origin.MkFixed)  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut_match_check_1 = False  #230 (line in Coconut source)

        if not _coconut_match_check_1:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #231 (line in Coconut source)
                fmt = _coconut_sentinel  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                if _coconut_match_args[1] == float:  #231 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #231 (line in Coconut source)

                return fmt.get_float  #231 (line in Coconut source)

        if not _coconut_match_check_1:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
            if _coconut_match_args_len == 3:  #232 (line in Coconut source)
                if _coconut_match_args[1] == str:  #232 (line in Coconut source)
                    if not _coconut_match_kwargs:  #232 (line in Coconut source)
                        _coconut_match_check_1 = True  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)

                return _coconut_tail_call_of(_get_bytes.__fmap__)(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #232 (line in Coconut source)

        if not _coconut_match_check_1:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #233 (line in Coconut source)
                origin = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_1 = True  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #233 (line in Coconut source)
                if (_is_class)(origin, (bytes, bytearray)):  #233 (line in Coconut source)

                    return _coconut_tail_call_of(_get_bytes.__fmap__)(origin)  #233 (line in Coconut source)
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
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #234 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #234 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #234 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_41  #234 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_42  #234 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_43  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #234 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #234 (line in Coconut source)
                args = _coconut_match_set_name_args  #234 (line in Coconut source)
                if (_is_class)(origin, Maybe):  #234 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #234 (line in Coconut source)
                        Get.__pure__(nothing) if tag == 0 else _get(fmt, _arg(args, 0)).__fmap__(Just))  #235 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_1 = False  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #237 (line in Coconut source)
                fmt = _coconut_sentinel  #237 (line in Coconut source)
                origin = _coconut_sentinel  #237 (line in Coconut source)
                args = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #237 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #237 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #237 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_44  #237 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_45  #237 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_46  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #237 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #237 (line in Coconut source)
                args = _coconut_match_set_name_args  #237 (line in Coconut source)
                if (_is_class)(origin, Either):  #237 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag:  #237 (line in Coconut source)
                        _get(fmt, _arg(args, 0)).__fmap__(Left) if tag == 0 else _get(fmt, _arg(args, 1)).__fmap__(Right))  #238 (line in Coconut source)
                else:  #237 (line in Coconut source)
                    _coconut_match_check_1 = False  #237 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #240 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #240 (line in Coconut source)
                fmt = _coconut_sentinel  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #240 (line in Coconut source)
                if _coconut_match_args[1] == _Fraction:  #240 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #240 (line in Coconut source)
                    if not _coconut_match_kwargs:  #240 (line in Coconut source)
                        _coconut_match_check_1 = True  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #240 (line in Coconut source)

                if TYPE_CHECKING:  #241 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    @_coconut_tco  #241 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #241 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
                        _coconut_match_check_2 = False  #241 (line in Coconut source)
                        if TYPE_CHECKING:  #241 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #241 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_sentinel  #241 (line in Coconut source)
                            n = _coconut_sentinel  #241 (line in Coconut source)
                            d = _coconut_sentinel  #241 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_args[0]  #241 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2):  #241 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_47[0]  #241 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_47[1]  #241 (line in Coconut source)
                                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                                    _coconut_match_check_2 = True  #241 (line in Coconut source)
                        if _coconut_match_check_2:  #241 (line in Coconut source)
                            n = _coconut_match_set_name_n  #241 (line in Coconut source)
                            d = _coconut_match_set_name_d  #241 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #241 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #241 (line in Coconut source)
                        if _coconut_match_check_2 is False:  #241 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(fmt, ==_Fraction, _) = _get_all(fmt, [int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)
                        return _coconut_tail_call_of(_Fraction)(n, d)  #241 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, [int, int]).__fmap__)(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #240 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if TYPE_CHECKING:  #241 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #241 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #241 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #241 (line in Coconut source)
                fmt = _coconut_sentinel  #241 (line in Coconut source)
                tp = _coconut_sentinel  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #241 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #241 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2]  #241 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2) and (_coconut_match_temp_48[1] == Ellipsis):  #241 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[0]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_1 = True  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #241 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #241 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #241 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #241 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, tp).__fmap__)(tuple)  #241 (line in Coconut source)

        if not _coconut_match_check_1:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #242 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #242 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #242 (line in Coconut source)
                fmt = _coconut_sentinel  #242 (line in Coconut source)
                args = _coconut_sentinel  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #242 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #242 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #242 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_49  #242 (line in Coconut source)
                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                        _coconut_match_check_1 = True  #242 (line in Coconut source)
            if _coconut_match_check_1:  #242 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #242 (line in Coconut source)
                args = _coconut_match_set_name_args  #242 (line in Coconut source)

                return _coconut_tail_call_of(_get_all(fmt, args).__fmap__)(tuple)  #242 (line in Coconut source)

        if not _coconut_match_check_1:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #243 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #243 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #243 (line in Coconut source)
                fmt = _coconut_sentinel  #243 (line in Coconut source)
                args = _coconut_sentinel  #243 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                if _coconut_match_args[1] == NonEmpty:  #243 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #243 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #243 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_50  #243 (line in Coconut source)
                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                        _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #243 (line in Coconut source)
                args = _coconut_match_set_name_args  #243 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__bind__)(_get_nonempty)  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #244 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #244 (line in Coconut source)
                fmt = _coconut_sentinel  #244 (line in Coconut source)
                args = _coconut_sentinel  #244 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("fmt" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                if _coconut_match_args[1] == Seq:  #244 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_args[0]  #244 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #244 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_51  #244 (line in Coconut source)
                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                        _coconut_match_check_1 = True  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #244 (line in Coconut source)
                args = _coconut_match_set_name_args  #244 (line in Coconut source)

                return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__fmap__)(lambda xs: Seq(*xs))  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #245 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #245 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #245 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #245 (line in Coconut source)
                fmt = _coconut_sentinel  #245 (line in Coconut source)
                origin = _coconut_sentinel  #245 (line in Coconut source)
                args = _coconut_sentinel  #245 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #245 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #245 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #245 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_52  #245 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_53  #245 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_54  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_1 = True  #245 (line in Coconut source)
            if _coconut_match_check_1:  #245 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #245 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #245 (line in Coconut source)
                args = _coconut_match_set_name_args  #245 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #245 (line in Coconut source)

                    return _coconut_tail_call_of(_get_data)(fmt, origin, args, origin)  #245 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut_match_check_1 = False  #245 (line in Coconut source)

        if not _coconut_match_check_1:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #246 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #246 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #246 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #246 (line in Coconut source)
                fmt = _coconut_sentinel  #246 (line in Coconut source)
                origin = _coconut_sentinel  #246 (line in Coconut source)
                args = _coconut_sentinel  #246 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #246 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #246 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #246 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_55  #246 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_56  #246 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_57  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_1 = True  #246 (line in Coconut source)
            if _coconut_match_check_1:  #246 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #246 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #246 (line in Coconut source)
                args = _coconut_match_set_name_args  #246 (line in Coconut source)
                if _union_variants(origin):  #246 (line in Coconut source)

                    return _coconut_tail_call_of(_get_variant)(fmt, _variants(origin), args, origin)  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut_match_check_1 = False  #246 (line in Coconut source)

        if not _coconut_match_check_1:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #247 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #247 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #247 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #247 (line in Coconut source)
                fmt = _coconut_sentinel  #247 (line in Coconut source)
                origin = _coconut_sentinel  #247 (line in Coconut source)
                args = _coconut_sentinel  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #247 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #247 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #247 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_58  #247 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_59  #247 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_60  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_1 = True  #247 (line in Coconut source)
            if _coconut_match_check_1:  #247 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #247 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #247 (line in Coconut source)
                args = _coconut_match_set_name_args  #247 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #247 (line in Coconut source)

                    return _coconut_tail_call_of(getInt64be.__bind__(lambda n: _get_many(n, _get_all(fmt, [_arg(args, 0), _arg(args, 1)]), None)).__fmap__)(lambda pairs:  #248 (line in Coconut source)
                        _coconut_frozendict({k: v for k, v in pairs}))  #249 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut_match_check_1 = False  #247 (line in Coconut source)

        if not _coconut_match_check_1:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #251 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #251 (line in Coconut source)
                fmt = _coconut_sentinel  #251 (line in Coconut source)
                origin = _coconut_sentinel  #251 (line in Coconut source)
                args = _coconut_sentinel  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #251 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #251 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #251 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_61  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_62  #251 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_63  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_1 = True  #251 (line in Coconut source)
            if _coconut_match_check_1:  #251 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #251 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #251 (line in Coconut source)
                args = _coconut_match_set_name_args  #251 (line in Coconut source)
                if (_is_class)(origin, _abc.Set):  #251 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems(fmt, _arg(args, 0)).__fmap__)(frozenset)  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_1 = False  #251 (line in Coconut source)

        if not _coconut_match_check_1:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #252 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #252 (line in Coconut source)
                fmt = _coconut_sentinel  #252 (line in Coconut source)
                origin = _coconut_sentinel  #252 (line in Coconut source)
                args = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("fmt" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("fmt")  #252 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #252 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #252 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_temp_64  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_65  #252 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_66  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_1 = True  #252 (line in Coconut source)
            if _coconut_match_check_1:  #252 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #252 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #252 (line in Coconut source)
                args = _coconut_match_set_name_args  #252 (line in Coconut source)
                if (_is_class)(origin, _abc.Iterable):  #252 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems)(fmt, _arg(args, 0))  #252 (line in Coconut source)
                else:  #252 (line in Coconut source)
                    _coconut_match_check_1 = False  #252 (line in Coconut source)

        if not _coconut_match_check_1:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #253 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #253 (line in Coconut source)
                fmt = _coconut_sentinel  #253 (line in Coconut source)
                origin = _coconut_sentinel  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("fmt" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #253 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_1 = True  #253 (line in Coconut source)
            if _coconut_match_check_1:  #253 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #253 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #253 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(fmt.name, origin)  #253 (line in Coconut source)



        if _coconut_match_check_1 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_as:', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




@_coconut_tco  #256 (line in Coconut source)
def _get_bool(n: int) -> Get[bool]:  #256 (line in Coconut source)
    if n in (0, 1):  #257 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(n == 1)  #257 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)(f"Could not map value {n} to Bool")  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_bool)  #256 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def _get_nonempty(xs: T.List[T.Any]) -> Get[NonEmpty[T.Any]]:  #260 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Get[NonEmpty[T.Any]]'})  #261 (line in Coconut source)
    def _get_nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #260 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        if not _coconut_match_check_3:  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #262 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #262 (line in Coconut source)
                x = _coconut_sentinel  #262 (line in Coconut source)
                xs = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #262 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) >= 1):  #262 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_67[0]  #262 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut.list(_coconut_match_temp_67)[1:]  #262 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_68  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_3 = True  #262 (line in Coconut source)
            if _coconut_match_check_3:  #262 (line in Coconut source)
                x = _coconut_match_set_name_x  #262 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #262 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #262 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #262 (line in Coconut source)

                return _coconut_tail_call_of(Get.__pure__)(NonEmpty(x, xs))  #262 (line in Coconut source)

        if not _coconut_match_check_3:  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
            if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_3 = True  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)

                return _coconut_tail_call_of(Get.__fail__)("NonEmpty.fromList: empty list")  #263 (line in Coconut source)



        if _coconut_match_check_3 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_nonempty:', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




@_coconut_tco  #266 (line in Coconut source)
def _get_many(n: int, m: Get[T.Any], got: T.Any) -> Get[T.List[T.Any]]:  #266 (line in Coconut source)
    """Runs m n times; got is the results so far, last to first, as a linked list."""  #267 (line in Coconut source)
    if n > 0:  #268 (line in Coconut source)
        return _coconut_tail_call_of(m.__bind__)(lambda x: _get_many(n - 1, m, (x, got)))  #268 (line in Coconut source)
    return _coconut_tail_call_of(Get.__pure__)(list(unfold(ident, got))[::-1])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_many)  #266 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _get_elems(fmt: _Format, tp: T.Any) -> Get[T.List[T.Any]]:  #271 (line in Coconut source)
    return _coconut_tail_call_of(getInt64be.__bind__)(lambda n: _get_many(n, _get(fmt, tp), None))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_elems)  #271 (line in Coconut source)


def _get_all(fmt: _Format, tps: _coconut.typing.Sequence[T.Any]) -> Get[T.List[T.Any]]:  #275 (line in Coconut source)
    """One of each type."""  #276 (line in Coconut source)
    return reduce(  #277 (line in Coconut source)
        lambda m, tp: m.__bind__(lambda xs: _get(fmt, tp).__fmap__(lambda x: xs + [x,])),  #278 (line in Coconut source)
        tps,  #279 (line in Coconut source)
        T.cast(Get[T.List[T.Any]], Get.__pure__([])))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_all)  #275 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _get_data(fmt: _Format, cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Get[T.Any]:  #284 (line in Coconut source)
    """A cls, which is owner or a variant of it."""  #285 (line in Coconut source)
    return _coconut_tail_call_of(_get_all(fmt, (tuple)(field_types(cls, args, owner).values())).__fmap__)(lambda xs: cls(*xs))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_data)  #284 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def _get_variant(fmt: _Format, variants: T.Tuple[T.Any, ...], args: T.Tuple[T.Any, ...], owner: T.Any) -> Get[T.Any]:  #289 (line in Coconut source)
    return _coconut_tail_call_of(_get_int(_tag_size(variants), "big", False).__bind__)(lambda tag:  #290 (line in Coconut source)
        _get_data(fmt, variants[tag], args, owner) if tag < len(variants)  #291 (line in Coconut source)
        else Get.__fail__("Unknown encoding for constructor"))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_variant)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _put_scaled(x: float) -> Put:  #296 (line in Coconut source)
    _coconut_where_m_0, _coconut_where_e_0 = decodeFloat(x)  #298 (line in Coconut source)


    return _coconut_tail_call_of((_then))(_put(_binary, _coconut_where_m_0), putInt64be(_coconut_where_e_0))  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_scaled)  #296 (line in Coconut source)


_binary = _Format(  #301 (line in Coconut source)
    put_method="__putBinary__",  #302 (line in Coconut source)
    get_method="__getBinary__",  #303 (line in Coconut source)
    name="Binary",  #304 (line in Coconut source)
    put_float=_put_scaled,  #305 (line in Coconut source)
    get_float=getWord8.__bind__(_get_integer).__bind__(lambda m: getInt64be.__fmap__(lambda e: encodeFloat(m, e))))  #306 (line in Coconut source)


# Whole values:


@_coconut_tco  #313 (line in Coconut source)
def encode(x: T.Any, tp: T.Any=T.Any) -> bytes:  #313 (line in Coconut source)
    """
    encode :: Binary a => a -> ByteString
    -- encodes x as a tp (by default, as whatever type it is)
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(runPut)(put(x, tp))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #313 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_1], bs: bytes) -> _coconut_typevar_A_1:  #321 (line in Coconut source)
    """
    decode :: Binary a => ByteString -> a
    -- raises an ErrorCall if bs isn't a tp (see decodeOrFail)
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(runGet)(get(tp), bs)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #321 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def decodeOrFail(tp: TypeForm[_coconut_typevar_A_2], bs: bytes) -> Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, _coconut_typevar_A_2])]:  #329 (line in Coconut source)
    """
    decodeOrFail :: Binary a => ByteString -> Either (ByteString, ByteOffset, String) (ByteString, ByteOffset, a)
    -- the unused input, how much was used, and the error or the result
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(runGetOrFail)(get(tp), bs)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeOrFail)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def encodeFile(path: str, x: T.Any, tp: T.Any=T.Any) -> IO[Unit]:  #337 (line in Coconut source)
    """
    encodeFile :: Binary a => FilePath -> a -> IO ()
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, encode(x, tp))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #337 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def decodeFile(tp: TypeForm[_coconut_typevar_A_3], path: str) -> IO[_coconut_typevar_A_3]:  #344 (line in Coconut source)
    """
    decodeFile :: Binary a => FilePath -> IO a
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_partial(decode, tp))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #344 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #351 (line in Coconut source)
def decodeFileOrFail(tp: TypeForm[_coconut_typevar_A_4], path: str) -> IO[Either[(_coconut.typing.Tuple[int, str]), _coconut_typevar_A_4]]:  #351 (line in Coconut source)
    """
    decodeFileOrFail :: Binary a => FilePath -> IO (Either (ByteOffset, String) a)
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_base_compose(_coconut_partial(decodeOrFail, tp), (_file_result, 0, False)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileOrFail)  #351 (line in Coconut source)


if TYPE_CHECKING:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def _file_result(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> Either[(_coconut.typing.Tuple[int, str]), T.Any]:  #358 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #358 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> None:  #358 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) and _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #358 (line in Coconut source)
            pass  #358 (line in Coconut source)
        elif _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #358 (line in Coconut source)
            _coconut.match_unhandled(result)  #358 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(result)[0]  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #358 (line in Coconut source)
                pass  #358 (line in Coconut source)
            else:  #358 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #358 (line in Coconut source)
        elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #358 (line in Coconut source)
            _coconut.match_unhandled(result)  #358 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(result)[0]  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #358 (line in Coconut source)
                pass  #358 (line in Coconut source)
            else:  #358 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #358 (line in Coconut source)
        else:  #358 (line in Coconut source)
            _coconut.match_must_be_total(result)  #358 (line in Coconut source)

else:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]', "return": 'Either[(_coconut.typing.Tuple[int, str]), T.Any]'})  #359 (line in Coconut source)
    def _file_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #358 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #358 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
        if not _coconut_match_check_4:  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #360 (line in Coconut source)
                offset = _coconut_sentinel  #360 (line in Coconut source)
                msg = _coconut_sentinel  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, Left):  #360 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, Left, 'Left', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #360 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70[0]  #360 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_71) == 3):  #360 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_71[1]  #360 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_71[2]  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_4 = True  #360 (line in Coconut source)
            if _coconut_match_check_4:  #360 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #360 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #360 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)):  #360 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)

                return _coconut_tail_call_of(Left)((offset, msg))  #360 (line in Coconut source)

        if not _coconut_match_check_4:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #361 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #361 (line in Coconut source)
                x = _coconut_sentinel  #361 (line in Coconut source)
            if _coconut_match_args_len == 1:  #361 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Right):  #361 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, Right, 'Right', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #361 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73[0]  #361 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 3):  #361 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[2]  #361 (line in Coconut source)
                            if not _coconut_match_kwargs:  #361 (line in Coconut source)
                                _coconut_match_check_4 = True  #361 (line in Coconut source)
            if _coconut_match_check_4:  #361 (line in Coconut source)
                x = _coconut_match_set_name_x  #361 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #361 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #361 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #361 (line in Coconut source)



        if _coconut_match_check_4 is False:  #358 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result:', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)




class Binary(T.Protocol):  #364 (line in Coconut source)
    """
    class Binary t where
        put :: t -> Put
        get :: Get t
    """  #369 (line in Coconut source)
    def __putBinary__(self) -> Put:  #370 (line in Coconut source)
        ...  #370 (line in Coconut source)


    @staticmethod  #372 (line in Coconut source)
    def __getBinary__(*args: T.Any) -> Get[T.Any]:  #373 (line in Coconut source)
        ...  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #373 (line in Coconut source)

__all__ = [  #376 (line in Coconut source)
    "Binary",  #377 (line in Coconut source)
    "put",  #378 (line in Coconut source)
    "get",  #379 (line in Coconut source)
    "putList",  #380 (line in Coconut source)
    "Get",  #381 (line in Coconut source)
    "Put",  #382 (line in Coconut source)
    "putWord8",  #383 (line in Coconut source)
    "getWord8",  #384 (line in Coconut source)
    "encode",  #385 (line in Coconut source)
    "decode",  #386 (line in Coconut source)
    "decodeOrFail",  #387 (line in Coconut source)
    "encodeFile",  #388 (line in Coconut source)
    "decodeFile",  #389 (line in Coconut source)
    "decodeFileOrFail"]  #390 (line in Coconut source)
