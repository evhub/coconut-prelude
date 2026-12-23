#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaf2915fc

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Algebra/Lattice/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Lattice (the lattices package): types whose values have a least
value above any two of them (their join) and a greatest one below them
(their meet).

    join({1, 2}, {2, 3}) == {1, 2, 3}
    meet({"x": {1, 2}, "y": {3}}, {"x": {2}}) == {"x": {2}}
    joins([Ordered(3), Ordered(5)]) == Ordered(5)

Haskell's (\\/) and (/\\) are Python's | and &, which sets and bools have
already, and so do the types in Algebra.Lattice's other modules: (|) is join
and (&) is meet for them (and for a type of your own, which is a lattice if
it has __or__ and __and__, and maybe __bottom__ and __top__). join and meet
also work on the types whose | means something else, or nothing: mappings,
tuples, functions, and Either, piece by piece, and All, Any, Endo, Identity,
Tagged, and Const. In a Heyting algebra (see Algebra.Heyting) there's also
implication.

bottom and top are placeholders (like mempty) that take the type of what
they're combined with. Numbers aren't a lattice in only one way, so wrap them
in Ordered (max and min) or Divisibility (lcm and gcd).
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #24 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #25 (line in Coconut source)
from collections.abc import Set as _Set  #25 (line in Coconut source)
from functools import reduce as _reduce  #26 (line in Coconut source)
from numbers import Number as _Number  #27 (line in Coconut source)

from prelude.base.classes import asTypeOf  #29 (line in Coconut source)
from prelude.base.classes import ByType  #29 (line in Coconut source)
from prelude.base.classes import Polymorphic  #29 (line in Coconut source)
from prelude.base.classes import _is_function  #29 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #29 (line in Coconut source)
from prelude.base.enum import enumFrom  #32 (line in Coconut source)
from prelude.base.enum import minBound  #32 (line in Coconut source)
from prelude.base.foldable import toList  #33 (line in Coconut source)
from prelude.base.instances import defines  #34 (line in Coconut source)
from prelude.base.instances import method  #34 (line in Coconut source)
from prelude.base.instances import noInstance  #34 (line in Coconut source)
from prelude.base.newtype import Newtype  #35 (line in Coconut source)
from prelude.base.types import Either  #36 (line in Coconut source)
from prelude.base.types import Left  #36 (line in Coconut source)
from prelude.base.types import Right  #36 (line in Coconut source)
from prelude.Algebra.PartialOrd import unsafeGfpFrom  #37 (line in Coconut source)
from prelude.Algebra.PartialOrd import unsafeLfpFrom  #37 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #38 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #39 (line in Coconut source)
from prelude.Data.Map import intersectionWith  #40 (line in Coconut source)
from prelude.Data.Map import unionWith  #40 (line in Coconut source)
from prelude.Data.Monoid import All  #41 (line in Coconut source)
from prelude.Data.Monoid import Any  #41 (line in Coconut source)
from prelude.Data.Monoid import Endo  #41 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #42 (line in Coconut source)
from prelude.util import deriving  #43 (line in Coconut source)


#: the wrappers that are lattices in the same way as what's in them
_transparent: (_coconut.typing.Tuple[type, ...]) = (All, Any, Endo, Identity, Tagged, Const)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


def _is_transparent(x: T.Any) -> bool:  #50 (line in Coconut source)
    return (isinstance)(x, _transparent)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_transparent)  #50 (line in Coconut source)


def _has_operator(x: T.Any, name: str) -> bool:  #53 (line in Coconut source)
    """Whether that's join or meet for x (which it isn't for a number or a type)."""  #54 (line in Coconut source)
    return (defines)(x, name) and not (isinstance)(x, type) and ((isinstance)(x, bool) or not (isinstance)(x, _Number))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_operator)  #53 (line in Coconut source)


