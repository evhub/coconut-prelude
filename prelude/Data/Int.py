#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7a94807

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Data/Int.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Int: signed fixed-width integers (Int8, Int16, Int32, Int64), whose
arithmetic wraps around on overflow, as in Haskell.

They're subclasses of int, so they work anywhere ints do; arithmetic
with other ints stays in the fixed-width type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)


class _IntBase(int):  #12 (line in Coconut source)
    """
    The base class of int subclasses whose arithmetic stays in the
    subclass: every result goes through the subclass's constructor, which
    wraps it (FixedInt) or checks it (Natural).
    """  #17 (line in Coconut source)
    def __fromEnum__(self) -> int:  #18 (line in Coconut source)
        return int(self)  #18 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #20 (line in Coconut source)
    def __add__(self, other: int) -> T.Self:  # type: ignore[override]  #20 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) + int(other))  # type: ignore[override]  #20 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #21 (line in Coconut source)
    def __radd__(self, other: int) -> T.Self:  # type: ignore[override]  #21 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) + int(self))  # type: ignore[override]  #21 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #22 (line in Coconut source)
    def __sub__(self, other: int) -> T.Self:  # type: ignore[override]  #22 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) - int(other))  # type: ignore[override]  #22 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #23 (line in Coconut source)
    def __rsub__(self, other: int) -> T.Self:  # type: ignore[override]  #23 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) - int(self))  # type: ignore[override]  #23 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #24 (line in Coconut source)
    def __mul__(self, other: int) -> T.Self:  # type: ignore[override]  #24 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) * int(other))  # type: ignore[override]  #24 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #25 (line in Coconut source)
    def __rmul__(self, other: int) -> T.Self:  # type: ignore[override]  #25 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) * int(self))  # type: ignore[override]  #25 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #26 (line in Coconut source)
    def __floordiv__(self, other: int) -> T.Self:  # type: ignore[override]  #26 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) // int(other))  # type: ignore[override]  #26 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #27 (line in Coconut source)
    def __rfloordiv__(self, other: int) -> T.Self:  # type: ignore[override]  #27 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) // int(self))  # type: ignore[override]  #27 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #28 (line in Coconut source)
    def __mod__(self, other: int) -> T.Self:  # type: ignore[override]  #28 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) % int(other))  # type: ignore[override]  #28 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #29 (line in Coconut source)
    def __rmod__(self, other: int) -> T.Self:  # type: ignore[override]  #29 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) % int(self))  # type: ignore[override]  #29 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #30 (line in Coconut source)
    def __pow__(self, other: int) -> T.Self:  # type: ignore[override]  #30 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self)**int(other))  # type: ignore[override]  #30 (line in Coconut source)

    @_coconut_tco  #31 (line in Coconut source)
    def __neg__(self) -> T.Self:  #31 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(-int(self))  #31 (line in Coconut source)

    def __pos__(self) -> T.Self:  #32 (line in Coconut source)
        return self  #32 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __abs__(self) -> T.Self:  #33 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(abs(int(self)))  #33 (line in Coconut source)

    @_coconut_tco  #34 (line in Coconut source)
    def __invert__(self) -> T.Self:  #34 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(~int(self))  #34 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #35 (line in Coconut source)
    def __and__(self, other: int) -> T.Self:  # type: ignore[override]  #35 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) & int(other))  # type: ignore[override]  #35 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #36 (line in Coconut source)
    def __rand__(self, other: int) -> T.Self:  # type: ignore[override]  #36 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) & int(self))  # type: ignore[override]  #36 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #37 (line in Coconut source)
    def __or__(self, other: int) -> T.Self:  # type: ignore[override]  #37 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) | int(other))  # type: ignore[override]  #37 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #38 (line in Coconut source)
    def __ror__(self, other: int) -> T.Self:  # type: ignore[override]  #38 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) | int(self))  # type: ignore[override]  #38 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #39 (line in Coconut source)
    def __xor__(self, other: int) -> T.Self:  # type: ignore[override]  #39 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) ^ int(other))  # type: ignore[override]  #39 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #40 (line in Coconut source)
    def __rxor__(self, other: int) -> T.Self:  # type: ignore[override]  #40 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(other) ^ int(self))  # type: ignore[override]  #40 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #41 (line in Coconut source)
    def __lshift__(self, other: int) -> T.Self:  # type: ignore[override]  #41 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) << int(other))  # type: ignore[override]  #41 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #42 (line in Coconut source)
    def __rshift__(self, other: int) -> T.Self:  # type: ignore[override]  #42 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) >> int(other))  # type: ignore[override]  #42 (line in Coconut source)


    def __divmod__(self, other: int) -> (_coconut.typing.Tuple[T.Self, T.Self]):  # type: ignore[override]  #44 (line in Coconut source)
        return (self // other, self % other)  #45 (line in Coconut source)


    def __repr__(self) -> str:  #47 (line in Coconut source)
        return f"{type(self).__name__}({int(self)})"  #47 (line in Coconut source)


    def __str__(self) -> str:  #49 (line in Coconut source)
        return str(int(self))  #49 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #51 (line in Coconut source)
        _coconut_where_n_0 = int(self)  #53 (line in Coconut source)


        return lambda s: (f"({_coconut_where_n_0})" if d > 6 and _coconut_where_n_0 < 0 else str(_coconut_where_n_0)) + s  #52 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #53 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

class FixedInt(_IntBase):  #56 (line in Coconut source)
    """
    The base class of fixed-width integers: subclasses set _bits and
    _signed. Arithmetic wraps modulo 2**_bits.
    """  #60 (line in Coconut source)
    _bits: T.ClassVar[int] = 64  #61 (line in Coconut source)
    _signed: T.ClassVar[bool] = True  #62 (line in Coconut source)

    @_coconut_tco  #64 (line in Coconut source)
    def __new__(cls, x: T.SupportsInt=0) -> T.Self:  #64 (line in Coconut source)
        n = int(x) % (1 << cls._bits)  #65 (line in Coconut source)
        wrapped = (  #66 (line in Coconut source)
            n - (1 << cls._bits) if cls._signed and n >= 1 << (cls._bits - 1) else n)  #67 (line in Coconut source)
        return _coconut_tail_call_of(int.__new__)(cls, wrapped)  #69 (line in Coconut source)


    @classmethod  #71 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def __minBound__(cls) -> T.Self:  #72 (line in Coconut source)
        return _coconut_tail_call_of(cls)(-(1 << (cls._bits - 1)) if cls._signed else 0)  #72 (line in Coconut source)


    @classmethod  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def __maxBound__(cls) -> T.Self:  #75 (line in Coconut source)
        return _coconut_tail_call_of(cls)(  #75 (line in Coconut source)
            (1 << (cls._bits - 1)) - 1 if cls._signed else (1 << cls._bits) - 1)  #76 (line in Coconut source)


    @classmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __toEnum__(cls, n: int) -> T.Self:  #80 (line in Coconut source)
        if not int(cls.__minBound__()) <= n <= int(cls.__maxBound__()):  #81 (line in Coconut source)
            raise ValueError(f"toEnum: {n} is out of range for {cls.__name__}")  #82 (line in Coconut source)
        return _coconut_tail_call_of(cls)(n)  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __succ__(self) -> T.Self:  #85 (line in Coconut source)
        if self == self.__maxBound__():  #86 (line in Coconut source)
            raise OverflowError(f"succ: {type(self).__name__} maxBound")  #87 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) + 1)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __pred__(self) -> T.Self:  #90 (line in Coconut source)
        if self == self.__minBound__():  #91 (line in Coconut source)
            raise OverflowError(f"pred: {type(self).__name__} minBound")  #92 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(int(self) - 1)  #93 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #95 (line in Coconut source)
    def __pow__(self, other: int) -> T.Self:  # type: ignore[override]  #95 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(pow(int(self), int(other), 1 << self._bits))  # type: ignore[override]  #95 (line in Coconut source)


    def __bitSize__(self) -> int:  #97 (line in Coconut source)
        return self._bits  #97 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #97 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #97 (line in Coconut source)

class Int(FixedInt):  #100 (line in Coconut source)
    """
    data Int -- a 64-bit signed integer
    -- (functions here that return an Int, such as length, return a Python
    --  int; use this for arithmetic that has to overflow like Haskell's)
    """  #105 (line in Coconut source)
    _bits = 64  #106 (line in Coconut source)


class Int8(FixedInt):  #109 (line in Coconut source)
    """data Int8 -- an 8-bit signed integer"""  #110 (line in Coconut source)
    _bits = 8  #111 (line in Coconut source)


class Int16(FixedInt):  #114 (line in Coconut source)
    """data Int16 -- a 16-bit signed integer"""  #115 (line in Coconut source)
    _bits = 16  #116 (line in Coconut source)


class Int32(FixedInt):  #119 (line in Coconut source)
    """data Int32 -- a 32-bit signed integer"""  #120 (line in Coconut source)
    _bits = 32  #121 (line in Coconut source)


class Int64(FixedInt):  #124 (line in Coconut source)
    """data Int64 -- a 64-bit signed integer"""  #125 (line in Coconut source)
    _bits = 64  #126 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "FixedInt",  #130 (line in Coconut source)
    "Int8",  #131 (line in Coconut source)
    "Int16",  #132 (line in Coconut source)
    "Int32",  #133 (line in Coconut source)
    "Int64",  #134 (line in Coconut source)
    "Int"]  #135 (line in Coconut source)
