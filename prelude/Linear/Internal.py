#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb40baa5a

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Linear/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What prelude.Linear's vectors have in common.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import Monadic  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import mappend  #7 (line in Coconut source)
from prelude.base.foldable import sequenceA  #8 (line in Coconut source)
from prelude.base.num import FloatingNumber  #9 (line in Coconut source)
from prelude.base.num import acos  #9 (line in Coconut source)
from prelude.base.num import acosh  #9 (line in Coconut source)
from prelude.base.num import asin  #9 (line in Coconut source)
from prelude.base.num import asinh  #9 (line in Coconut source)
from prelude.base.num import atan  #9 (line in Coconut source)
from prelude.base.num import atanh  #9 (line in Coconut source)
from prelude.base.num import cos  #9 (line in Coconut source)
from prelude.base.num import cosh  #9 (line in Coconut source)
from prelude.base.num import exp  #9 (line in Coconut source)
from prelude.base.num import expm1  #9 (line in Coconut source)
from prelude.base.num import log  #9 (line in Coconut source)
from prelude.base.num import log1p  #9 (line in Coconut source)
from prelude.base.num import signum  #9 (line in Coconut source)
from prelude.base.num import sin  #9 (line in Coconut source)
from prelude.base.num import sinh  #9 (line in Coconut source)
from prelude.base.num import sqrt  #9 (line in Coconut source)
from prelude.base.num import tan  #9 (line in Coconut source)
from prelude.base.num import tanh  #9 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #30 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #31 (line in Coconut source)


class E(_coconut.typing.NamedTuple("E", [("el", 'T.Any')])):  #34 (line in Coconut source)
    """
    newtype E t = E {el :: forall x. Lens' (t x) x}
    -- one of the places in a vector, as a lens
    """  #38 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('el',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        el: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (el,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('el',))  #34 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)
