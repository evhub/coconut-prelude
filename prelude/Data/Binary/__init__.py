#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf50bf975

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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


def put(x: T.Any, tp: T.Any=T.Any) -> Put:  #70 (line in Coconut source)
    """
    put :: Binary t => t -> Put
    -- encodes x as a tp (by default, as whatever type it is)
    """  #74 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #76 (line in Coconut source)


    return _put_as(_coconut_where_origin_0, _coconut_where_args_0, x)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #70 (line in Coconut source)


def _is_class(origin: T.Any, *classes: type) -> bool:  #79 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, classes)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #79 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _put_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> Put:  #83 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #83 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 origin, args, x', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "x": 'T.Any', "return": 'Put'})  #84 (line in Coconut source)
    def _put_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """put, given the origin and arguments of the type to encode x as."""  #83 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #83 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #83 (line in Coconut source)
        while True:  #83 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #83 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #83 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    x = _coconut_sentinel  #86 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #86 (line in Coconut source)
                        x = _coconut_match_set_name_x  #86 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(x, "__putBinary__")):  #86 (line in Coconut source)
                    _coconut_match_check_0 = False  #86 (line in Coconut source)

                if _coconut_match_check_0:  #86 (line in Coconut source)

                        if TYPE_CHECKING:  #86 (line in Coconut source)
                            assert (defines)(x, "__putBinary__")  #86 (line in Coconut source)
                        return _coconut_tail_call_of(asPutM)(method(x, "__putBinary__")())  #86 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                    origin = _coconut_sentinel  #87 (line in Coconut source)
                    x = _coconut_sentinel  #87 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #87 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #87 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #87 (line in Coconut source)
                        x = _coconut_match_set_name_x  #87 (line in Coconut source)
                if _coconut_match_check_0 and not (origin is not type(x) and (not _is_class(origin, object) or origin in (T.Any, object))):  #87 (line in Coconut source)
                    _coconut_match_check_0 = False  #87 (line in Coconut source)

                if _coconut_match_check_0:  #87 (line in Coconut source)

                        if TYPE_CHECKING:  #87 (line in Coconut source)
                            assert origin is not type(x) and (not _is_class(origin, object) or origin in (T.Any, object))  #87 (line in Coconut source)
                        try:  #87 (line in Coconut source)
                            _coconut_tre_check_0 = _put_as is _coconut_recursive_func_0  #87 (line in Coconut source)
                        except _coconut.NameError:  #87 (line in Coconut source)
                            _coconut_tre_check_0 = False  #87 (line in Coconut source)
                        if _coconut_tre_check_0:  #87 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(type(x), (), x)  #87 (line in Coconut source)
                            continue  #87 (line in Coconut source)
                        else:  #87 (line in Coconut source)
                            return _coconut_tail_call_of(_put_as)(type(x), (), x)  #87 (line in Coconut source)


            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                    origin = _coconut_sentinel  #90 (line in Coconut source)
                    x = _coconut_sentinel  #90 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #90 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #90 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #90 (line in Coconut source)
                        x = _coconut_match_set_name_x  #90 (line in Coconut source)
                if _coconut_match_check_0 and not ((_is_class)(origin, FixedInt)):  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)

                if _coconut_match_check_0:  #90 (line in Coconut source)

                        if TYPE_CHECKING:  #90 (line in Coconut source)
                            assert (_is_class)(origin, FixedInt)  #90 (line in Coconut source)
                        return _coconut_tail_call_of(putBuilder)(_fixed(origin._bits // 8, "big", origin._signed, x))  #91 (line in Coconut source)

            if not _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
                if TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                    x = _coconut_sentinel  #92 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    if _coconut_match_args[0] == bool:  #92 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #92 (line in Coconut source)
                        x = _coconut_match_set_name_x  #92 (line in Coconut source)

                if _coconut_match_check_0:  #92 (line in Coconut source)

                        return _coconut_tail_call_of(putWord8)(1 if x else 0)  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #93 (line in Coconut source)
                if TYPE_CHECKING:  #93 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                    x = _coconut_sentinel  #93 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #93 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #93 (line in Coconut source)
                        x = _coconut_match_set_name_x  #93 (line in Coconut source)
                if _coconut_match_check_0 and not (-(2**31) <= x < 2**31):  #93 (line in Coconut source)
                    _coconut_match_check_0 = False  #93 (line in Coconut source)

                if _coconut_match_check_0:  #93 (line in Coconut source)

                        if TYPE_CHECKING:  #93 (line in Coconut source)
                            assert -(2**31) <= x < 2**31  #93 (line in Coconut source)
                        return _coconut_tail_call_of((_then))(putWord8(0), putInt32be(x))  #93 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #94 (line in Coconut source)
                if TYPE_CHECKING:  #94 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                    x = _coconut_sentinel  #94 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    if _coconut_match_args[0] == int:  #94 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #94 (line in Coconut source)
                        x = _coconut_match_set_name_x  #94 (line in Coconut source)

                if _coconut_match_check_0:  #94 (line in Coconut source)

                        return _coconut_tail_call_of((_then))((_then)(putWord8(1), putWord8(1 if x > 0 else 0xff)), _put_bytes(abs(x).to_bytes((x.bit_length() + 7) // 8, "little")))  #95 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                    x = _coconut_sentinel  #98 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    if _coconut_match_args[0] == float:  #98 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #98 (line in Coconut source)
                        x = _coconut_match_set_name_x  #98 (line in Coconut source)

                if _coconut_match_check_0:  #98 (line in Coconut source)

                        _coconut_where_m_0, _coconut_where_e_0 = decodeFloat(x)  #99 (line in Coconut source)
                        return (_then)(_put_as(int, (), _coconut_where_m_0), putInt64be(_coconut_where_e_0))  #98 (line in Coconut source)


            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                    x = _coconut_sentinel  #100 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    if _coconut_match_args[0] == str:  #100 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #100 (line in Coconut source)
                        x = _coconut_match_set_name_x  #100 (line in Coconut source)

                if _coconut_match_check_0:  #100 (line in Coconut source)

                        return _coconut_tail_call_of(_put_bytes)(x.encode("utf-8"))  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                    origin = _coconut_sentinel  #101 (line in Coconut source)
                    x = _coconut_sentinel  #101 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #101 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #101 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #101 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #101 (line in Coconut source)
                        x = _coconut_match_set_name_x  #101 (line in Coconut source)
                if _coconut_match_check_0 and not ((_is_class)(origin, (bytes, bytearray))):  #101 (line in Coconut source)
                    _coconut_match_check_0 = False  #101 (line in Coconut source)

                if _coconut_match_check_0:  #101 (line in Coconut source)

                        if TYPE_CHECKING:  #101 (line in Coconut source)
                            assert (_is_class)(origin, (bytes, bytearray))  #101 (line in Coconut source)
                        return _coconut_tail_call_of(_put_bytes)(bytes(x))  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                if TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                if _coconut_match_args_len == 3:  #102 (line in Coconut source)
                    if _coconut_match_args[2] is None:  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)

                if _coconut_match_check_0:  #102 (line in Coconut source)

                        return _putNothing  #102 (line in Coconut source)

            if not _coconut_match_check_0:  #103 (line in Coconut source)
                if not TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_match_args_len == 3)  #103 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #103 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                    if TYPE_CHECKING:  #103 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                    if _coconut_match_args_len == 3:  #103 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[2]  #103 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Nothing):  #103 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  #103 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #103 (line in Coconut source)
                                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                    _coconut_match_check_0 = True  #103 (line in Coconut source)

                if _coconut_match_check_0:  #103 (line in Coconut source)

                        return _coconut_tail_call_of(putWord8)(0)  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #104 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Just)):  #104 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #104 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #104 (line in Coconut source)
                    if TYPE_CHECKING:  #104 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                        args = _coconut_sentinel  #104 (line in Coconut source)
                        y = _coconut_sentinel  #104 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #104 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[1]  #104 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[2]  #104 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, Just):  #104 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  #104 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #104 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_12[0]  #104 (line in Coconut source)
                                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                    _coconut_match_check_0 = True  #104 (line in Coconut source)
                    if _coconut_match_check_0:  #104 (line in Coconut source)
                        if _coconut_match_set_name_args is not _coconut_sentinel:  #104 (line in Coconut source)
                            args = _coconut_match_set_name_args  #104 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #104 (line in Coconut source)
                            y = _coconut_match_set_name_y  #104 (line in Coconut source)

                if _coconut_match_check_0:  #104 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(1), put(y, _arg(args, 0)))  #104 (line in Coconut source)

            if not _coconut_match_check_0:  #105 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Left)):  #105 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #105 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #105 (line in Coconut source)
                    if TYPE_CHECKING:  #105 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                        args = _coconut_sentinel  #105 (line in Coconut source)
                        l = _coconut_sentinel  #105 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[1]  #105 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[2]  #105 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_13, Left):  #105 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  #105 (line in Coconut source)
                            if _coconut_match_temp_14 is not None:  #105 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_14[0]  #105 (line in Coconut source)
                                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                    _coconut_match_check_0 = True  #105 (line in Coconut source)
                    if _coconut_match_check_0:  #105 (line in Coconut source)
                        if _coconut_match_set_name_args is not _coconut_sentinel:  #105 (line in Coconut source)
                            args = _coconut_match_set_name_args  #105 (line in Coconut source)
                        if _coconut_match_set_name_l is not _coconut_sentinel:  #105 (line in Coconut source)
                            l = _coconut_match_set_name_l  #105 (line in Coconut source)

                if _coconut_match_check_0:  #105 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(0), put(l, _arg(args, 0)))  #105 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Right)):  #106 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #106 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #106 (line in Coconut source)
                    if TYPE_CHECKING:  #106 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                        args = _coconut_sentinel  #106 (line in Coconut source)
                        r = _coconut_sentinel  #106 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[1]  #106 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[2]  #106 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Right):  #106 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1)  #106 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #106 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_16[0]  #106 (line in Coconut source)
                                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                    _coconut_match_check_0 = True  #106 (line in Coconut source)
                    if _coconut_match_check_0:  #106 (line in Coconut source)
                        if _coconut_match_set_name_args is not _coconut_sentinel:  #106 (line in Coconut source)
                            args = _coconut_match_set_name_args  #106 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #106 (line in Coconut source)
                            r = _coconut_match_set_name_r  #106 (line in Coconut source)

                if _coconut_match_check_0:  #106 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putWord8(1), put(r, _arg(args, 1)))  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                if TYPE_CHECKING:  #107 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                    x = _coconut_sentinel  #107 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                    if _coconut_match_args[0] == _Fraction:  #107 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #107 (line in Coconut source)
                        x = _coconut_match_set_name_x  #107 (line in Coconut source)

                if _coconut_match_check_0:  #107 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(put(x.numerator), put(x.denominator))  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                _coconut_match_temp_18 = False  #108 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                    tp = _coconut_sentinel  #108 (line in Coconut source)
                    x = _coconut_sentinel  #108 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    if _coconut_match_args[0] == tuple:  #108 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[1]  #108 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2) and (_coconut_match_temp_19[1] == Ellipsis):  #108 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #108 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_19[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #108 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #108 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #108 (line in Coconut source)
                        x = _coconut_match_set_name_x  #108 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_18):  #108 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _put_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                if _coconut_match_check_0:  #108 (line in Coconut source)

                        return _coconut_tail_call_of(_put_elems)(tp, x)  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                    args = _coconut_sentinel  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    if _coconut_match_args[0] == tuple:  #109 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #109 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_21  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #109 (line in Coconut source)
                        args = _coconut_match_set_name_args  #109 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                        x = _coconut_match_set_name_x  #109 (line in Coconut source)

                if _coconut_match_check_0:  #109 (line in Coconut source)

                        return _coconut_tail_call_of(_put_all)((put(y, _arg(args, i)) for i, y in enumerate(x)))  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                    args = _coconut_sentinel  #110 (line in Coconut source)
                    x = _coconut_sentinel  #110 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    if _coconut_match_args[0] == NonEmpty:  #110 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #110 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_23  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #110 (line in Coconut source)
                        args = _coconut_match_set_name_args  #110 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #110 (line in Coconut source)
                        x = _coconut_match_set_name_x  #110 (line in Coconut source)

                if _coconut_match_check_0:  #110 (line in Coconut source)

                        return _coconut_tail_call_of(_put_elems)(_arg(args, 0), [x.head, *x.tail])  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                    origin = _coconut_sentinel  #111 (line in Coconut source)
                    args = _coconut_sentinel  #111 (line in Coconut source)
                    x = _coconut_sentinel  #111 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #111 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #111 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_25  #111 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_26  #111 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #111 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #111 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #111 (line in Coconut source)
                        args = _coconut_match_set_name_args  #111 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #111 (line in Coconut source)
                        x = _coconut_match_set_name_x  #111 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(origin, "_fields") and origin is not Seq or _union_variants(origin)):  #111 (line in Coconut source)
                    _coconut_match_check_0 = False  #111 (line in Coconut source)

                if _coconut_match_check_0:  #111 (line in Coconut source)

                        if TYPE_CHECKING:  #111 (line in Coconut source)
                            assert (hasattr)(origin, "_fields") and origin is not Seq or _union_variants(origin)  #111 (line in Coconut source)
                        return _coconut_tail_call_of(_put_data)(x)  #111 (line in Coconut source)

            if not _coconut_match_check_0:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                if TYPE_CHECKING:  #112 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                    args = _coconut_sentinel  #112 (line in Coconut source)
                    x = _coconut_sentinel  #112 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #112 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_29, _abc.Mapping):  #112 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_28  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #112 (line in Coconut source)
                        args = _coconut_match_set_name_args  #112 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #112 (line in Coconut source)
                        x = _coconut_match_set_name_x  #112 (line in Coconut source)

                if _coconut_match_check_0:  #112 (line in Coconut source)

                        return _coconut_tail_call_of((_then))(putInt64be(len(x)), _put_all(((_then)(put(k, _arg(args, 0)), put(v, _arg(args, 1))) for k, v in sorted(x.items(), key=_coconut.operator.itemgetter((0))))))  #113 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                    args = _coconut_sentinel  #116 (line in Coconut source)
                    x = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #116 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_31, _abc.Set):  #116 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_30  #116 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #116 (line in Coconut source)
                        args = _coconut_match_set_name_args  #116 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #116 (line in Coconut source)
                        x = _coconut_match_set_name_x  #116 (line in Coconut source)

                if _coconut_match_check_0:  #116 (line in Coconut source)

                        return _coconut_tail_call_of(_put_elems)(_arg(args, 0), sorted(x))  #116 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                    args = _coconut_sentinel  #117 (line in Coconut source)
                    x = _coconut_sentinel  #117 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #117 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, _abc.Iterable):  #117 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_32  #117 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #117 (line in Coconut source)
                        args = _coconut_match_set_name_args  #117 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #117 (line in Coconut source)
                        x = _coconut_match_set_name_x  #117 (line in Coconut source)

                if _coconut_match_check_0:  #117 (line in Coconut source)

                        return _coconut_tail_call_of(_put_elems)(_arg(args, 0), x)  #117 (line in Coconut source)

            if not _coconut_match_check_0:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                    x = _coconut_sentinel  #118 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #118 (line in Coconut source)
                        x = _coconut_match_set_name_x  #118 (line in Coconut source)

                if _coconut_match_check_0:  #118 (line in Coconut source)

                        return _coconut_tail_call_of(noInstance)("Binary", x)  #118 (line in Coconut source)



            if _coconut_match_check_0 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _put_as:', _coconut_match_args)  #83 (line in Coconut source)
            return None  #83 (line in Coconut source)

    _coconut_recursive_func_0 = _put_as  #83 (line in Coconut source)



_putNothing: Put = PutM.__mempty__()  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _then(a: Put, b: Put) -> Put:  #124 (line in Coconut source)
    return _coconut_tail_call_of(a.__mappend__)(b)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _put_all(puts: _coconut.typing.Iterable[Put]) -> Put:  #127 (line in Coconut source)
    return _coconut_tail_call_of(asPutM)(mconcat(puts))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #127 (line in Coconut source)


def _arg(args: T.Tuple[T.Any, ...], i: int) -> T.Any:  #130 (line in Coconut source)
    """The type of a container's elements, if it's known."""  #131 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #130 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _put_bytes(bs: bytes) -> Put:  #135 (line in Coconut source)
    return _coconut_tail_call_of((_then))(putInt64be(len(bs)), putByteString(bs))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_bytes)  #135 (line in Coconut source)


def _put_elems(tp: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> Put:  #138 (line in Coconut source)
    _coconut_where_elems_0 = list(xs)  #140 (line in Coconut source)


    return (_then)(putInt64be(len(_coconut_where_elems_0)), _put_all((put(x, tp) for x in _coconut_where_elems_0)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_elems)  #138 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def putList(xs: _coconut.typing.Iterable[T.Any]) -> Put:  #143 (line in Coconut source)
    """
    putList :: Binary t => [t] -> Put
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(_put_elems)(T.Any, xs)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putList)  #143 (line in Coconut source)


def _fields(cls: T.Any) -> T.List[T.Any]:  #150 (line in Coconut source)
    """The types of the fields of a data type."""  #151 (line in Coconut source)
    _coconut_where_hints_0 = T.get_type_hints(cls) if (hasattr)(cls, "__annotations__") else {}  #153 (line in Coconut source)


    return [_coconut_where_hints_0.get(name, T.Any) for name in cls._fields]  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #150 (line in Coconut source)


def _variants(cls: T.Any) -> T.Tuple[T.Any, ...]:  #156 (line in Coconut source)
    """The variants of a union, or of the one that cls is a variant of (just cls, if there isn't one)."""  #157 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_0__ := _union_of(cls)) is None else __coconut_none_coalesce_0__)) or (cls,)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #156 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _tag_size(variants: T.Tuple[T.Any, ...]) -> int:  #161 (line in Coconut source)
    """How many bytes the number of a variant takes."""  #162 (line in Coconut source)
    if len(variants) == 1:  #163 (line in Coconut source)
        return 0  #163 (line in Coconut source)
    return _coconut_tail_call_of(((lambda bits: (bits + 7) // 8)))((len(variants) - 1).bit_length())  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_size)  #161 (line in Coconut source)


def _put_data(x: T.Any) -> Put:  #166 (line in Coconut source)
    _coconut_where_cls_0: T.Any = type(x)  #170 (line in Coconut source)
    _coconut_where_variants_0 = _variants(_coconut_where_cls_0)  #171 (line in Coconut source)
    _coconut_where_size_0 = _tag_size(_coconut_where_variants_0)  #172 (line in Coconut source)


# Decoding:


    return (_then)(putBuilder(_fixed(_coconut_where_size_0, "big", False, _coconut_where_variants_0.index(_coconut_where_cls_0))), _put_all((put(getattr(x, name), tp) for name, tp in zip(_coconut_where_cls_0._fields, _fields(_coconut_where_cls_0)))))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_data)  #166 (line in Coconut source)


def get(tp: T.Any) -> Get[T.Any]:  #178 (line in Coconut source)
    """
    get :: Binary t => Get t
    -- decodes a tp
    """  #182 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #184 (line in Coconut source)


    return _get_as(_coconut_where_origin_1, _coconut_where_args_1)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #178 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _get_integer(tag: int) -> Get[int]:  #187 (line in Coconut source)
    if tag == 0:  #188 (line in Coconut source)
        return getInt32be  #188 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(lambda sign: _get_bytes.__fmap__(lambda bs: (1 if sign == 1 else -1) * int.from_bytes(bs, "little")))  #188 (line in Coconut source)


#: a size and then that many bytes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_integer)  #187 (line in Coconut source)


_get_bytes: Get[bytes] = getInt64be.__bind__(getByteString)  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _get_as(origin: T.Any, args: T.Tuple[T.Any, ...]) -> Get[T.Any]:  #197 (line in Coconut source)
        """get, given the type's origin and arguments."""  #197 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Get[T.Any]'})  #198 (line in Coconut source)
    def _get_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """get, given the type's origin and arguments."""  #197 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #197 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #197 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #197 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
        if not _coconut_match_check_1:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #200 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                origin = _coconut_sentinel  #200 (line in Coconut source)
                args = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #200 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #200 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_35  #200 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_36  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #200 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #200 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #200 (line in Coconut source)
                    args = _coconut_match_set_name_args  #200 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(origin, "__getBinary__")):  #200 (line in Coconut source)
                _coconut_match_check_1 = False  #200 (line in Coconut source)

            if _coconut_match_check_1:  #200 (line in Coconut source)

                    if TYPE_CHECKING:  #200 (line in Coconut source)
                        assert (defines)(origin, "__getBinary__")  #200 (line in Coconut source)
                    return _coconut_tail_call_of(method(origin, "__getBinary__"))(*args)  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                origin = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_1 = True  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #201 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #201 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is None or origin is type(None)):  #201 (line in Coconut source)
                _coconut_match_check_1 = False  #201 (line in Coconut source)

            if _coconut_match_check_1:  #201 (line in Coconut source)

                    if TYPE_CHECKING:  #201 (line in Coconut source)
                        assert origin is None or origin is type(None)  #201 (line in Coconut source)
                    return _coconut_tail_call_of(Get.__pure__)(None)  #201 (line in Coconut source)

        if not _coconut_match_check_1:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                origin = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_match_check_1:  #202 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #202 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #202 (line in Coconut source)
            if _coconut_match_check_1 and not (not _is_class(origin, object) or origin in (T.Any, object)):  #202 (line in Coconut source)
                _coconut_match_check_1 = False  #202 (line in Coconut source)

            if _coconut_match_check_1:  #202 (line in Coconut source)

                    if TYPE_CHECKING:  #202 (line in Coconut source)
                        assert not _is_class(origin, object) or origin in (T.Any, object)  #202 (line in Coconut source)
                    raise TypeError("no Binary instance for {_coconut_format_0!r} (decoding needs a specific type)".format(_coconut_format_0=(origin)))  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                origin = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #204 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #204 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #204 (line in Coconut source)
            if _coconut_match_check_1 and not ((_is_class)(origin, FixedInt)):  #204 (line in Coconut source)
                _coconut_match_check_1 = False  #204 (line in Coconut source)

            if _coconut_match_check_1:  #204 (line in Coconut source)

                    if TYPE_CHECKING:  #204 (line in Coconut source)
                        assert (_is_class)(origin, FixedInt)  #204 (line in Coconut source)
                    return _coconut_tail_call_of(_get_int(origin._bits // 8, "big", origin._signed).__fmap__)(origin)  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
            if _coconut_match_args_len == 2:  #206 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_1 = True  #206 (line in Coconut source)

            if _coconut_match_check_1:  #206 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(_get_bool)  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #207 (line in Coconut source)
            if _coconut_match_args_len == 2:  #207 (line in Coconut source)
                if _coconut_match_args[0] == int:  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  #207 (line in Coconut source)
                        _coconut_match_check_1 = True  #207 (line in Coconut source)

            if _coconut_match_check_1:  #207 (line in Coconut source)

                    return _coconut_tail_call_of(getWord8.__bind__)(_get_integer)  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
            if _coconut_match_args_len == 2:  #208 (line in Coconut source)
                if _coconut_match_args[0] == float:  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_1 = True  #208 (line in Coconut source)

            if _coconut_match_check_1:  #208 (line in Coconut source)

                    return _coconut_tail_call_of(get(int).__bind__)(lambda m: getInt64be.__fmap__(lambda e: encodeFloat(m, e)))  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
            if _coconut_match_args_len == 2:  #209 (line in Coconut source)
                if _coconut_match_args[0] == str:  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_1 = True  #209 (line in Coconut source)

            if _coconut_match_check_1:  #209 (line in Coconut source)

                    return _coconut_tail_call_of(_get_bytes.__fmap__)(((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #210 (line in Coconut source)
                origin = _coconut_sentinel  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #210 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #210 (line in Coconut source)
            if _coconut_match_check_1 and not ((_is_class)(origin, (bytes, bytearray))):  #210 (line in Coconut source)
                _coconut_match_check_1 = False  #210 (line in Coconut source)

            if _coconut_match_check_1:  #210 (line in Coconut source)

                    if TYPE_CHECKING:  #210 (line in Coconut source)
                        assert (_is_class)(origin, (bytes, bytearray))  #210 (line in Coconut source)
                    return _coconut_tail_call_of(_get_bytes.__fmap__)(origin)  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #211 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #211 (line in Coconut source)
                origin = _coconut_sentinel  #211 (line in Coconut source)
                args = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #211 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #211 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_37  #211 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_38  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #211 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #211 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #211 (line in Coconut source)
                    args = _coconut_match_set_name_args  #211 (line in Coconut source)
            if _coconut_match_check_1 and not ((_is_class)(origin, Maybe)):  #211 (line in Coconut source)
                _coconut_match_check_1 = False  #211 (line in Coconut source)

            if _coconut_match_check_1:  #211 (line in Coconut source)

                    if TYPE_CHECKING:  #211 (line in Coconut source)
                        assert (_is_class)(origin, Maybe)  #211 (line in Coconut source)
                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag: Get.__pure__(nothing) if tag == 0 else get(_arg(args, 0)).__fmap__(Just))  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #214 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                origin = _coconut_sentinel  #214 (line in Coconut source)
                args = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #214 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #214 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_39  #214 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_40  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #214 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #214 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #214 (line in Coconut source)
                    args = _coconut_match_set_name_args  #214 (line in Coconut source)
            if _coconut_match_check_1 and not ((_is_class)(origin, Either)):  #214 (line in Coconut source)
                _coconut_match_check_1 = False  #214 (line in Coconut source)

            if _coconut_match_check_1:  #214 (line in Coconut source)

                    if TYPE_CHECKING:  #214 (line in Coconut source)
                        assert (_is_class)(origin, Either)  #214 (line in Coconut source)
                    return _coconut_tail_call_of(getWord8.__bind__)(lambda tag: get(_arg(args, 0)).__fmap__(Left) if tag == 0 else get(_arg(args, 1)).__fmap__(Right))  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #217 (line in Coconut source)
            if _coconut_match_args_len == 2:  #217 (line in Coconut source)
                if _coconut_match_args[0] == _Fraction:  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_1 = True  #217 (line in Coconut source)

            if _coconut_match_check_1:  #217 (line in Coconut source)

                    if TYPE_CHECKING:  #218 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #218 (line in Coconut source)
                    else:  #218 (line in Coconut source)
                        @_coconut_tco  #218 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #218 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)
                            _coconut_match_check_2 = False  #218 (line in Coconut source)
                            _coconut_match_temp_41 = False  #218 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #218 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_sentinel  #218 (line in Coconut source)
                            if TYPE_CHECKING:  #218 (line in Coconut source)
                                n = _coconut_sentinel  #218 (line in Coconut source)
                                d = _coconut_sentinel  #218 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #218 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #218 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #218 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_args[0]  #218 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_42, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #218 (line in Coconut source)
                                    _coconut_match_temp_41 = _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)  #218 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_42[0]  #218 (line in Coconut source)
                                    _coconut_match_set_name_d = _coconut_match_temp_42[1]  #218 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                                        _coconut_match_check_2 = True  #218 (line in Coconut source)
                            if _coconut_match_check_2:  #218 (line in Coconut source)
                                if _coconut_match_set_name_n is not _coconut_sentinel:  #218 (line in Coconut source)
                                    n = _coconut_match_set_name_n  #218 (line in Coconut source)
                                if _coconut_match_set_name_d is not _coconut_sentinel:  #218 (line in Coconut source)
                                    d = _coconut_match_set_name_d  #218 (line in Coconut source)
                            if _coconut_match_check_2 and (_coconut_match_temp_41):  #218 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==_Fraction, _) = _get_all([int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)
                            if _coconut_match_check_2 is False:  #218 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(==_Fraction, _) = _get_all([int, int]).__fmap__(def ((n, d)) => _Fraction(n, d))', _coconut_match_args)  #218 (line in Coconut source)
                            return _coconut_tail_call_of(_Fraction)(n, d)  #218 (line in Coconut source)

                    return _coconut_tail_call_of(_get_all([int, int]).__fmap__)(((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            _coconut_match_temp_43 = False  #218 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                tp = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 2:  #218 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #218 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #218 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 2) and (_coconut_match_temp_44[1] == Ellipsis):  #218 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)  #218 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_44[0]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #218 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #218 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_43):  #218 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)

            if _coconut_match_check_1:  #218 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems(tp).__fmap__)(tuple)  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                args = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #219 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #219 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_45  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #219 (line in Coconut source)
                    args = _coconut_match_set_name_args  #219 (line in Coconut source)

            if _coconut_match_check_1:  #219 (line in Coconut source)

                    return _coconut_tail_call_of(_get_all(args).__fmap__)(tuple)  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                args = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                if _coconut_match_args[0] == NonEmpty:  #220 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #220 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_46  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #220 (line in Coconut source)
                    args = _coconut_match_set_name_args  #220 (line in Coconut source)

            if _coconut_match_check_1:  #220 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems(_arg(args, 0)).__bind__)(_get_nonempty)  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                args = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                if _coconut_match_args[0] == Seq:  #221 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #221 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_47  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #221 (line in Coconut source)
                    args = _coconut_match_set_name_args  #221 (line in Coconut source)

            if _coconut_match_check_1:  #221 (line in Coconut source)

                    return _coconut_tail_call_of(_get_elems(_arg(args, 0)).__fmap__)(lambda xs: Seq(*xs))  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #222 (line in Coconut source)
                origin = _coconut_sentinel  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #222 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #222 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #222 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(origin, "_fields")):  #222 (line in Coconut source)
                _coconut_match_check_1 = False  #222 (line in Coconut source)

            if _coconut_match_check_1:  #222 (line in Coconut source)

                    if TYPE_CHECKING:  #222 (line in Coconut source)
                        assert (hasattr)(origin, "_fields")  #222 (line in Coconut source)
                    return _coconut_tail_call_of(_get_all(_fields(origin)).__fmap__)(lambda xs: origin(*xs))  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                origin = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #223 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #223 (line in Coconut source)
            if _coconut_match_check_1 and not (_union_variants(origin)):  #223 (line in Coconut source)
                _coconut_match_check_1 = False  #223 (line in Coconut source)

            if _coconut_match_check_1:  #223 (line in Coconut source)

                    if TYPE_CHECKING:  #223 (line in Coconut source)
                        assert _union_variants(origin)  #223 (line in Coconut source)
                    return _coconut_tail_call_of(_get_variant)(_variants(origin))  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #224 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                origin = _coconut_sentinel  #224 (line in Coconut source)
                args = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #224 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #224 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_48  #224 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_49  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #224 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #224 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #224 (line in Coconut source)
                    args = _coconut_match_set_name_args  #224 (line in Coconut source)
            if _coconut_match_check_1 and not ((_is_class)(origin, _abc.Mapping)):  #224 (line in Coconut source)
                _coconut_match_check_1 = False  #224 (line in Coconut source)

            if _coconut_match_check_1:  #224 (line in Coconut source)

                    if TYPE_CHECKING:  #224 (line in Coconut source)
                        assert (_is_class)(origin, _abc.Mapping)  #224 (line in Coconut source)
                    return _coconut_tail_call_of(getInt64be.__bind__(lambda n: _get_many(n, _get_all([_arg(args, 0), _arg(args, 1)]), None)).__fmap__)(lambda pairs: _coconut_frozendict({k: v for k, v in pairs}))  #225 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #228 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                origin = _coconut_sentinel  #228 (line in Coconut source)
                args = _coconut_sentinel  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #228 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #228 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_50  #228 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_51  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #228 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #228 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #228 (line in Coconut source)
                    args = _coconut_match_set_name_args  #228 (line in Coconut source)
            if _coconut_match_check_1 and not ((_is_class)(origin, _abc.Set)):  #228 (line in Coconut source)
                _coconut_match_check_1 = False  #228 (line in Coconut source)

            if _coconut_match_check_1:  #228 (line in Coconut source)

                    if TYPE_CHECKING:  #228 (line in Coconut source)
                        assert (_is_class)(origin, _abc.Set)  #228 (line in Coconut source)
                    return _coconut_tail_call_of(_get_elems(_arg(args, 0)).__fmap__)(frozenset)  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                origin = _coconut_sentinel  #229 (line in Coconut source)
                args = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #229 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #229 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_52  #229 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_53  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #229 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #229 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #229 (line in Coconut source)
                    args = _coconut_match_set_name_args  #229 (line in Coconut source)
            if _coconut_match_check_1 and not ((_is_class)(origin, _abc.Iterable)):  #229 (line in Coconut source)
                _coconut_match_check_1 = False  #229 (line in Coconut source)

            if _coconut_match_check_1:  #229 (line in Coconut source)

                    if TYPE_CHECKING:  #229 (line in Coconut source)
                        assert (_is_class)(origin, _abc.Iterable)  #229 (line in Coconut source)
                    return _coconut_tail_call_of(_get_elems)(_arg(args, 0))  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                origin = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #230 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_1 = True  #230 (line in Coconut source)
            if _coconut_match_check_1:  #230 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #230 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #230 (line in Coconut source)

            if _coconut_match_check_1:  #230 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Binary", origin)  #230 (line in Coconut source)



        if _coconut_match_check_1 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_as:', _coconut_match_args)  #197 (line in Coconut source)




@_coconut_tco  #233 (line in Coconut source)
def _get_bool(n: int) -> Get[bool]:  #233 (line in Coconut source)
    if n in (0, 1):  #234 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(n == 1)  #234 (line in Coconut source)
    return _coconut_tail_call_of(Get.__fail__)("Could not map value {_coconut_format_0} to Bool".format(_coconut_format_0=(n)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_bool)  #233 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def _get_nonempty(xs: T.List[T.Any]) -> Get[NonEmpty[T.Any]]:  #237 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Get[NonEmpty[T.Any]]'})  #238 (line in Coconut source)
    def _get_nonempty(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #237 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #237 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #237 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #237 (line in Coconut source)
        if not _coconut_match_check_3:  #239 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) >= 1):  #239 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
                _coconut_match_temp_54 = False  #239 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #239 (line in Coconut source)
                if TYPE_CHECKING:  #239 (line in Coconut source)
                    x = _coconut_sentinel  #239 (line in Coconut source)
                    xs = _coconut_sentinel  #239 (line in Coconut source)
                if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #239 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) >= 1):  #239 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)  #239 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_55[0]  #239 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut.list(_coconut_match_temp_55[1:])  #239 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_56  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_3 = True  #239 (line in Coconut source)
                if _coconut_match_check_3:  #239 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #239 (line in Coconut source)
                        x = _coconut_match_set_name_x  #239 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #239 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #239 (line in Coconut source)
                if _coconut_match_check_3 and (_coconut_match_temp_54):  #239 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _get_nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)

            if _coconut_match_check_3:  #239 (line in Coconut source)

                    return _coconut_tail_call_of(Get.__pure__)(NonEmpty(x, xs))  #239 (line in Coconut source)

        if not _coconut_match_check_3:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_3 = True  #240 (line in Coconut source)

            if _coconut_match_check_3:  #240 (line in Coconut source)

                    return _coconut_tail_call_of(Get.__fail__)("NonEmpty.fromList: empty list")  #240 (line in Coconut source)



        if _coconut_match_check_3 is False:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_nonempty:', _coconut_match_args)  #237 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def _get_many(n: int, m: Get[T.Any], got: T.Any) -> Get[T.List[T.Any]]:  #243 (line in Coconut source)
    """Runs m n times; got is the results so far, last to first, as a linked list."""  #244 (line in Coconut source)
    if n > 0:  #245 (line in Coconut source)
        return _coconut_tail_call_of(m.__bind__)(lambda x: _get_many(n - 1, m, (x, got)))  #245 (line in Coconut source)
    return _coconut_tail_call_of(Get.__pure__)(list(unfold(ident, got))[::-1])  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_many)  #243 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _get_elems(tp: T.Any) -> Get[T.List[T.Any]]:  #248 (line in Coconut source)
    return _coconut_tail_call_of(getInt64be.__bind__)(lambda n: _get_many(n, get(tp), None))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_elems)  #248 (line in Coconut source)


def _get_all(tps: _coconut.typing.Sequence[T.Any]) -> Get[T.List[T.Any]]:  #252 (line in Coconut source)
    """One of each type."""  #253 (line in Coconut source)
    return reduce(lambda m, tp: m.__bind__(lambda xs: get(tp).__fmap__(lambda x: xs + [x,])), tps, T.cast(Get[T.List[T.Any]], Get.__pure__([])))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_all)  #252 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _get_variant(variants: T.Tuple[T.Any, ...]) -> Get[T.Any]:  #261 (line in Coconut source)
    return _coconut_tail_call_of(_get_int(_tag_size(variants), "big", False).__bind__)(lambda tag: _get_as(variants[tag], ()) if tag < len(variants) else Get.__fail__("Unknown encoding for constructor"))  #262 (line in Coconut source)


# Whole values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_variant)  #261 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def encode(x: T.Any, tp: T.Any=T.Any) -> bytes:  #271 (line in Coconut source)
    """
    encode :: Binary a => a -> ByteString
    -- encodes x as a tp (by default, as whatever type it is)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(runPut)(put(x, tp))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def decode(tp: T.Any, bs: bytes) -> T.Any:  #279 (line in Coconut source)
    """
    decode :: Binary a => ByteString -> a
    -- raises an ErrorCall if bs isn't a tp (see decodeOrFail)
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(runGet)(get(tp), bs)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #279 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def decodeOrFail(tp: T.Any, bs: bytes) -> Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]:  #287 (line in Coconut source)
    """
    decodeOrFail :: Binary a => ByteString -> Either (ByteString, ByteOffset, String) (ByteString, ByteOffset, a)
    -- the unused input, how much was used, and the error or the result
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(runGetOrFail)(get(tp), bs)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeOrFail)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def encodeFile(path: str, x: T.Any, tp: T.Any=T.Any) -> IO[Unit]:  #295 (line in Coconut source)
    """
    encodeFile :: Binary a => FilePath -> a -> IO ()
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, encode(x, tp))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def decodeFile(tp: T.Any, path: str) -> IO[T.Any]:  #302 (line in Coconut source)
    """
    decodeFile :: Binary a => FilePath -> IO a
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_partial(decode, tp))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def decodeFileOrFail(tp: T.Any, path: str) -> IO[Either[(_coconut.typing.Tuple[int, str]), T.Any]]:  #309 (line in Coconut source)
    """
    decodeFileOrFail :: Binary a => FilePath -> IO (Either (ByteOffset, String) a)
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(_coconut_base_compose(_coconut_partial(decodeOrFail, tp), (_file_result, 0, False)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileOrFail)  #309 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _file_result(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> Either[(_coconut.typing.Tuple[int, str]), T.Any]:  #316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #316 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(result: Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]) -> None:  #316 (line in Coconut source)
        if _coconut.isinstance(result, Left) and _coconut.isinstance(result, Right):  #316 (line in Coconut source)
            pass  #316 (line in Coconut source)
        elif _coconut.isinstance(result, Left):  #316 (line in Coconut source)
            _coconut.match_unhandled(result)  #316 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(result)[0]  #316 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #316 (line in Coconut source)
                pass  #316 (line in Coconut source)
            else:  #316 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #316 (line in Coconut source)
        elif _coconut.isinstance(result, Right):  #316 (line in Coconut source)
            _coconut.match_unhandled(result)  #316 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(result)[0]  #316 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #316 (line in Coconut source)
                pass  #316 (line in Coconut source)
            else:  #316 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #316 (line in Coconut source)
        else:  #316 (line in Coconut source)
            _coconut.match_must_be_total(result)  #316 (line in Coconut source)

else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[(_coconut.typing.Tuple[bytes, int, str]), (_coconut.typing.Tuple[bytes, int, T.Any])]', "return": 'Either[(_coconut.typing.Tuple[int, str]), T.Any]'})  #317 (line in Coconut source)
    def _file_result(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #316 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #316 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #316 (line in Coconut source)
        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #316 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #316 (line in Coconut source)
        if not _coconut_match_check_4:  #318 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Left)):  #318 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
                _coconut_match_temp_57 = False  #318 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #318 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #318 (line in Coconut source)
                if TYPE_CHECKING:  #318 (line in Coconut source)
                    offset = _coconut_sentinel  #318 (line in Coconut source)
                    msg = _coconut_sentinel  #318 (line in Coconut source)
                if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #318 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, Left):  #318 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Left, 'Left', 1)  #318 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #318 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut_match_temp_59[0]  #318 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_60, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_60) == 3):  #318 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types)  #318 (line in Coconut source)
                                _coconut_match_set_name_offset = _coconut_match_temp_60[1]  #318 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_match_temp_60[2]  #318 (line in Coconut source)
                                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                                    _coconut_match_check_4 = True  #318 (line in Coconut source)
                if _coconut_match_check_4:  #318 (line in Coconut source)
                    if _coconut_match_set_name_offset is not _coconut_sentinel:  #318 (line in Coconut source)
                        offset = _coconut_match_set_name_offset  #318 (line in Coconut source)
                    if _coconut_match_set_name_msg is not _coconut_sentinel:  #318 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #318 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_57):  #318 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #318 (line in Coconut source)

            if _coconut_match_check_4:  #318 (line in Coconut source)

                    return _coconut_tail_call_of(Left)((offset, msg))  #318 (line in Coconut source)

        if not _coconut_match_check_4:  #319 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Right)):  #319 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
                _coconut_match_temp_61 = False  #319 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #319 (line in Coconut source)
                if TYPE_CHECKING:  #319 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #319 (line in Coconut source)
                    x = _coconut_sentinel  #319 (line in Coconut source)
                if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #319 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Right):  #319 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, Right, 'Right', 1)  #319 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #319 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_63[0]  #319 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_64, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 3):  #319 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)  #319 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_64[2]  #319 (line in Coconut source)
                                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                    _coconut_match_check_4 = True  #319 (line in Coconut source)
                if _coconut_match_check_4:  #319 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #319 (line in Coconut source)
                        x = _coconut_match_set_name_x  #319 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_61):  #319 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _file_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #319 (line in Coconut source)

            if _coconut_match_check_4:  #319 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(x)  #319 (line in Coconut source)



        if _coconut_match_check_4 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_result:', _coconut_match_args)  #316 (line in Coconut source)




class Binary(T.Protocol):  #322 (line in Coconut source)
    """
    class Binary t where
        put :: t -> Put
        get :: Get t
    """  #327 (line in Coconut source)
    def __putBinary__(self) -> Put:  #328 (line in Coconut source)
        ...  #328 (line in Coconut source)


    @staticmethod  #330 (line in Coconut source)
    def __getBinary__(*args: T.Any) -> Get[T.Any]:  #331 (line in Coconut source)
        ...  #331 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #331 (line in Coconut source)

__all__ = ["Binary", "put", "get", "putList", "Get", "Put", "putWord8", "getWord8", "encode", "decode", "decodeOrFail", "encodeFile", "decodeFile", "decodeFileOrFail"]  #334 (line in Coconut source)