def _is_kind(example: T.Any, kind: type) -> bool:  #58 (line in Coconut source)
    """Whether example is a value of a type, or the type itself."""  #59 (line in Coconut source)
    return issubclass(example, kind) if (isinstance)(example, type) else (isinstance)(example, kind)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #58 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def _universe(example: T.Any) -> frozenset[T.Any]:  #63 (line in Coconut source)
        """Every value of an example's type."""  #63 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('1 example', {"example": 'T.Any', "return": 'frozenset[T.Any]'})  #64 (line in Coconut source)
    def _universe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """Every value of an example's type."""  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #63 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #67 (line in Coconut source)
                x = _coconut_sentinel  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)
                if (isinstance)(x, int) and not (isinstance)(x, bool):  #67 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Finite", x)  #67 (line in Coconut source)
                else:  #67 (line in Coconut source)
                    _coconut_match_check_0 = False  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                x = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return frozenset(enumFrom(minBound(x)))  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _universe:', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def join(x: T.Any, y: T.Any) -> T.Any:  #71 (line in Coconut source)
        """
    (\\/) :: Lattice a => a -> a -> a
    -- the least value that's greater than (or the same as) both
    """  #71 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #75 (line in Coconut source)
    def join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    (\\/) :: Lattice a => a -> a -> a
    -- the least value that's greater than (or the same as) both
    """  #71 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #71 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
                y = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #77 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Polymorphic):  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #77 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #77 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                y = _coconut_match_set_name_y  #77 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #77 (line in Coconut source)
                    "join", lambda example: join((asTypeOf)(x, example), (asTypeOf)(y, example)))  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #80 (line in Coconut source)
                x = _coconut_sentinel  #80 (line in Coconut source)
                y = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #80 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)
                y = _coconut_match_set_name_y  #80 (line in Coconut source)
                if x is bottom:  #80 (line in Coconut source)

                    return y  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_match_check_1 = False  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #81 (line in Coconut source)
                x = _coconut_sentinel  #81 (line in Coconut source)
                y = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #81 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_7  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                y = _coconut_match_set_name_y  #81 (line in Coconut source)
                if y is bottom:  #81 (line in Coconut source)

                    return x  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    _coconut_match_check_1 = False  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #82 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #82 (line in Coconut source)
                x = _coconut_sentinel  #82 (line in Coconut source)
                y = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #82 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Polymorphic):  #82 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #82 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_9  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                y = _coconut_match_set_name_y  #82 (line in Coconut source)

                return _coconut_tail_call_of(join)((asTypeOf)(x, y), y)  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #83 (line in Coconut source)
                x = _coconut_sentinel  #83 (line in Coconut source)
                y = _coconut_sentinel  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #83 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Polymorphic):  #83 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_11  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)
                y = _coconut_match_set_name_y  #83 (line in Coconut source)

                return _coconut_tail_call_of(join)(x, (asTypeOf)(y, x))  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #84 (line in Coconut source)
                x = _coconut_sentinel  #84 (line in Coconut source)
                y = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #84 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, _Mapping):  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #84 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)
                y = _coconut_match_set_name_y  #84 (line in Coconut source)

                return _coconut_tail_call_of(unionWith)(join, x, y)  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #85 (line in Coconut source)
                x = _coconut_sentinel  #85 (line in Coconut source)
                y = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #85 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_14):  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #85 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                y = _coconut_match_set_name_y  #85 (line in Coconut source)

                return tuple(map(join, x, y))  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #86 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #86 (line in Coconut source)
                x = _coconut_sentinel  #86 (line in Coconut source)
                y = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 2:  #86 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #86 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, Right)) and (_coconut.isinstance(_coconut_match_temp_17, Right)):  #86 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Right, 'Right', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_19[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
                y = _coconut_match_set_name_y  #86 (line in Coconut source)

                return _coconut_tail_call_of(Right)(join(x, y))  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #87 (line in Coconut source)
                x = _coconut_sentinel  #87 (line in Coconut source)
                y = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #87 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, Left)) and (_coconut.isinstance(_coconut_match_temp_21, Left)):  #87 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Left, 'Left', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Left, 'Left', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)

                return _coconut_tail_call_of(Left)(join(x, y))  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #88 (line in Coconut source)
                x = _coconut_sentinel  #88 (line in Coconut source)
                y = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #88 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Either):  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #88 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_25  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                return x if (isinstance)(x, Right) else y  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #89 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #89 (line in Coconut source)
                x = _coconut_sentinel  #89 (line in Coconut source)
                y = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #89 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_26):  #89 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #89 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_27  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)
                y = _coconut_match_set_name_y  #89 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(join(x.unwrap(), y.unwrap()))  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #90 (line in Coconut source)
                x = _coconut_sentinel  #90 (line in Coconut source)
                y = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #90 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_29  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                y = _coconut_match_set_name_y  #90 (line in Coconut source)
                if _has_operator(x, "__or__"):  #90 (line in Coconut source)

                    return x | y  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_1 = False  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #91 (line in Coconut source)
                x = _coconut_sentinel  #91 (line in Coconut source)
                y = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #91 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_30):  #91 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #91 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_31  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                y = _coconut_match_set_name_y  #91 (line in Coconut source)

                return lambda z: join(x(z), y(z))  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
                x = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Lattice", x)  #92 (line in Coconut source)



        if _coconut_match_check_1 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def join:', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def meet(x: T.Any, y: T.Any) -> T.Any:  #95 (line in Coconut source)
        """
    (/\\) :: Lattice a => a -> a -> a
    -- the greatest value that's less than (or the same as) both
    """  #95 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #99 (line in Coconut source)
    def meet(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """
    (/\\) :: Lattice a => a -> a -> a
    -- the greatest value that's less than (or the same as) both
    """  #95 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #95 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #95 (line in Coconut source)
        if not _coconut_match_check_2:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #101 (line in Coconut source)
                x = _coconut_sentinel  #101 (line in Coconut source)
                y = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #101 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, Polymorphic):  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #101 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, Polymorphic):  #101 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_33  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_2 = True  #101 (line in Coconut source)
            if _coconut_match_check_2:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)
                y = _coconut_match_set_name_y  #101 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #101 (line in Coconut source)
                    "meet", lambda example: meet((asTypeOf)(x, example), (asTypeOf)(y, example)))  #102 (line in Coconut source)

        if not _coconut_match_check_2:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #104 (line in Coconut source)
                x = _coconut_sentinel  #104 (line in Coconut source)
                y = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #104 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34  #104 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_35  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)
                y = _coconut_match_set_name_y  #104 (line in Coconut source)
                if x is top:  #104 (line in Coconut source)

                    return y  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_2 = False  #104 (line in Coconut source)

        if not _coconut_match_check_2:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #105 (line in Coconut source)
                x = _coconut_sentinel  #105 (line in Coconut source)
                y = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #105 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_37  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                x = _coconut_match_set_name_x  #105 (line in Coconut source)
                y = _coconut_match_set_name_y  #105 (line in Coconut source)
                if y is top:  #105 (line in Coconut source)

                    return x  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_2 = False  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #106 (line in Coconut source)
                x = _coconut_sentinel  #106 (line in Coconut source)
                y = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, Polymorphic):  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #106 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_39  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)
                y = _coconut_match_set_name_y  #106 (line in Coconut source)

                return _coconut_tail_call_of(meet)((asTypeOf)(x, y), y)  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #107 (line in Coconut source)
                x = _coconut_sentinel  #107 (line in Coconut source)
                y = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, Polymorphic):  #107 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_41  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)
                y = _coconut_match_set_name_y  #107 (line in Coconut source)

                return _coconut_tail_call_of(meet)(x, (asTypeOf)(y, x))  #107 (line in Coconut source)

        if not _coconut_match_check_2:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #108 (line in Coconut source)
                x = _coconut_sentinel  #108 (line in Coconut source)
                y = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, _Mapping):  #108 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42  #108 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_43  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                y = _coconut_match_set_name_y  #108 (line in Coconut source)

                return _coconut_tail_call_of(intersectionWith)(meet, x, y)  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #109 (line in Coconut source)
                x = _coconut_sentinel  #109 (line in Coconut source)
                y = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #109 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_44):  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #109 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_45  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                y = _coconut_match_set_name_y  #109 (line in Coconut source)

                return tuple(map(meet, x, y))  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #110 (line in Coconut source)
                x = _coconut_sentinel  #110 (line in Coconut source)
                y = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #110 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_46, Right)) and (_coconut.isinstance(_coconut_match_temp_47, Right)):  #110 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Right, 'Right', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, Right, 'Right', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if (_coconut_match_temp_48 is not None) and (_coconut_match_temp_49 is not None):  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #110 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_49[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)
                y = _coconut_match_set_name_y  #110 (line in Coconut source)

                return _coconut_tail_call_of(Right)(meet(x, y))  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #111 (line in Coconut source)
                x = _coconut_sentinel  #111 (line in Coconut source)
                y = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #111 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_50, Left)) and (_coconut.isinstance(_coconut_match_temp_51, Left)):  #111 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #111 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_53[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)
                y = _coconut_match_set_name_y  #111 (line in Coconut source)

                return _coconut_tail_call_of(Left)(meet(x, y))  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #112 (line in Coconut source)
                x = _coconut_sentinel  #112 (line in Coconut source)
                y = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_54, Either):  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_54  #112 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_55  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)
                y = _coconut_match_set_name_y  #112 (line in Coconut source)

                return x if (isinstance)(x, Left) else y  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #113 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #113 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #113 (line in Coconut source)
                x = _coconut_sentinel  #113 (line in Coconut source)
                y = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #113 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_56):  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56  #113 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_57  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)
                y = _coconut_match_set_name_y  #113 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(meet(x.unwrap(), y.unwrap()))  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #114 (line in Coconut source)
                x = _coconut_sentinel  #114 (line in Coconut source)
                y = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #114 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_59  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_2 = True  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)
                y = _coconut_match_set_name_y  #114 (line in Coconut source)
                if _has_operator(x, "__and__"):  #114 (line in Coconut source)

                    return x & y  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_2 = False  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                x = _coconut_sentinel  #115 (line in Coconut source)
                y = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #115 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_60):  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #115 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_61  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                return lambda z: meet(x(z), y(z))  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #116 (line in Coconut source)
                x = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Lattice", x)  #116 (line in Coconut source)



        if _coconut_match_check_2 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def meet:', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def _bottom_at(example: T.Any) -> T.Any:  #119 (line in Coconut source)
        """bottom in the lattice that example is in."""  #119 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('1 example', {"example": 'T.Any', "return": 'T.Any'})  #120 (line in Coconut source)
    def _bottom_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """bottom in the lattice that example is in."""  #119 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #119 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_3:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
                x = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_62  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_3 = True  #122 (line in Coconut source)
            if _coconut_match_check_3:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                if (defines)(x, "__bottom__"):  #122 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__bottom__"))()  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_3 = False  #122 (line in Coconut source)

        if not _coconut_match_check_3:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #123 (line in Coconut source)
                x = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_3 = True  #123 (line in Coconut source)
            if _coconut_match_check_3:  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                if _is_kind(x, bool):  #123 (line in Coconut source)

                    return False  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_3 = False  #123 (line in Coconut source)

        if not _coconut_match_check_3:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                x = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_64  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                if _is_kind(x, _Set):  #124 (line in Coconut source)

                    return frozenset()  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_3 = False  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #125 (line in Coconut source)
                x = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_65  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                if _is_kind(x, _Mapping):  #125 (line in Coconut source)

                    return _coconut_frozendict()  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_3 = False  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #126 (line in Coconut source)
                x = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_66):  #126 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_66  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)

                return tuple(map(_bottom_at, x))  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #127 (line in Coconut source)
                x = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Left):  #127 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, Left, 'Left', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_68[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_bottom_at(x))  #127 (line in Coconut source)

        if not _coconut_match_check_3:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #128 (line in Coconut source)
                x = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_69  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_3 = True  #128 (line in Coconut source)
            if _coconut_match_check_3:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)
                if _is_kind(x, Either):  #128 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(bottom)  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_3 = False  #128 (line in Coconut source)

        if not _coconut_match_check_3:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
                x = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_70):  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_70  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_3 = True  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(_bottom_at(x.unwrap()))  #129 (line in Coconut source)

        if not _coconut_match_check_3:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                x = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_71):  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return const(bottom)  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                x = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_3 = True  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("BoundedJoinSemiLattice", x)  #131 (line in Coconut source)



        if _coconut_match_check_3 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bottom_at:', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def _top_at(example: T.Any) -> T.Any:  #134 (line in Coconut source)
        """top in the lattice that example is in."""  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('1 example', {"example": 'T.Any', "return": 'T.Any'})  #135 (line in Coconut source)
    def _top_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """top in the lattice that example is in."""  #134 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #134 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_4:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
                x = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_73  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_4 = True  #137 (line in Coconut source)
            if _coconut_match_check_4:  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)
                if (defines)(x, "__top__"):  #137 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__top__"))()  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_4 = False  #137 (line in Coconut source)

        if not _coconut_match_check_4:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #138 (line in Coconut source)
                x = _coconut_sentinel  #138 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_74  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_4 = True  #138 (line in Coconut source)
            if _coconut_match_check_4:  #138 (line in Coconut source)
                x = _coconut_match_set_name_x  #138 (line in Coconut source)
                if _is_kind(x, bool):  #138 (line in Coconut source)

                    return True  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    _coconut_match_check_4 = False  #138 (line in Coconut source)

        if not _coconut_match_check_4:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #139 (line in Coconut source)
                xs = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #139 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, _Set):  #139 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_75  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_4 = True  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #139 (line in Coconut source)
                if xs:  #139 (line in Coconut source)

                    return _coconut_tail_call_of(_universe)(next(iter(xs)))  #139 (line in Coconut source)
                else:  #139 (line in Coconut source)
                    _coconut_match_check_4 = False  #139 (line in Coconut source)

        if not _coconut_match_check_4:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #140 (line in Coconut source)
                x = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #140 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_76):  #140 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)

                return tuple(map(_top_at, x))  #140 (line in Coconut source)

        if not _coconut_match_check_4:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #141 (line in Coconut source)
                x = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Right):  #141 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, Right, 'Right', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_78[0]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_4 = True  #141 (line in Coconut source)
            if _coconut_match_check_4:  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_top_at(x))  #141 (line in Coconut source)

        if not _coconut_match_check_4:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #142 (line in Coconut source)
                x = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_79  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_4 = True  #142 (line in Coconut source)
            if _coconut_match_check_4:  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)
                if _is_kind(x, Either):  #142 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(top)  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_4 = False  #142 (line in Coconut source)

        if not _coconut_match_check_4:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #143 (line in Coconut source)
                x = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                if (_is_transparent)(_coconut_match_temp_80):  #143 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_4 = True  #143 (line in Coconut source)
            if _coconut_match_check_4:  #143 (line in Coconut source)
                x = _coconut_match_set_name_x  #143 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(_top_at(x.unwrap()))  #143 (line in Coconut source)

        if not _coconut_match_check_4:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
                x = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_81):  #144 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_4 = True  #144 (line in Coconut source)
            if _coconut_match_check_4:  #144 (line in Coconut source)
                x = _coconut_match_set_name_x  #144 (line in Coconut source)

                return const(top)  #144 (line in Coconut source)

        if not _coconut_match_check_4:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #145 (line in Coconut source)
                x = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_82  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_4 = True  #145 (line in Coconut source)
            if _coconut_match_check_4:  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("BoundedMeetSemiLattice", x)  #145 (line in Coconut source)


#: bottom :: BoundedJoinSemiLattice a => a
#: -- less than everything

        if _coconut_match_check_4 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _top_at:', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




bottom: T.Any = ByType("bottom", _bottom_at)  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: top :: BoundedMeetSemiLattice a => a
#: -- greater than everything (for a set, what has all of the values that its
#: --  elements' type has, if there's something in it to know the type from)
top: T.Any = ByType("top", _top_at)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


def fromBool(x: bool) -> T.Any:  #158 (line in Coconut source)
    """
    fromBool :: BoundedLattice a => Bool -> a
    """  #161 (line in Coconut source)
    return top if x else bottom  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromBool)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def joins(xs: T.Any) -> T.Any:  #165 (line in Coconut source)
    """
    joins :: (BoundedJoinSemiLattice a, Foldable f) => f a -> a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(join, toList(xs), bottom)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joins)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def meets(xs: T.Any) -> T.Any:  #172 (line in Coconut source)
    """
    meets :: (BoundedMeetSemiLattice a, Foldable f) => f a -> a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(meet, toList(xs), top)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meets)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def joins1(xs: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    joins1 :: (Lattice a, Foldable1 f) => f a -> a
    -- of at least one value
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(join, toList(xs))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joins1)  #179 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def meets1(xs: T.Any) -> T.Any:  #187 (line in Coconut source)
    """
    meets1 :: (Lattice a, Foldable1 f) => f a -> a
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_reduce)(meet, toList(xs))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meets1)  #187 (line in Coconut source)