class Vector(Monadic[_coconut_typevar_A_0], FloatingNumber, _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
    """
    The base class of the vectors whose elements are the fields of a data type.

    Each is a Functor, an Applicative, a Monad (whose bind is the diagonal: the
    first element of func(the first element), and so on), Foldable,
    Traversable, and Representable (by the names of its fields, or the Es).

    A vector is also a number, as it is in Haskell: anything that can be done to
    numbers is done to each element, and a number by itself is a vector of
    that number. So V2(1, 2) + V2(3, 4) is V2(4, 6), 2 * V2(1, 2) is V2(2, 4), and
    V2(1, 2) * V2(3, 4) is V2(3, 8), which isn't either of the products of
    vectors (see dot and cross).
    """  #54 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)

# What a type that's laid out in another way defines:

    def _elements(self) -> T.Tuple[T.Any, ...]:  # type: ignore[arg-type]  #59 (line in Coconut source)
        return tuple(tuple.__iter__(self))  # type: ignore[arg-type]  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def _with(self, elements: _coconut.typing.Iterable[T.Any]) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(*elements)  #61 (line in Coconut source)


    @classmethod  #63 (line in Coconut source)
    def _positions(cls) -> T.Tuple[str, ...]:  # type: ignore[attr-defined]  #64 (line in Coconut source)
        return cls._fields  # type: ignore[attr-defined]  #64 (line in Coconut source)


    @classmethod  #66 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def _of(cls, elements: _coconut.typing.Iterable[T.Any]) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(cls)(*elements)  #67 (line in Coconut source)

# The rest is in terms of those:


    @_coconut_tco  #71 (line in Coconut source)
    def _zip(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #71 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(map(func, self._elements(), self._same(other)._elements()))  #72 (line in Coconut source)


    def _same(self, other: T.Any) -> T.Any:  #74 (line in Coconut source)
        """A vector like this one, from one that has to be."""  #75 (line in Coconut source)
        if type(other) is not type(self) or len(other._elements()) != len(self._elements()):  #76 (line in Coconut source)
            raise TypeError(f"{other!r} isn't the same kind of vector as {self!r}")  #77 (line in Coconut source)
        return other  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def _coerce(self, x: T.Any) -> T.Any:  #80 (line in Coconut source)
        """A number as a vector like this one."""  #81 (line in Coconut source)
        return _coconut_tail_call_of(self._with)([x,] * len(self._elements()))  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def _arithmetic(self, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: T.Any) -> T.Any:  #84 (line in Coconut source)
        """func, on this and another vector or a number."""  #85 (line in Coconut source)
        if type(other) is type(self):  #87 (line in Coconut source)
            return _coconut_tail_call_of(self._zip)(func, other)  #87 (line in Coconut source)
        if (hasattr)(other, "__iter__"):  #88 (line in Coconut source)
            return NotImplemented  #88 (line in Coconut source)
        return _coconut_tail_call_of(self._zip)(func, self._coerce(other))  #89 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def _over(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(map(func, self._elements()))  #92 (line in Coconut source)


    @classmethod  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #95 (line in Coconut source)
        return _coconut_tail_call_of(cls._of)([x,] * len(cls._positions()))  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #97 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(func)  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #99 (line in Coconut source)
        return _coconut_tail_call_of(self._zip)((lambda f, x: f(x)), other)  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #101 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((self._same(func(x))._elements()[i] for i, x in enumerate(self._elements())))  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(self._elements)()  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #106 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(self._with, sequenceA([func(x) for x in self._elements()]))  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #108 (line in Coconut source)
        return _coconut_tail_call_of(self._zip)(mappend, other)  #108 (line in Coconut source)


    @_coconut_tco  #110 (line in Coconut source)
    def __indexRep__(self, position: T.Any) -> T.Any:  #110 (line in Coconut source)
        if (isinstance)(position, E):  #111 (line in Coconut source)
            return _coconut_tail_call_of(view)(position.el, self)  #111 (line in Coconut source)
        return self._elements()[self._positions().index(position)]  #111 (line in Coconut source)


    @classmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __tabulate__(cls, func: _coconut.typing.Callable[[str], T.Any]) -> T.Any:  #114 (line in Coconut source)
        return _coconut_tail_call_of(cls._of)(map(func, cls._positions()))  #114 (line in Coconut source)


    def _component(self, name: str) -> T.Any:  #116 (line in Coconut source)
        """The element that _x, _y, _z, or _w is about."""  #117 (line in Coconut source)
        return self._elements()[self._positions().index(name)]  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def _with_component(self, name: str, x: T.Any) -> T.Any:  #120 (line in Coconut source)
        return _coconut_tail_call_of(self._with)((x if other == name else y for other, y in zip(self._positions(), self._elements())))  #121 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #123 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #123 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.add), other)  # type: ignore[override]  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Self:  #125 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.add), other)  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Self:  #127 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut_minus), other)  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Self:  #129 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((lambda x, y: y - x), other)  #129 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #131 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #131 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.mul), other)  # type: ignore[override]  #131 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #133 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #133 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((lambda x, y: y * x), other)  # type: ignore[override]  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Self:  #135 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.truediv), other)  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Self:  #137 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((lambda x, y: y / x), other)  #137 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Self:  #139 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((_coconut.operator.pow), other)  #139 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Self:  #141 (line in Coconut source)
        return _coconut_tail_call_of(self._arithmetic)((lambda x, y: y**x), other)  #141 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __neg__(self) -> T.Self:  #143 (line in Coconut source)
        return _coconut_tail_call_of(self._over)((_coconut_minus))  #143 (line in Coconut source)


    def __pos__(self) -> T.Self:  #145 (line in Coconut source)
        return self  #145 (line in Coconut source)


    @_coconut_tco  #147 (line in Coconut source)
    def __abs__(self) -> T.Self:  #147 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(abs)  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __signum__(self) -> T.Self:  #149 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(signum)  #149 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def __exp__(self) -> T.Self:  #151 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(exp)  #151 (line in Coconut source)


    @_coconut_tco  #153 (line in Coconut source)
    def __expm1__(self) -> T.Self:  #153 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(expm1)  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __log__(self) -> T.Self:  #155 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(log)  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def __log1p__(self) -> T.Self:  #157 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(log1p)  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __sqrt__(self) -> T.Self:  #159 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(sqrt)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __sin__(self) -> T.Self:  #161 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(sin)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __cos__(self) -> T.Self:  #163 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(cos)  #163 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __tan__(self) -> T.Self:  #165 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(tan)  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __asin__(self) -> T.Self:  #167 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(asin)  #167 (line in Coconut source)


    @_coconut_tco  #169 (line in Coconut source)
    def __acos__(self) -> T.Self:  #169 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(acos)  #169 (line in Coconut source)


    @_coconut_tco  #171 (line in Coconut source)
    def __atan__(self) -> T.Self:  #171 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(atan)  #171 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __sinh__(self) -> T.Self:  #173 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(sinh)  #173 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def __cosh__(self) -> T.Self:  #175 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(cosh)  #175 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __tanh__(self) -> T.Self:  #177 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(tanh)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __asinh__(self) -> T.Self:  #179 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(asinh)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __acosh__(self) -> T.Self:  #181 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(acosh)  #181 (line in Coconut source)


    @_coconut_tco  #183 (line in Coconut source)
    def __atanh__(self) -> T.Self:  #183 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(atanh)  #183 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #183 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #183 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def component(name: str) -> T.Any:  #186 (line in Coconut source)
    """The lens of an element, of any vector that has one by that name."""  #187 (line in Coconut source)
    return _coconut_tail_call_of(lens)(lambda v: v._component(name), lambda v, x: v._with_component(name, x))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(component)  #186 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def components(like: T.Any, names: str) -> T.Any:  #191 (line in Coconut source)
    """The lens of several elements, as a vector of the type like, such as _xz."""  #192 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def _coconut_where_get_0(v: T.Any) -> T.Any:  #193 (line in Coconut source)
        return _coconut_tail_call_of(like._of)((v._component(name) for name in names))  #194 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_get_0, None, lambda: {"T": lambda: T})  #194 (line in Coconut source)


    def _coconut_where_put_0(v: T.Any, xs: T.Any) -> T.Any:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_lambda_0 = (lambda acc, _coconut_lambda_arg_1: ([(acc._with_component(name, x)) for [name, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #197 (line in Coconut source)
        else:  #197 (line in Coconut source)
            @_coconut_tco  #197 (line in Coconut source)
            @_coconut_match_params('2 acc, _coconut_match_arg_1')  #197 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
                _coconut_match_check_0 = False  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #197 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #197 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #197 (line in Coconut source)
                    acc = _coconut_sentinel  #197 (line in Coconut source)
                    name = _coconut_sentinel  #197 (line in Coconut source)
                    x = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_args[0]  #197 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #197 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #197 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_0[0]  #197 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[1]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_0 = True  #197 (line in Coconut source)
                if _coconut_match_check_0:  #197 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #197 (line in Coconut source)
                    name = _coconut_match_set_name_name  #197 (line in Coconut source)
                    x = _coconut_match_set_name_x  #197 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #197 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reduce((def (acc, (name, x)) => acc._with_component(name, x)), zip(names, xs._elements()), v)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)
                if _coconut_match_check_0 is False:  #197 (line in Coconut source)
                    raise _coconut_FunctionMatchError('reduce((def (acc, (name, x)) => acc._with_component(name, x)), zip(names, xs._elements()), v)', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
                return _coconut_tail_call_of(acc._with_component)(name, x)  #197 (line in Coconut source)

        return reduce((((lambda acc, _coconut_lambda_arg_1: ([(acc._with_component(name, x)) for [name, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(names, xs._elements()), v)  #197 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_put_0, None, lambda: {"T": lambda: T})  #196 (line in Coconut source)


    return _coconut_tail_call_of(lens)(_coconut_where_get_0, _coconut_where_put_0)  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #191 (line in Coconut source)


__all__ = ["E", "Vector", "component", "components"]  #200 (line in Coconut source)