def joinLeq(x: T.Any, y: T.Any) -> bool:  #194 (line in Coconut source)
    """
    joinLeq :: (Eq a, Lattice a) => a -> a -> Bool
    -- the partial order that goes with join
    """  #198 (line in Coconut source)
    return join(x, y) == y  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinLeq)  #194 (line in Coconut source)


def meetLeq(x: T.Any, y: T.Any) -> bool:  #202 (line in Coconut source)
    """
    meetLeq :: (Eq a, Lattice a) => a -> a -> Bool
    -- the partial order that goes with meet
    """  #206 (line in Coconut source)
    return meet(x, y) == x  #207 (line in Coconut source)


# Monoids:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meetLeq)  #202 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #213 (line in Coconut source)
if TYPE_CHECKING:  #213 (line in Coconut source)
    class _coconut_data_fields_Join(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #213 (line in Coconut source)
        __match_args__ = ('getJoin',)  #213 (line in Coconut source)
        def __new__(cls, getJoin: '_coconut_typevar_A_0'):  #213 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #213 (line in Coconut source)
        @_coconut.property  #213 (line in Coconut source)
        def getJoin(self) -> '_coconut_typevar_A_0':  #213 (line in Coconut source)
            raise _coconut.NotImplementedError()  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    class _coconut_data_fields_Join(_coconut.typing.NamedTuple("Join", [("getJoin", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #213 (line in Coconut source)
        __slots__ = ()  #213 (line in Coconut source)
class Join(_coconut_data_fields_Join[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #213 (line in Coconut source)
    """
    newtype Join a = Join {getJoin :: a}
    -- the Monoid of join
    """  #217 (line in Coconut source)

    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('getJoin',)  #213 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        getJoin: _coconut_typevar_A_0  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getJoin,) = _coconut.data_field_getters(1)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)

    def __mappend__(self, other: Join[_coconut_typevar_A_0]) -> Join[_coconut_typevar_A_0]:  #219 (line in Coconut source)
        return Join(join(self.getJoin, other.getJoin))  #219 (line in Coconut source)


    @staticmethod  #221 (line in Coconut source)
    def __mempty__() -> Join[T.Any]:  #222 (line in Coconut source)
        return Join(bottom)  #222 (line in Coconut source)


    @_coconut_tco  #224 (line in Coconut source)
    def __leq__(self, other: Join[_coconut_typevar_A_0]) -> bool:  #224 (line in Coconut source)
        return _coconut_tail_call_of(joinLeq)(self.getJoin, other.getJoin)  #224 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getJoin',))  #224 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #227 (line in Coconut source)
if TYPE_CHECKING:  #227 (line in Coconut source)
    class _coconut_data_fields_Meet(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #227 (line in Coconut source)
        __match_args__ = ('getMeet',)  #227 (line in Coconut source)
        def __new__(cls, getMeet: '_coconut_typevar_A_1'):  #227 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #227 (line in Coconut source)
        @_coconut.property  #227 (line in Coconut source)
        def getMeet(self) -> '_coconut_typevar_A_1':  #227 (line in Coconut source)
            raise _coconut.NotImplementedError()  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    class _coconut_data_fields_Meet(_coconut.typing.NamedTuple("Meet", [("getMeet", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #227 (line in Coconut source)
        __slots__ = ()  #227 (line in Coconut source)
class Meet(_coconut_data_fields_Meet[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #227 (line in Coconut source)
    """
    newtype Meet a = Meet {getMeet :: a}
    -- the Monoid of meet
    """  #231 (line in Coconut source)

    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('getMeet',)  #227 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        getMeet: _coconut_typevar_A_1  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMeet,) = _coconut.data_field_getters(1)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

    def __mappend__(self, other: Meet[_coconut_typevar_A_1]) -> Meet[_coconut_typevar_A_1]:  #233 (line in Coconut source)
        return Meet(meet(self.getMeet, other.getMeet))  #233 (line in Coconut source)


    @staticmethod  #235 (line in Coconut source)
    def __mempty__() -> Meet[T.Any]:  #236 (line in Coconut source)
        return Meet(top)  #236 (line in Coconut source)


    @_coconut_tco  #238 (line in Coconut source)
    def __leq__(self, other: Meet[_coconut_typevar_A_1]) -> bool:  #238 (line in Coconut source)
        return _coconut_tail_call_of(meetLeq)(self.getMeet, other.getMeet)  #238 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMeet',))  #238 (line in Coconut source)

deriving("Read")(Join, Meet)  #241 (line in Coconut source)

getJoin = ((lambda _coconut_obj: _coconut_obj.getJoin) if TYPE_CHECKING else _coconut.operator.attrgetter("getJoin"))  #243 (line in Coconut source)
getMeet = ((lambda _coconut_obj: _coconut_obj.getMeet) if TYPE_CHECKING else _coconut.operator.attrgetter("getMeet"))  #244 (line in Coconut source)


# Fixed points:


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def lfpFrom(start: _coconut_typevar_A_2, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #250 (line in Coconut source)
    """
    lfpFrom :: (Eq a, BoundedJoinSemiLattice a) => a -> (a -> a) -> a
    -- applies a function until it adds nothing to what there is
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(unsafeLfpFrom)(start, lambda x: join(func(x), x))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lfpFrom)  #250 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def lfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #258 (line in Coconut source)
    """
    lfp :: (Eq a, BoundedJoinSemiLattice a) => (a -> a) -> a
    -- from the bottom of a type (or of the type of a value)
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(lfpFrom)((asTypeOf)(bottom, like), func)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lfp)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def unsafeLfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #266 (line in Coconut source)
    """
    unsafeLfp :: (Eq a, BoundedJoinSemiLattice a) => (a -> a) -> a
    -- lfp, for a function that only makes values greater
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(unsafeLfpFrom)((asTypeOf)(bottom, like), func)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeLfp)  #266 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def gfpFrom(start: _coconut_typevar_A_3, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #274 (line in Coconut source)
    """gfpFrom :: (Eq a, BoundedMeetSemiLattice a) => a -> (a -> a) -> a"""  #275 (line in Coconut source)
    return _coconut_tail_call_of(unsafeGfpFrom)(start, lambda x: meet(func(x), x))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfpFrom)  #274 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def gfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #279 (line in Coconut source)
    """gfp :: (Eq a, BoundedMeetSemiLattice a) => (a -> a) -> a"""  #280 (line in Coconut source)
    return _coconut_tail_call_of(gfpFrom)((asTypeOf)(top, like), func)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfp)  #279 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def unsafeGfp(like: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #284 (line in Coconut source)
    """unsafeGfp :: (Eq a, BoundedMeetSemiLattice a) => (a -> a) -> a"""  #285 (line in Coconut source)
    return _coconut_tail_call_of(unsafeGfpFrom)((asTypeOf)(top, like), func)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeGfp)  #284 (line in Coconut source)


__all__ = [  #289 (line in Coconut source)
    "bottom",  #290 (line in Coconut source)
    "join",  #291 (line in Coconut source)
    "meet",  #292 (line in Coconut source)
    "top",  #293 (line in Coconut source)
    "fromBool",  #294 (line in Coconut source)
    "joins",  #295 (line in Coconut source)
    "meets",  #296 (line in Coconut source)
    "joins1",  #297 (line in Coconut source)
    "meets1",  #298 (line in Coconut source)
    "joinLeq",  #299 (line in Coconut source)
    "meetLeq",  #300 (line in Coconut source)
    "Join",  #301 (line in Coconut source)
    "Meet",  #302 (line in Coconut source)
    "getJoin",  #303 (line in Coconut source)
    "getMeet",  #304 (line in Coconut source)
    "lfpFrom",  #305 (line in Coconut source)
    "lfp",  #306 (line in Coconut source)
    "unsafeLfp",  #307 (line in Coconut source)
    "gfpFrom",  #308 (line in Coconut source)
    "gfp",  #309 (line in Coconut source)
    "unsafeGfp"]  #310 (line in Coconut source)
