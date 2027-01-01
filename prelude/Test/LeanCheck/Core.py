#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x95c21ee1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/LeanCheck/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.Core: every value of a type, in tiers, and properties checked
for the first of them.

A tier holds the values of one size. Haskell's tiers are a list of lists,
[[a]]; here they're a Tiered[A], whose tiers are found when they're asked for
and then kept, since those of a recursive type are made from each other. It
iterates over its tiers, each of which is a list, and wherever one is expected
a list of lists will do:

    asTiers([[False, True]]) >< tiers(int)

Haskell's \\\\/, which joins tiers, is |, and its \\\\\\\\//, which takes turns
with the values in them, is alternate. A Tiered is also a Monad, whose bind is
concatMapT.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
import builtins as _builtins  #19 (line in Coconut source)
import collections.abc as _abc  #20 (line in Coconut source)
import math as _math  #21 (line in Coconut source)
import weakref as _weakref  #22 (line in Coconut source)
from fractions import Fraction as _Fraction  #23 (line in Coconut source)

from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import Monadic  #25 (line in Coconut source)
from prelude.base.instances import defines  #26 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)
from prelude.base.io import IO  #27 (line in Coconut source)
from prelude.base.io import unIO  #27 (line in Coconut source)
from prelude.base.show import showsPrec  #28 (line in Coconut source)
from prelude.base.types import Either  #29 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Left  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)
from prelude.base.types import seq  #29 (line in Coconut source)
from prelude.Data.Int import FixedInt  #30 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #31 (line in Coconut source)
from prelude.Test.QuickCheck import _param_types  #32 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Char  #33 (line in Coconut source)
from prelude.Test.SmallCheck.Series import _signature  #33 (line in Coconut source)
from prelude.typevars import Ta  #34 (line in Coconut source)
from prelude.typevars import Tb  #34 (line in Coconut source)
from prelude.typevars import TypeForm  #34 (line in Coconut source)
from prelude.util import _union_variants  #35 (line in Coconut source)
from prelude.util import field_types  #35 (line in Coconut source)
from prelude.util import type_parts  #35 (line in Coconut source)




# Tiers:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #101 (line in Coconut source)
class Tiered(Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
    """
    A list of tiers, [[a]] in Haskell: at(n) is the nth, or None if there
    aren't as many.
    """  #50 (line in Coconut source)

    def __init__(self, at: _coconut.typing.Callable[[int], _coconut.typing.Optional[_coconut.typing.Sequence[_coconut_typevar_A_0]]]) -> None:  #52 (line in Coconut source)
        self.at = at  # NOQA (setting a field)  #53 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut.typing.Sequence[_coconut_typevar_A_0]]:  #55 (line in Coconut source)
        return (T.cast(  #56 (line in Coconut source)
                T.Any,  #57 (line in Coconut source)
                (iter)((takewhile)(lambda tier: tier is not None, (map)(self.at, count())))))  #58 (line in Coconut source)


    def __getitem__(self, n: int) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #62 (line in Coconut source)
        tier = self.at(n)  #63 (line in Coconut source)
        if tier is None:  #64 (line in Coconut source)
            raise IndexError(f"there is no tier {n}")  #65 (line in Coconut source)
        return tier  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut_typevar_A_0]]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(_builtins.list)(self)  #68 (line in Coconut source)


    def __show__(self) -> str:  #70 (line in Coconut source)
        return repr(self)  #70 (line in Coconut source)


    def __repr__(self) -> str:  #72 (line in Coconut source)
        _coconut_where_tiers_0 = _builtins.list(_coconut_iter_getitem(iter(self), _coconut.slice(None, 4)))  #75 (line in Coconut source)

        return (f"<Tiered {[*_coconut_where_tiers_0,] if len(_coconut_where_tiers_0) < 4 else [*_coconut_where_tiers_0[:3], ...]}>")  #73 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __pure__(x: T.Any) -> Tiered:  #78 (line in Coconut source)
        return _coconut_tail_call_of(cons0)(x)  #78 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    def __empty__() -> Tiered:  #81 (line in Coconut source)
        return _nothing  #81 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    def __mempty__() -> Tiered:  #84 (line in Coconut source)
        return _nothing  #84 (line in Coconut source)


    @staticmethod  #86 (line in Coconut source)
    def __fail__(msg: str) -> Tiered:  #87 (line in Coconut source)
        return _nothing  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Tiered[_coconut_typevar_B_0]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(mapT)(func, self)  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Tiered[_coconut_typevar_B_1]]) -> Tiered[_coconut_typevar_B_1]:  #91 (line in Coconut source)
        return _coconut_tail_call_of(concatMapT)(func, self)  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __or__(self, other: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_2]]) -> Tiered[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #93 (line in Coconut source)
        _coconut_where_rest_0 = asTiers(other)  #95 (line in Coconut source)

        return _coconut_tail_call_of(tiersFrom)(lambda n: _joined(self.at(n), _coconut_where_rest_0.at(n)))  #94 (line in Coconut source)


    def __ror__(self, other: T.Any) -> Tiered[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #97 (line in Coconut source)
        return asTiers(other) | self  #97 (line in Coconut source)


    def __alt__(self, other: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_4]]) -> Tiered[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #99 (line in Coconut source)
        return self | other  #99 (line in Coconut source)


    def __mappend__(self, other: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_5]]) -> Tiered[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_5]]:  #101 (line in Coconut source)
        return self | other  #101 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #101 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #101 (line in Coconut source)

if TYPE_CHECKING:  #104 (line in Coconut source)
    def _joined(xs: T.Any, ys: T.Any) -> T.Any:  #104 (line in Coconut source)
        """Two tiers in one, either of which might be past the end."""  #104 (line in Coconut source)

        if xs is None:  #107 (line in Coconut source)
            return ys  #107 (line in Coconut source)
        if ys is None:  #108 (line in Coconut source)
            return xs  #108 (line in Coconut source)
        return [*xs, *ys]  #109 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #104 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """Two tiers in one, either of which might be past the end."""  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                if _coconut_match_args[0] is None:  #107 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #107 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_0  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #107 (line in Coconut source)

                return ys  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                if _coconut_match_args[1] is None:  #108 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #108 (line in Coconut source)

                return xs  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #109 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #109 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #109 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_2  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #109 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #109 (line in Coconut source)

                return [*xs, *ys]  #109 (line in Coconut source)



        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #112 (line in Coconut source)

def tiersFrom(at: _coconut.typing.Callable[[int], _coconut.typing.Optional[_coconut.typing.Sequence[_coconut_typevar_A_1]]]) -> Tiered[_coconut_typevar_A_1]:  #112 (line in Coconut source)
    """
    tiersFrom(at) has the tiers at(0), at(1), …, up to the first that's None.
    They're kept, so at can use earlier tiers of what it's in.
    """  #116 (line in Coconut source)
    return Tiered(memoize(at))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiersFrom)  #112 (line in Coconut source)


_nothing: Tiered[T.Any] = Tiered(lambda _: None)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def asTiers(xss: _coconut.typing.Union[_coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_2]], _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_2]]]) -> Tiered[_coconut_typevar_A_2]:  #123 (line in Coconut source)
    """
    asTiers(xss) is the tiers in a list of lists, which can go on forever.
    """  #126 (line in Coconut source)
    if (_coconut.isinstance)(xss, Tiered):  #129 (line in Coconut source)
        return T.cast(T.Any, xss)  #129 (line in Coconut source)
    return _coconut_tail_call_of(_nth_of)((fmap)(_builtins.list, T.cast(T.Any, xss)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTiers)  #123 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _nth_of(xs: _coconut.typing.Iterable[T.Any]) -> Tiered[T.Any]:  #134 (line in Coconut source)
    _coconut_where_kept_0 = reiterable(xs)  #137 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(  #134 (line in Coconut source)
        lambda n: ((lambda found: found[0] if found else None))((tuple)(_coconut_iter_getitem(_coconut_where_kept_0, _coconut.slice(n, n + 1)))))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nth_of)  #134 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def toTiers(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> Tiered[_coconut_typevar_A_3]:  #140 (line in Coconut source)
    """
    toTiers :: [a] -> [[a]]
    -- a tier for each value, of a list that can go on forever
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_nth_of)(([x,] for x in xs))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTiers)  #140 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #148 (line in Coconut source)

def flattenT(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_4]]) -> T.Iterator[_coconut_typevar_A_4]:  #148 (line in Coconut source)
    """
    flattenT :: [[a]] -> [a]
    -- concat: every value, from the first tier on
    """  #152 (line in Coconut source)
    return (  #153 (line in Coconut source)
        (iter)(  #156 (line in Coconut source)
        (flatten)(  #155 (line in Coconut source)
        asTiers(xss))))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenT)  #148 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def mapT(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_6], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_5]]) -> Tiered[_coconut_typevar_B_6]:  #160 (line in Coconut source)
    """
    mapT :: (a -> b) -> [[a]] -> [[b]]
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_each_tier)((lambda tier: [func(x) for x in tier]), xss)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapT)  #160 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def filterT(pred: _coconut.typing.Callable[[_coconut_typevar_A_6], bool], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_6]]) -> Tiered[_coconut_typevar_A_6]:  #167 (line in Coconut source)
    """
    filterT :: (a -> Bool) -> [[a]] -> [[a]]
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_each_tier)((lambda tier: [x for x in tier if pred(x)]), xss)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterT)  #167 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def suchThat(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_7]], pred: _coconut.typing.Callable[[_coconut_typevar_A_7], bool]) -> Tiered[_coconut_typevar_A_7]:  #174 (line in Coconut source)
    """
    suchThat :: [[a]] -> (a->Bool) -> [[a]]
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(filterT)(pred, xss)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #174 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def _each_tier(func: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_8]], _coconut.typing.Sequence[_coconut_typevar_B_7]], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_8]]) -> Tiered[_coconut_typevar_B_7]:  #181 (line in Coconut source)
    _coconut_where_found_0 = asTiers(xss)  #183 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: (None if (__coconut_none_coalesce_0__ := _coconut_where_found_0.at(n)) is None else (func)(__coconut_none_coalesce_0__)))  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_tier)  #181 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def concatT(xsss: T.Any) -> Tiered[T.Any]:  #186 (line in Coconut source)
    """
    concatT :: [[ [[a]] ]] -> [[a]]
    -- tiers of tiers as one, where weights add up
    """  #190 (line in Coconut source)
    _coconut_where_outer_0 = asTiers(xsss)  #196 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: (([] if  #191 (line in Coconut source)
        _coconut_where_outer_0.at(n) is not None else None) if  #195 (line in Coconut source)
        (__coconut_none_coalesce_1__ := _gathered(  #191 (line in Coconut source)
        (inner.at(n - i)  #192 (line in Coconut source)
        for i in range(n + 1)  #193 (line in Coconut source)
        for inner in map(asTiers, _coconut_where_outer_0.at(i) or ())))) is None else __coconut_none_coalesce_1__))  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatT)  #186 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def _gathered(found: _coconut.typing.Iterable[(_coconut.typing.Optional[_coconut.typing.Sequence[_coconut_typevar_A_9]])]) -> _coconut.typing.Optional[_coconut.typing.Sequence[_coconut_typevar_A_9]]:  #199 (line in Coconut source)
    """What's in all of the tiers that there are, or None if there aren't any."""  #200 (line in Coconut source)
    _coconut_where_there_0 = [tier for tier in found if tier is not None]  #202 (line in Coconut source)


    if _coconut_where_there_0:  #201 (line in Coconut source)
        return _coconut_tail_call_of(_builtins.list)(flatten(_coconut_where_there_0))  #201 (line in Coconut source)
    return None  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gathered)  #199 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def concatMapT(func: _coconut.typing.Callable[[_coconut_typevar_A_10], Tiered[_coconut_typevar_B_8]], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_10]]) -> Tiered[_coconut_typevar_B_8]:  #205 (line in Coconut source)
    """
    concatMapT :: (a -> [[b]]) -> [[a]] -> [[b]]
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(concatT)(mapT(func, xss))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMapT)  #205 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def delay(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_11]]) -> Tiered[_coconut_typevar_A_11]:  #212 (line in Coconut source)
    """
    delay :: [[a]] -> [[a]]
    -- everything one tier later
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(addWeight)(xss, 1)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #212 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def addWeight(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_12]], weight: int) -> Tiered[_coconut_typevar_A_12]:  #220 (line in Coconut source)
    """
    addWeight :: [[a]] -> Int -> [[a]]
    -- everything that many tiers later
    """  #224 (line in Coconut source)
    _coconut_where_later_0 = asTiers(xss)  #226 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: _coconut_where_later_0.at(n - weight) if n >= weight else [])  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addWeight)  #220 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def reset(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_13]]) -> Tiered[_coconut_typevar_A_13]:  #229 (line in Coconut source)
    """
    reset :: [[a]] -> [[a]]
    -- without the empty tiers at the start
    """  #233 (line in Coconut source)
    _coconut_where_found_1 = asTiers(xss)  #235 (line in Coconut source)
    _coconut_where_first_0 = memoize(lambda: next((n for n in count() if _coconut_where_found_1.at(n) != [])))  #236 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: _coconut_where_found_1.at(n + _coconut_where_first_0()))  #234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #229 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def ofWeight(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_14]], weight: int) -> Tiered[_coconut_typevar_A_14]:  #239 (line in Coconut source)
    """
    ofWeight :: [[a]] -> Int -> [[a]]
    -- starting at that tier, wherever it started before:
    --  tiers that say cons1(Ctor, tp) `ofWeight` 3 make Ctor rarer
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(addWeight)(reset(xss), weight)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ofWeight)  #239 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def alternate(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]], yss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_9]]) -> Tiered[_coconut.Union[_coconut_typevar_A_15, _coconut_typevar_B_9]]:  #248 (line in Coconut source)
    """
    (\\\\//) :: [[a]] -> [[a]] -> [[a]]
    -- as |, but taking turns with the values in each tier
    """  #252 (line in Coconut source)
    _coconut_where_first_1, _coconut_where_second_0 = asTiers(xss), asTiers(yss)  #254 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: _taking_turns(_coconut_where_first_1.at(n), _coconut_where_second_0.at(n)))  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternate)  #248 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def _taking_turns(xs: T.Any, ys: T.Any) -> T.Any:  #257 (line in Coconut source)

        if xs is None:  #259 (line in Coconut source)
            return ys  #259 (line in Coconut source)
        if ys is None:  #260 (line in Coconut source)
            return xs  #260 (line in Coconut source)
        return _builtins.list((_coconut_op_U2b_U7c)(xs, ys))  #261 (line in Coconut source)


else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #257 (line in Coconut source)
    def _taking_turns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #257 (line in Coconut source)
        if not _coconut_match_check_1:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                if _coconut_match_args[0] is None:  #259 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #259 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_3  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_1 = True  #259 (line in Coconut source)
            if _coconut_match_check_1:  #259 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #259 (line in Coconut source)

                return ys  #259 (line in Coconut source)

        if not _coconut_match_check_1:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #260 (line in Coconut source)
                if _coconut_match_args[1] is None:  #260 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_match_check_1:  #260 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #260 (line in Coconut source)

                return xs  #260 (line in Coconut source)

        if not _coconut_match_check_1:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #261 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #261 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #261 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_5  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_1 = True  #261 (line in Coconut source)
            if _coconut_match_check_1:  #261 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #261 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #261 (line in Coconut source)

                return _coconut_tail_call_of(_builtins.list)((_coconut_op_U2b_U7c)(xs, ys))  #261 (line in Coconut source)



        if _coconut_match_check_1 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _taking_turns', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)




def _coconut_op_U2b_U7c(xs: _coconut.typing.Iterable[Ta], ys: _coconut.typing.Iterable[Tb]) -> _coconut.typing.Iterable[(_coconut.typing.Union[Ta, Tb])]:  #264 (line in Coconut source)
    """
    (+|) :: [a] -> [a] -> [a]
    -- taking turns, until one runs out: [1, 2, 3] +| [0, 0] is 1, 0, 2, 0, 3
    """  #268 (line in Coconut source)
    return (  #269 (line in Coconut source)
        (filter)(lambda x: x is not _gone,  #272 (line in Coconut source)
        (flatten)(  #271 (line in Coconut source)
        zip_longest(xs, ys, fillvalue=  #270 (line in Coconut source)
        _gone))))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U7c)  #264 (line in Coconut source)


_gone: T.Any = object()  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def productWith(func: _coconut.typing.Callable[[_coconut_typevar_A_16, _coconut_typevar_B_10], _coconut_typevar_C_0], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_16]], yss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_10]]) -> Tiered[_coconut_typevar_C_0]:  #279 (line in Coconut source)
    """
    productWith :: (a->b->c) -> [[a]] -> [[b]] -> [[c]]
    -- func of every pair, whose weight is the sum of its two values'
    """  #283 (line in Coconut source)
    _coconut_where_firsts_0, _coconut_where_rights_0 = asTiers(xss), asTiers(yss)  #294 (line in Coconut source)
    # (the first tier that there isn't, for which there's nothing to do after rights' end)
    _coconut_where_after_0 = memoize(lambda: next((n for n in count() if _coconut_where_rights_0.at(n) is None)))  #296 (line in Coconut source)


    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            n = _coconut.typing.cast(_coconut.typing.Any, None)  #284 (line in Coconut source)
        else:  #284 (line in Coconut source)
            try: n = _coconut_lambda_locals_0['n'] if 'n' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #284 (line in Coconut source)
            except _coconut.NameError: pass  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(tier is not None) for [_coconut_wildcard, tier] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #287 (line in Coconut source)
        else:  #284 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #284 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
                if TYPE_CHECKING:  #284 (line in Coconut source)
                    _coconut_match_set_name_tier = _coconut.unmatched  #284 (line in Coconut source)
                    tier = _coconut.unmatched  #287 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #284 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, tier))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #284 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #284 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, tier))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
                _coconut_match_set_name_tier = _coconut_match_temp_6[1]  #284 (line in Coconut source)
                if _coconut_match_kwargs:  #284 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, tier))', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
                tier = _coconut_match_set_name_tier  #284 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #284 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, tier))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #284 (line in Coconut source)
                return tier is not None  #287 (line in Coconut source)

        return _coconut_lambda_0  #284 (line in Coconut source)
    return _coconut_tail_call_of(tiersFrom)(lambda n: _gathered(  #284 (line in Coconut source)
        (_pairs_with(func, ([] if lefts  #285 (line in Coconut source)
                is None else lefts),  #290 (line in Coconut source)
        _coconut_where_rights_0.at(n - i))  #285 (line in Coconut source)
        for i, lefts in takewhile(  #286 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(tier is not None) for [_coconut_wildcard, tier] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: n, ))))), (  #287 (line in Coconut source)
                (i, _coconut_where_firsts_0.at(i))  #289 (line in Coconut source)
                for i in range(n - _coconut_where_after_0() + 1 if _coconut_where_rights_0.at(n) is None else 0, n + 1))))))  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(productWith)  #279 (line in Coconut source)


if TYPE_CHECKING:  #299 (line in Coconut source)
    def _pairs_with(func: T.Any, xs: _coconut.typing.Sequence[T.Any], ys: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]) -> _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]:  #299 (line in Coconut source)

        if ys is None:  #301 (line in Coconut source)
            return None  #301 (line in Coconut source)
        return [func(x, y) for x in xs for y in ys]  #302 (line in Coconut source)


else:  #299 (line in Coconut source)
    @_coconut_match_params('0 func, xs, ys', {"func": 'T.Any', "xs": '_coconut.typing.Sequence[T.Any]', "ys": '_coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]', "return": '_coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]'})  #299 (line in Coconut source)
    def _pairs_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        if not _coconut_match_check_2:  #301 (line in Coconut source)
            if _coconut_match_args_len == 3:  #301 (line in Coconut source)
                if _coconut_match_args[2] is None:  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_2 = True  #301 (line in Coconut source)
            if _coconut_match_check_2:  #301 (line in Coconut source)

                return None  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #302 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #302 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #302 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_7  #302 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #302 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_9  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_2 = True  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)
                func = _coconut_match_set_name_func  #302 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #302 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #302 (line in Coconut source)

                return [func(x, y) for x in xs for y in ys]  #302 (line in Coconut source)



        if _coconut_match_check_2 is False:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pairs_with', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)




@_coconut_tco  #305 (line in Coconut source)
def _coconut_op_U3e_U3c(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[Ta]], yss: _coconut.typing.Iterable[_coconut.typing.Iterable[Tb]]) -> Tiered[(_coconut.typing.Tuple[Ta, Tb])]:  #305 (line in Coconut source)
    """
    (><) :: [[a]] -> [[b]] -> [[(a,b)]]
    -- every pair, whose weight is the sum of its two values'
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(productWith)((_coconut_comma_op), xss, yss)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c)  #305 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #313 (line in Coconut source)

def products(xsss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_17]]]) -> Tiered[_coconut.typing.Sequence[_coconut_typevar_A_17]]:  #313 (line in Coconut source)
    """
    products :: [ [[a]] ] -> [[ [a] ]]
    -- a value from each of them, in a list
    """  #317 (line in Coconut source)
    return reduce(  #318 (line in Coconut source)
        lambda rest, xss: productWith(lambda x, xs: [x, *xs], xss, rest),  #319 (line in Coconut source)
        (reversed)((tuple)(xsss)),  #320 (line in Coconut source)
        cons0([]))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(products)  #313 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #325 (line in Coconut source)

def listsOf(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_18]]) -> Tiered[_coconut.typing.Sequence[_coconut_typevar_A_18]]:  #325 (line in Coconut source)
    """
    listsOf :: [[a]] -> [[[a]]]
    -- all lists of the values: n of them weigh n more than they do
    """  #329 (line in Coconut source)
    _coconut_where_found_2: Tiered[T.Any] = tiersFrom(  #331 (line in Coconut source)
        lambda n: [[],] if n == 0 else _coconut_where_longer_0.at(n - 1))  #332 (line in Coconut source)
    _coconut_where_longer_0 = productWith(lambda x, xs: [x, *xs], xss, _coconut_where_found_2)  #334 (line in Coconut source)


    # Listable:


    return _coconut_where_found_2  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(listsOf)  #325 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    _Args = _coconut.TypeAliasType("_Args", '(_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])')  # type: _coconut.typing.TypeAlias  #340 (line in Coconut source)
else:  #340 (line in Coconut source)
    _Args = _coconut_type_alias('_Args', '(_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]])', _coconut.globals())  #340 (line in Coconut source)


#: the tiers of each type that are in use, which those of recursive types find themselves in
_known: T.MutableMapping[T.Any, T.Any] = _weakref.WeakValueDictionary()  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def tiers(tp: TypeForm[_coconut_typevar_A_19]=int) -> Tiered[_coconut_typevar_A_19]:  #346 (line in Coconut source)
    """
    tiers :: Listable a => [[a]]
    -- the values of a type: int, float, bool, str, Char, None, list[a],
    --  tuple[a, b], tuple[a, ...], dict[k, v], frozenset[a], A -> B,
    --  Optional and union types, a data type or union with annotated fields,
    --  a class with __minBound__ and __maxBound__, or any with __tiers__
    --  (T.Any gives ints)
    """  #354 (line in Coconut source)
    origin, args = type_parts(tp)  #355 (line in Coconut source)
    key = safe_call(_known.get, (origin, args))  #356 (line in Coconut source)
    if key.error is not None:  #357 (line in Coconut source)
        # (something in the type can't be hashed)
        return _coconut_tail_call_of(_tiers_as)(origin, args, tp)  #359 (line in Coconut source)
    if key.result is not None:  #360 (line in Coconut source)
        return Tiered(key.result)  #361 (line in Coconut source)
    at = memoize(lambda n: found().at(n))  #362 (line in Coconut source)
    found = memoize(lambda: asTiers(_tiers_as(origin, args, tp)))  #363 (line in Coconut source)
    _known[origin, args] = at  # NOQA (remembering it while it's used)  #364 (line in Coconut source)
    return Tiered(at)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tiers)  #346 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def list_(tp: TypeForm[_coconut_typevar_A_20]=int) -> T.Iterator[_coconut_typevar_A_20]:  #368 (line in Coconut source)
    """
    list :: Listable a => [a]
    -- the values of a type, smallest first
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(flattenT)(tiers(tp))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #368 (line in Coconut source)


def _without_end(func: _coconut.typing.Callable[[int], T.Any]) -> Tiered[T.Any]:  #376 (line in Coconut source)
    return Tiered(lambda n: [func(n),])  #376 (line in Coconut source)


#: 0, 1, -1, 2, -2, …
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_end)  #376 (line in Coconut source)


_ints = _without_end(lambda n: (n + 1) // 2 if n % 2 else -(n // 2))  #380 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _fusc(n: int) -> int:  #383 (line in Coconut source)
    """Stern's diatomic sequence, in which neighbors make each fraction once."""  #384 (line in Coconut source)
    return _coconut_tail_call_of(_fusc_from)(1, 0, n)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fusc)  #383 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def _fusc_from(a: int, b: int, n: int) -> int:  #388 (line in Coconut source)

        if n == 0:  #390 (line in Coconut source)
            return b  #390 (line in Coconut source)
        if n % 2 == 0:  #391 (line in Coconut source)
            return _fusc_from(a + b, b, n // 2)  #391 (line in Coconut source)
        return _fusc_from(a, a + b, n // 2)  #392 (line in Coconut source)


else:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    @_coconut_match_params('0 a, b, n', {"a": 'int', "b": 'int', "n": 'int', "return": 'int'})  #388 (line in Coconut source)
    def _fusc_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)

        while True:  #388 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #388 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #388 (line in Coconut source)
            if not _coconut_match_check_3:  #390 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("b" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                    if _coconut_match_args[2] == 0:  #390 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_args[1]  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_3 = True  #390 (line in Coconut source)
                if _coconut_match_check_3:  #390 (line in Coconut source)
                    b = _coconut_match_set_name_b  #390 (line in Coconut source)

                    return b  #390 (line in Coconut source)

            if not _coconut_match_check_3:  #391 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #391 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #391 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #391 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_10  #391 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_11  #391 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_3 = True  #391 (line in Coconut source)
                if _coconut_match_check_3:  #391 (line in Coconut source)
                    a = _coconut_match_set_name_a  #391 (line in Coconut source)
                    b = _coconut_match_set_name_b  #391 (line in Coconut source)
                    n = _coconut_match_set_name_n  #391 (line in Coconut source)
                    if n % 2 == 0:  #391 (line in Coconut source)

                        try:  #391 (line in Coconut source)
                            _coconut_tre_check_0 = _fusc_from is _coconut_recursive_func_0  #391 (line in Coconut source)
                        except _coconut.NameError:  #391 (line in Coconut source)
                            _coconut_tre_check_0 = False  #391 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #391 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (a + b, b, n // 2,), {}  #391 (line in Coconut source)
                            continue  #391 (line in Coconut source)
                        else:  #391 (line in Coconut source)
                            return _coconut_tail_call_of(_fusc_from)(a + b, b, n // 2)  #391 (line in Coconut source)

                    else:  #391 (line in Coconut source)
                        _coconut_match_check_3 = False  #391 (line in Coconut source)

            if not _coconut_match_check_3:  #392 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #392 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #392 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #392 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n")  #392 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_13  #392 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_14  #392 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_15  #392 (line in Coconut source)
                    if not _coconut_match_kwargs:  #392 (line in Coconut source)
                        _coconut_match_check_3 = True  #392 (line in Coconut source)
                if _coconut_match_check_3:  #392 (line in Coconut source)
                    a = _coconut_match_set_name_a  #392 (line in Coconut source)
                    b = _coconut_match_set_name_b  #392 (line in Coconut source)
                    n = _coconut_match_set_name_n  #392 (line in Coconut source)

                    try:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = _fusc_from is _coconut_recursive_func_0  #392 (line in Coconut source)
                    except _coconut.NameError:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = False  #392 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #392 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (a, a + b, n // 2,), {}  #392 (line in Coconut source)
                        continue  #392 (line in Coconut source)
                    else:  #392 (line in Coconut source)
                        return _coconut_tail_call_of(_fusc_from)(a, a + b, n // 2)  #392 (line in Coconut source)




            if _coconut_match_check_3 is False:  #388 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _fusc_from', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
            return None  #388 (line in Coconut source)

    _coconut_recursive_func_0 = _fusc_from  #388 (line in Coconut source)



@_coconut_tco  #395 (line in Coconut source)
def _ratio(n: int) -> _Fraction:  #395 (line in Coconut source)
    _coconut_where_k_0 = (n + 1) // 2  #399 (line in Coconut source)


    #: 0, 1, -1, 1/2, -1/2, 2, -2, 1/3, …
    if n == 0:  #396 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(0)  #396 (line in Coconut source)
    return _Fraction(_fusc(_coconut_where_k_0), _fusc(_coconut_where_k_0 + 1)) * (1 if n % 2 else -1)  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #395 (line in Coconut source)


tiersFractional: Tiered[_Fraction] = _without_end(_ratio)  #403 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #403 (line in Coconut source)


if TYPE_CHECKING:  #406 (line in Coconut source)
    def _float(n: int) -> float:  #406 (line in Coconut source)
        """The fractions, with the infinities after the first 2."""  #406 (line in Coconut source)

        if n == 6:  #409 (line in Coconut source)
            return _math.inf  #409 (line in Coconut source)
        if n == 7:  #410 (line in Coconut source)
            return -_math.inf  #410 (line in Coconut source)
        if n < 6:  #411 (line in Coconut source)
            return float(_ratio(n))  #411 (line in Coconut source)
        return float(_ratio(n - 2))  #412 (line in Coconut source)


else:  #406 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'float'})  #406 (line in Coconut source)
    def _float(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #406 (line in Coconut source)
        """The fractions, with the infinities after the first 2."""  #406 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #406 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #406 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #406 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #406 (line in Coconut source)
        if not _coconut_match_check_4:  #409 (line in Coconut source)
            if _coconut_match_args_len == 1:  #409 (line in Coconut source)
                if _coconut_match_args[0] == 6:  #409 (line in Coconut source)
                    if not _coconut_match_kwargs:  #409 (line in Coconut source)
                        _coconut_match_check_4 = True  #409 (line in Coconut source)
            if _coconut_match_check_4:  #409 (line in Coconut source)

                return _math.inf  #409 (line in Coconut source)

        if not _coconut_match_check_4:  #410 (line in Coconut source)
            if _coconut_match_args_len == 1:  #410 (line in Coconut source)
                if _coconut_match_args[0] == 7:  #410 (line in Coconut source)
                    if not _coconut_match_kwargs:  #410 (line in Coconut source)
                        _coconut_match_check_4 = True  #410 (line in Coconut source)
            if _coconut_match_check_4:  #410 (line in Coconut source)

                return -_math.inf  #410 (line in Coconut source)

        if not _coconut_match_check_4:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #411 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_16  #411 (line in Coconut source)
                if not _coconut_match_kwargs:  #411 (line in Coconut source)
                    _coconut_match_check_4 = True  #411 (line in Coconut source)
            if _coconut_match_check_4:  #411 (line in Coconut source)
                n = _coconut_match_set_name_n  #411 (line in Coconut source)
                if n < 6:  #411 (line in Coconut source)

                    return float(_ratio(n))  #411 (line in Coconut source)
                else:  #411 (line in Coconut source)
                    _coconut_match_check_4 = False  #411 (line in Coconut source)

        if not _coconut_match_check_4:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #412 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_17  #412 (line in Coconut source)
                if not _coconut_match_kwargs:  #412 (line in Coconut source)
                    _coconut_match_check_4 = True  #412 (line in Coconut source)
            if _coconut_match_check_4:  #412 (line in Coconut source)
                n = _coconut_match_set_name_n  #412 (line in Coconut source)

                return float(_ratio(n - 2))  #412 (line in Coconut source)



        if _coconut_match_check_4 is False:  #406 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _float', _coconut_match_args, _coconut_match_kwargs)  #406 (line in Coconut source)




tiersFloating: Tiered[float] = _without_end(_float)  #415 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #415 (line in Coconut source)


def _range(first: str, last: str) -> T.Iterator[str]:  #418 (line in Coconut source)
    """['a'..'z']"""  #419 (line in Coconut source)
    return iter(map(chr, range(ord(first), ord(last) + 1)))  #420 (line in Coconut source)


#: the letters, then the rest, a few kinds at a time
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #418 (line in Coconut source)


_CHARS: str = "".join(reduce(  #424 (line in Coconut source)
    lambda rest, letters: (_coconut_op_U2b_U7c)(letters, rest), [  #425 (line in Coconut source)
        *(_range(first, last) for first, last in ("{~", "[`", ":@")),  #427 (line in Coconut source)
        iter("\t"),  #428 (line in Coconut source)
        *(_range(first, last) for first, last in ("!/", "09", "AZ")),  #429 (line in Coconut source)
        iter(" \n"),  #430 (line in Coconut source)
        _range("a", "z")]))  #431 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #424 (line in Coconut source)


def listBounded(tp: T.Any) -> T.Iterator[T.Any]:  #436 (line in Coconut source)
    """
    listIntegral :: (Ord a, Num a) => [a]
    -- the ints of a type with bounds: 0, 1, -1, 2, -2, … while there are any
    """  #440 (line in Coconut source)
    return (iter)((_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #441 (line in Coconut source)
        (lambda: [tp(0),], lambda: ((_coconut_op_U2b_U7c)(  #442 (line in Coconut source)
            (tp(n) for n in range(1, int(tp.__maxBound__()) + 1)),  #443 (line in Coconut source)
            (tp(n) for n in range(-1, int(tp.__minBound__()) - 1, -1)))))))))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listBounded)  #436 (line in Coconut source)


def _mentions(tp: T.Any, owner: T.Any, seen: T.FrozenSet[T.Any]=_coconut.frozenset()) -> bool:  #449 (line in Coconut source)
    """Whether a value of tp can have an owner somewhere in it."""  #450 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #462 (line in Coconut source)
    _coconut_where_variants_0 = (  #463 (line in Coconut source)
        _union_variants(_coconut_where_origin_0) or ([_coconut_where_origin_0,] if (hasattr)(_coconut_where_origin_0, "_fields") else [])  #464 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_where_origin_0, type) else [])  #465 (line in Coconut source)
    _coconut_where_inside_0 = [  #467 (line in Coconut source)
        field  #468 (line in Coconut source)
        for cls in  #469 (line in Coconut source)
        _coconut_where_variants_0 for field in field_types(cls, _coconut_where_args_0, _coconut_where_origin_0).values()]  #470 (line in Coconut source)


    return (  #451 (line in Coconut source)
        _coconut_where_origin_0 is owner  #452 (line in Coconut source)
        or any(  #453 (line in Coconut source)
            (_mentions(arg, owner, seen)  #454 (line in Coconut source)
            for arg in  #455 (line in Coconut source)
            _coconut_where_args_0 if arg is not Ellipsis and not (isinstance)(arg, _builtins.list))) or  #456 (line in Coconut source)
        _coconut_where_origin_0 not in seen and any(  #458 (line in Coconut source)
            (_mentions(field, owner, seen | {_coconut_where_origin_0}) for field in _coconut_where_inside_0)))  #459 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentions)  #449 (line in Coconut source)


def _constructors(  #474 (line in Coconut source)
    variants: _coconut.typing.Iterable[T.Any],  #475 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #476 (line in Coconut source)
    owner: T.Any  #477 (line in Coconut source)
    ) -> Tiered:  #478 (line in Coconut source)
    """
    The values of each constructor, as deriveListable has them: if all of them have fields,
    those that don't lead back to the type start in the first tier.
    """  #482 (line in Coconut source)
    _coconut_where_fields_0 = [  #484 (line in Coconut source)
        (cls, (_builtins.list)(field_types(cls, args, owner).values()))  #485 (line in Coconut source)
        for cls in variants]  #486 (line in Coconut source)
    _coconut_where_plain_0 = any((not types for _, types in _coconut_where_fields_0))  #488 (line in Coconut source)
    _coconut_where_made_0 = [  #489 (line in Coconut source)
        cons(cls, *types)  #490 (line in Coconut source)
        if _coconut_where_plain_0 or any((_mentions(tp, owner) for tp in types))  #491 (line in Coconut source)
        else reset(cons(cls, *types))  #492 (line in Coconut source)
        for cls, types in _coconut_where_fields_0]  #493 (line in Coconut source)


    return reduce((_coconut.operator.or_), _coconut_where_made_0, _nothing)  #483 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors)  #474 (line in Coconut source)


if TYPE_CHECKING:  #497 (line in Coconut source)
    @_coconut_tco  #497 (line in Coconut source)
    def _tiers_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> T.Any:  #497 (line in Coconut source)
        """tiers, given tp's origin and args."""  #497 (line in Coconut source)

        _coconut_case_origin_0 = origin  #500 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__tiers__"):  #504 (line in Coconut source)
            return method(_coconut_case_origin_0, "__tiers__")(*args)  #505 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #506 (line in Coconut source)
        if _coconut_case_origin_1 is T.Any or _coconut_case_origin_1 is int:  #506 (line in Coconut source)
            return _ints  #506 (line in Coconut source)
        _coconut_case_item_0 = origin  #507 (line in Coconut source)
        if _coconut.bool():  #507 (line in Coconut source)
            return cons0(False) | cons0(True)  #507 (line in Coconut source)
        _coconut_case_item_1 = origin  #508 (line in Coconut source)
        if _coconut.bool():  #508 (line in Coconut source)
            return tiersFloating  #508 (line in Coconut source)
        _coconut_case_item_2 = origin  #509 (line in Coconut source)
        if _coconut.bool():  #509 (line in Coconut source)
            return tiersFractional  #509 (line in Coconut source)
        _coconut_case_item_3 = origin  #510 (line in Coconut source)
        if _coconut.bool():  #510 (line in Coconut source)
            return cons(complex, float, float)  #510 (line in Coconut source)
        _coconut_case_item_4 = origin  #511 (line in Coconut source)
        if _coconut.bool():  #511 (line in Coconut source)
            return toTiers(_CHARS)  #511 (line in Coconut source)
        _coconut_case_item_5 = origin  #512 (line in Coconut source)
        if _coconut.bool():  #512 (line in Coconut source)
            _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Char]  #512 (line in Coconut source)
            return mapT("".join, tiers(_coconut.Annotated['_coconut.typing.Sequence[Char]', _coconut_type_expr_0]))  #512 (line in Coconut source)
        _coconut_case_item_6 = origin  #513 (line in Coconut source)
        if _coconut.bool():  #513 (line in Coconut source)
            return mapT(bytes, listsOf(toTiers(range(256))))  #513 (line in Coconut source)
        _coconut_case_item_7 = origin  #514 (line in Coconut source)
        if _coconut.bool():  #514 (line in Coconut source)
            return _without_end(Natural)  #514 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #515 (line in Coconut source)
        _coconut_case_tp_0 = tp  #515 (line in Coconut source)
        if _coconut_case_origin_2 is type(None) or _coconut_case_tp_0 is None:  #515 (line in Coconut source)
            return cons0(None)  #515 (line in Coconut source)
        if _coconut.bool():  #516 (line in Coconut source)
            return _some_of(  #516 (line in Coconut source)
                [tiers(arg) for arg in args if arg is not type(None)], type(None) in args)  #517 (line in Coconut source)
        _coconut_case_item_8 = origin  #519 (line in Coconut source)
        if _coconut.bool():  #519 (line in Coconut source)
            return alternate(  #519 (line in Coconut source)
                *(mapT(ctor, tiers(tp)) for ctor, tp in zip((Left, Right), args or (int, int))))  #520 (line in Coconut source)
        if _coconut.bool():  #522 (line in Coconut source)
            return reduce((_coconut.operator.or_), map(cons0, args), _nothing)  #522 (line in Coconut source)
        _coconut_case_item_9 = origin  # type: ignore  #523 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  # type: ignore  #523 (line in Coconut source)
        _coconut_case_item_10 = args  # type: ignore  #523 (line in Coconut source)
        if _coconut.bool():  # type: ignore  #523 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  # type: ignore  #523 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  # type: ignore  #523 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[1]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #523 (line in Coconut source)
            elem_tp = _coconut_case_item_10[0]  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #523 (line in Coconut source)
            return mapT(tuple, listsOf(tiers(elem_tp)))  # type: ignore  #523 (line in Coconut source)
        _coconut_case_item_12 = origin  #524 (line in Coconut source)
        if _coconut.bool():  #524 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #524 (line in Coconut source)
            return mapT(tuple, products((tiers(arg) for arg in _coconut_case_args_0)))  #524 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_args_1 = _coconut_sentinel  #525 (line in Coconut source)
        if _coconut_case_origin_3 in (_builtins.list, _abc.Sequence, _abc.Iterable):  #525 (line in Coconut source)
            return listsOf(tiers(_coconut_case_args_1[0] if _coconut_case_args_1 else int))  # type: ignore  #526 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_args_2 = _coconut_sentinel  #527 (line in Coconut source)
        if _coconut_case_origin_4 in (frozenset, set, _abc.Set):  #527 (line in Coconut source)
            return mapT(T.cast(T.Any, _coconut_case_origin_4 if _coconut_case_origin_4 in (frozenset, set) else frozenset), setsOf(tiers(_coconut_case_args_2[0] if _coconut_case_args_2 else int)))  # type: ignore  #528 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_3 = _coconut_sentinel  #532 (line in Coconut source)
        if _coconut_case_origin_5 in (dict, _abc.Mapping):  #532 (line in Coconut source)
            _coconut_where_key_0, _coconut_where_value_0 = _coconut_case_args_3 if _coconut_case_args_3 else (int, int)  #534 (line in Coconut source)
            return mapT(dict, maps(tiers(_coconut_where_key_0), tiers(_coconut_where_value_0)))  #533 (line in Coconut source)

        if _coconut.bool():  #535 (line in Coconut source)
            _coconut_case_args_4 = _coconut_sentinel  #535 (line in Coconut source)
            from prelude.Test.LeanCheck.Function import functions  #536 (line in Coconut source)
            return functions(*_signature(_coconut_case_args_4))  #537 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_5 = _coconut_sentinel  #538 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_6, type) and _union_variants(_coconut_case_origin_6):  #538 (line in Coconut source)
            return _constructors(_union_variants(_coconut_case_origin_6), _coconut_case_args_5, _coconut_case_origin_6)  #539 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #540 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_7, type) and issubclass(_coconut_case_origin_7, FixedInt):  #540 (line in Coconut source)
            return toTiers(listBounded(_coconut_case_origin_7))  #541 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_6 = _coconut_sentinel  #542 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields"):  #546 (line in Coconut source)
            return _constructors([_coconut_case_origin_8,], _coconut_case_args_6, _coconut_case_origin_8)  #547 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #548 (line in Coconut source)
        if (defines)(_coconut_case_origin_9, "__minBound__") and (defines)(_coconut_case_origin_9, "__maxBound__"):  #552 (line in Coconut source)
            from prelude.base.enum import enumFrom  #554 (line in Coconut source)
            from prelude.base.enum import minBound  #554 (line in Coconut source)
            return toTiers(enumFrom(minBound(_coconut_case_origin_9)))  #555 (line in Coconut source)
        raise TypeError("no Listable instance for " + repr(tp))  #557 (line in Coconut source)


else:  #497 (line in Coconut source)
    @_coconut_tco  #497 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'T.Any'})  #497 (line in Coconut source)
    def _tiers_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #497 (line in Coconut source)
        """tiers, given tp's origin and args."""  #497 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #497 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #497 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #497 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #497 (line in Coconut source)
        if not _coconut_match_check_5:  #500 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #500 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #500 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #500 (line in Coconut source)
                if not _coconut_match_kwargs:  #500 (line in Coconut source)
                    _coconut_match_check_5 = True  #500 (line in Coconut source)
            if _coconut_match_check_5:  #500 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #500 (line in Coconut source)
                args = _coconut_match_set_name_args  #500 (line in Coconut source)
                if (defines)(origin, "__tiers__"):  #504 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__tiers__"))(*args)  #505 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    _coconut_match_check_5 = False  #500 (line in Coconut source)

        if not _coconut_match_check_5:  #506 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #506 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #506 (line in Coconut source)
                if not _coconut_match_kwargs:  #506 (line in Coconut source)
                    _coconut_match_check_5 = True  #506 (line in Coconut source)
            if _coconut_match_check_5:  #506 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #506 (line in Coconut source)
                if origin is T.Any or origin is int:  #506 (line in Coconut source)

                    return _ints  #506 (line in Coconut source)
                else:  #506 (line in Coconut source)
                    _coconut_match_check_5 = False  #506 (line in Coconut source)

        if not _coconut_match_check_5:  #507 (line in Coconut source)
            if _coconut_match_args_len == 3:  #507 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #507 (line in Coconut source)
                    if not _coconut_match_kwargs:  #507 (line in Coconut source)
                        _coconut_match_check_5 = True  #507 (line in Coconut source)
            if _coconut_match_check_5:  #507 (line in Coconut source)

                return cons0(False) | cons0(True)  #507 (line in Coconut source)

        if not _coconut_match_check_5:  #508 (line in Coconut source)
            if _coconut_match_args_len == 3:  #508 (line in Coconut source)
                if _coconut_match_args[0] == float:  #508 (line in Coconut source)
                    if not _coconut_match_kwargs:  #508 (line in Coconut source)
                        _coconut_match_check_5 = True  #508 (line in Coconut source)
            if _coconut_match_check_5:  #508 (line in Coconut source)

                return tiersFloating  #508 (line in Coconut source)

        if not _coconut_match_check_5:  #509 (line in Coconut source)
            if _coconut_match_args_len == 3:  #509 (line in Coconut source)
                if _coconut_match_args[0] == _Fraction:  #509 (line in Coconut source)
                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                        _coconut_match_check_5 = True  #509 (line in Coconut source)
            if _coconut_match_check_5:  #509 (line in Coconut source)

                return tiersFractional  #509 (line in Coconut source)

        if not _coconut_match_check_5:  #510 (line in Coconut source)
            if _coconut_match_args_len == 3:  #510 (line in Coconut source)
                if _coconut_match_args[0] == complex:  #510 (line in Coconut source)
                    if not _coconut_match_kwargs:  #510 (line in Coconut source)
                        _coconut_match_check_5 = True  #510 (line in Coconut source)
            if _coconut_match_check_5:  #510 (line in Coconut source)

                return _coconut_tail_call_of(cons)(complex, float, float)  #510 (line in Coconut source)

        if not _coconut_match_check_5:  #511 (line in Coconut source)
            if _coconut_match_args_len == 3:  #511 (line in Coconut source)
                if _coconut_match_args[0] == Char:  #511 (line in Coconut source)
                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                        _coconut_match_check_5 = True  #511 (line in Coconut source)
            if _coconut_match_check_5:  #511 (line in Coconut source)

                return _coconut_tail_call_of(toTiers)(_CHARS)  #511 (line in Coconut source)

        if not _coconut_match_check_5:  #512 (line in Coconut source)
            if _coconut_match_args_len == 3:  #512 (line in Coconut source)
                if _coconut_match_args[0] == str:  #512 (line in Coconut source)
                    if not _coconut_match_kwargs:  #512 (line in Coconut source)
                        _coconut_match_check_5 = True  #512 (line in Coconut source)
            if _coconut_match_check_5:  #512 (line in Coconut source)

                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Char]  #512 (line in Coconut source)
                return _coconut_tail_call_of(mapT)("".join, tiers(_coconut.Annotated['_coconut.typing.Sequence[Char]', _coconut_type_expr_0]))  #512 (line in Coconut source)

        if not _coconut_match_check_5:  #513 (line in Coconut source)
            if _coconut_match_args_len == 3:  #513 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #513 (line in Coconut source)
                    if not _coconut_match_kwargs:  #513 (line in Coconut source)
                        _coconut_match_check_5 = True  #513 (line in Coconut source)
            if _coconut_match_check_5:  #513 (line in Coconut source)

                return _coconut_tail_call_of(mapT)(bytes, listsOf(toTiers(range(256))))  #513 (line in Coconut source)

        if not _coconut_match_check_5:  #514 (line in Coconut source)
            if _coconut_match_args_len == 3:  #514 (line in Coconut source)
                if _coconut_match_args[0] == Natural:  #514 (line in Coconut source)
                    if not _coconut_match_kwargs:  #514 (line in Coconut source)
                        _coconut_match_check_5 = True  #514 (line in Coconut source)
            if _coconut_match_check_5:  #514 (line in Coconut source)

                return _coconut_tail_call_of(_without_end)(Natural)  #514 (line in Coconut source)

        if not _coconut_match_check_5:  #515 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #515 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #515 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #515 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_18  #515 (line in Coconut source)
                if not _coconut_match_kwargs:  #515 (line in Coconut source)
                    _coconut_match_check_5 = True  #515 (line in Coconut source)
            if _coconut_match_check_5:  #515 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #515 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #515 (line in Coconut source)
                if origin is type(None) or tp is None:  #515 (line in Coconut source)

                    return _coconut_tail_call_of(cons0)(None)  #515 (line in Coconut source)
                else:  #515 (line in Coconut source)
                    _coconut_match_check_5 = False  #515 (line in Coconut source)

        if not _coconut_match_check_5:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #516 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #516 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #516 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #516 (line in Coconut source)
                    if not _coconut_match_kwargs:  #516 (line in Coconut source)
                        _coconut_match_check_5 = True  #516 (line in Coconut source)
            if _coconut_match_check_5:  #516 (line in Coconut source)
                args = _coconut_match_set_name_args  #516 (line in Coconut source)

                return _coconut_tail_call_of(_some_of)(  #516 (line in Coconut source)
                    [tiers(arg) for arg in args if arg is not type(None)], type(None) in args)  #517 (line in Coconut source)

        if not _coconut_match_check_5:  #519 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #519 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #519 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #519 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #519 (line in Coconut source)
                    if not _coconut_match_kwargs:  #519 (line in Coconut source)
                        _coconut_match_check_5 = True  #519 (line in Coconut source)
            if _coconut_match_check_5:  #519 (line in Coconut source)
                args = _coconut_match_set_name_args  #519 (line in Coconut source)

                return _coconut_tail_call_of(alternate)(  #519 (line in Coconut source)
                    *(mapT(ctor, tiers(tp)) for ctor, tp in zip((Left, Right), args or (int, int))))  #520 (line in Coconut source)

        if not _coconut_match_check_5:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #522 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #522 (line in Coconut source)
                if _coconut_match_args[0] == T.Literal:  #522 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #522 (line in Coconut source)
                    if not _coconut_match_kwargs:  #522 (line in Coconut source)
                        _coconut_match_check_5 = True  #522 (line in Coconut source)
            if _coconut_match_check_5:  #522 (line in Coconut source)
                args = _coconut_match_set_name_args  #522 (line in Coconut source)

                return reduce((_coconut.operator.or_), map(cons0, args), _nothing)  #522 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #523 (line in Coconut source)
            if _coconut_match_args_len == 3:  # type: ignore  #523 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  # type: ignore  #523 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  # type: ignore  #523 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2) and (_coconut_match_temp_19[1] == Ellipsis):  # type: ignore  #523 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_19[0]  # type: ignore  #523 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #523 (line in Coconut source)
                            _coconut_match_check_5 = True  # type: ignore  #523 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #523 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  # type: ignore  #523 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  # type: ignore  #523 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem_tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #523 (line in Coconut source)

                return _coconut_tail_call_of(mapT)(tuple, listsOf(tiers(elem_tp)))  # type: ignore  #523 (line in Coconut source)

        if not _coconut_match_check_5:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #524 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #524 (line in Coconut source)
                    if not _coconut_match_kwargs:  #524 (line in Coconut source)
                        _coconut_match_check_5 = True  #524 (line in Coconut source)
            if _coconut_match_check_5:  #524 (line in Coconut source)
                args = _coconut_match_set_name_args  #524 (line in Coconut source)

                return _coconut_tail_call_of(mapT)(tuple, products((tiers(arg) for arg in args)))  #524 (line in Coconut source)

        if not _coconut_match_check_5:  #525 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #525 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #525 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #525 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #525 (line in Coconut source)
                if not _coconut_match_kwargs:  #525 (line in Coconut source)
                    _coconut_match_check_5 = True  #525 (line in Coconut source)
            if _coconut_match_check_5:  #525 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #525 (line in Coconut source)
                args = _coconut_match_set_name_args  #525 (line in Coconut source)
                if origin in (_builtins.list, _abc.Sequence, _abc.Iterable):  #525 (line in Coconut source)

                    return _coconut_tail_call_of(listsOf)(tiers(args[0] if args else int))  # type: ignore  #526 (line in Coconut source)
                else:  #525 (line in Coconut source)
                    _coconut_match_check_5 = False  #525 (line in Coconut source)

        if not _coconut_match_check_5:  #527 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #527 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #527 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #527 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #527 (line in Coconut source)
                if not _coconut_match_kwargs:  #527 (line in Coconut source)
                    _coconut_match_check_5 = True  #527 (line in Coconut source)
            if _coconut_match_check_5:  #527 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #527 (line in Coconut source)
                args = _coconut_match_set_name_args  #527 (line in Coconut source)
                if origin in (frozenset, set, _abc.Set):  #527 (line in Coconut source)

                    return _coconut_tail_call_of(mapT)(T.cast(T.Any, origin if origin in (frozenset, set) else frozenset), setsOf(tiers(args[0] if args else int)))  # type: ignore  #528 (line in Coconut source)
                else:  #527 (line in Coconut source)
                    _coconut_match_check_5 = False  #527 (line in Coconut source)

        if not _coconut_match_check_5:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #532 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #532 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #532 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #532 (line in Coconut source)
                if not _coconut_match_kwargs:  #532 (line in Coconut source)
                    _coconut_match_check_5 = True  #532 (line in Coconut source)
            if _coconut_match_check_5:  #532 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #532 (line in Coconut source)
                args = _coconut_match_set_name_args  #532 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #532 (line in Coconut source)

                    _coconut_where_key_0, _coconut_where_value_0 = args if args else (int, int)  #534 (line in Coconut source)
                    return _coconut_tail_call_of(mapT)(dict, maps(tiers(_coconut_where_key_0), tiers(_coconut_where_value_0)))  #533 (line in Coconut source)

                else:  #532 (line in Coconut source)
                    _coconut_match_check_5 = False  #532 (line in Coconut source)

        if not _coconut_match_check_5:  #535 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #535 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #535 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #535 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_5 = True  #535 (line in Coconut source)
            if _coconut_match_check_5:  #535 (line in Coconut source)
                args = _coconut_match_set_name_args  #535 (line in Coconut source)

                from prelude.Test.LeanCheck.Function import functions  #536 (line in Coconut source)
                return _coconut_tail_call_of(functions)(*_signature(args))  #537 (line in Coconut source)

        if not _coconut_match_check_5:  #538 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #538 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #538 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #538 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #538 (line in Coconut source)
                if not _coconut_match_kwargs:  #538 (line in Coconut source)
                    _coconut_match_check_5 = True  #538 (line in Coconut source)
            if _coconut_match_check_5:  #538 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #538 (line in Coconut source)
                args = _coconut_match_set_name_args  #538 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and _union_variants(origin):  #538 (line in Coconut source)

                    return _coconut_tail_call_of(_constructors)(_union_variants(origin), args, origin)  #539 (line in Coconut source)
                else:  #538 (line in Coconut source)
                    _coconut_match_check_5 = False  #538 (line in Coconut source)

        if not _coconut_match_check_5:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #540 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #540 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #540 (line in Coconut source)
                if not _coconut_match_kwargs:  #540 (line in Coconut source)
                    _coconut_match_check_5 = True  #540 (line in Coconut source)
            if _coconut_match_check_5:  #540 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #540 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and issubclass(origin, FixedInt):  #540 (line in Coconut source)

                    return _coconut_tail_call_of(toTiers)(listBounded(origin))  #541 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    _coconut_match_check_5 = False  #540 (line in Coconut source)

        if not _coconut_match_check_5:  #542 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #542 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #542 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #542 (line in Coconut source)
                if not _coconut_match_kwargs:  #542 (line in Coconut source)
                    _coconut_match_check_5 = True  #542 (line in Coconut source)
            if _coconut_match_check_5:  #542 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #542 (line in Coconut source)
                args = _coconut_match_set_name_args  #542 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #546 (line in Coconut source)

                    return _coconut_tail_call_of(_constructors)([origin,], args, origin)  #547 (line in Coconut source)
                else:  #546 (line in Coconut source)
                    _coconut_match_check_5 = False  #542 (line in Coconut source)

        if not _coconut_match_check_5:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #548 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #548 (line in Coconut source)
                if not _coconut_match_kwargs:  #548 (line in Coconut source)
                    _coconut_match_check_5 = True  #548 (line in Coconut source)
            if _coconut_match_check_5:  #548 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #548 (line in Coconut source)
                if (defines)(origin, "__minBound__") and (defines)(origin, "__maxBound__"):  #552 (line in Coconut source)

                    from prelude.base.enum import enumFrom  #554 (line in Coconut source)
                    from prelude.base.enum import minBound  #554 (line in Coconut source)
                    return _coconut_tail_call_of(toTiers)(enumFrom(minBound(origin)))  #555 (line in Coconut source)
                else:  #552 (line in Coconut source)
                    _coconut_match_check_5 = False  #548 (line in Coconut source)

        if not _coconut_match_check_5:  #556 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #556 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #556 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #556 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_20  #556 (line in Coconut source)
                if not _coconut_match_kwargs:  #556 (line in Coconut source)
                    _coconut_match_check_5 = True  #556 (line in Coconut source)
            if _coconut_match_check_5:  #556 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #556 (line in Coconut source)

                raise TypeError("no Listable instance for " + repr(tp))  #557 (line in Coconut source)



        if _coconut_match_check_5 is False:  #497 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tiers_as', _coconut_match_args, _coconut_match_kwargs)  #497 (line in Coconut source)




def _some_of(found: _coconut.typing.Sequence[Tiered], optional: bool) -> Tiered:  #560 (line in Coconut source)
    return (_nothing if not found and not optional  #561 (line in Coconut source)
        else cons0(None) | delay(reduce(alternate, found)) if optional  #562 (line in Coconut source)
        else reduce(alternate, found))  #563 (line in Coconut source)


# Constructors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_of)  #560 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def cons(func: _coconut.typing.Callable[..., T.Any], *types: T.Any) -> Tiered[T.Any]:  #570 (line in Coconut source)
    """
    cons(func, *types) is what func makes from values of the types, one tier
    later than they are, or in the first tier if there are no types. It's Haskell's cons1, cons2, …, which are the same
    function here, and need to be told the types.
    """  #575 (line in Coconut source)
    if types:  #578 (line in Coconut source)
        return _coconut_tail_call_of(delay)(mapT((lambda xs: func(*xs)), products((tiers(tp) for tp in types))))  #577 (line in Coconut source)
    return _coconut_tail_call_of(cons0)(func())  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #570 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #583 (line in Coconut source)

def cons0(x: _coconut_typevar_A_21) -> Tiered[_coconut_typevar_A_21]:  #583 (line in Coconut source)
    """
    cons0 :: a -> [[a]]
    -- one value, in the first tier
    """  #587 (line in Coconut source)
    return Tiered(lambda n: [x,] if n == 0 else None)  #588 (line in Coconut source)


#: cons1 :: Listable a => (a -> b) -> [[b]]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons0)  #583 (line in Coconut source)


cons1 = cons  #592 (line in Coconut source)
#: cons2 :: (Listable a, Listable b) => (a -> b -> c) -> [[c]]
cons2 = cons  #594 (line in Coconut source)
#: cons3 :: (Listable a, …) => (a -> b -> c -> d) -> [[d]]
cons3 = cons  #596 (line in Coconut source)
#: cons4 :: (Listable a, …) => (a -> b -> c -> d -> e) -> [[e]]
cons4 = cons  #598 (line in Coconut source)
#: cons5 :: (Listable a, …) => (a -> b -> c -> d -> e -> f) -> [[f]]
cons5 = cons  #600 (line in Coconut source)


# Choosing:


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #606 (line in Coconut source)

@_coconut_tco  #610 (line in Coconut source)
def normalizeT(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_22]]) -> Tiered[_coconut_typevar_A_22]:  #606 (line in Coconut source)
    """
    normalizeT :: [[a]] -> [[a]]
    -- without empty tiers at the end, if there are at most 12
    """  #610 (line in Coconut source)
    _coconut_where_found_3 = asTiers(xss)  #612 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: None if _ends(_coconut_where_found_3, n) else _coconut_where_found_3.at(n))  #611 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizeT)  #606 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def _ends(xss: Tiered, n: int) -> bool:  #615 (line in Coconut source)
    """Whether there are at most 12 tiers from n on, all empty."""  #616 (line in Coconut source)
    return _coconut_tail_call_of(((lambda rest: next(iter(rest), ()) is None)))(  #617 (line in Coconut source)
        (dropwhile)(_coconut_complex_partial(_coconut.operator.eq, {1: []}, 2, ()),  #620 (line in Coconut source)
        (map)(xss.at,  #619 (line in Coconut source)
        range(n, n + 13))))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #615 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def _from(xss: Tiered, tier: int, i: int) -> Tiered:  #625 (line in Coconut source)
    """What's left of some tiers from the ith value of one on."""  #626 (line in Coconut source)
    return _coconut_tail_call_of(tiersFrom)(lambda n: (  #627 (line in Coconut source)
        [] if n < tier and xss.at(n) is not None  #628 (line in Coconut source)
        else xss[n][i:] if n == tier  #629 (line in Coconut source)
        else xss.at(n)))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from)  #625 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def _but(xss: Tiered, tier: int, i: int) -> Tiered:  #634 (line in Coconut source)
    """Some tiers without the ith value of one."""  #635 (line in Coconut source)
    return _coconut_tail_call_of(tiersFrom)(lambda n: [*xss[n][:i], *xss[n][i + 1:]] if n == tier else xss.at(n))  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_but)  #634 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def _choosing(func: T.Any, rest: _coconut.typing.Callable[[Tiered, int, int], Tiered], xss: T.Any) -> Tiered:  #639 (line in Coconut source)
    """func of each value and what's left, which depends on where the value is."""  #640 (line in Coconut source)
    _coconut_where_found_4 = asTiers(xss)  #644 (line in Coconut source)


    return _coconut_tail_call_of(tiersFrom)(lambda n: (None if (__coconut_none_coalesce_2__ := _coconut_where_found_4.at(n)) is None else ((lambda tier: [  #641 (line in Coconut source)
        func(x, rest(_coconut_where_found_4, n, i)) for i, x in enumerate(tier)]))(__coconut_none_coalesce_2__)))  #642 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choosing)  #639 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #647 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #647 (line in Coconut source)

@_coconut_tco  #651 (line in Coconut source)
def choicesWith(func: _coconut.typing.Callable[[_coconut_typevar_A_23, Tiered[_coconut_typevar_A_23]], _coconut_typevar_B_11], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_23]]) -> Tiered[_coconut_typevar_B_11]:  #647 (line in Coconut source)
    """
    choicesWith :: (a -> [[a]] -> b) -> [[a]] -> [[b]]
    -- func of each value and the tiers without it
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(_choosing)(func, (lambda found, n, i: normalizeT(_but(found, n, i))), xss)  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choicesWith)  #647 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #655 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #655 (line in Coconut source)

@_coconut_tco  #659 (line in Coconut source)
def bagChoicesWith(func: _coconut.typing.Callable[[_coconut_typevar_A_24, Tiered[_coconut_typevar_A_24]], _coconut_typevar_B_12], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_24]]) -> Tiered[_coconut_typevar_B_12]:  #655 (line in Coconut source)
    """
    bagChoicesWith :: (a -> [[a]] -> b) -> [[a]] -> [[b]]
    -- func of each value and the tiers from it on
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of(_choosing)(func, _from, xss)  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bagChoicesWith)  #655 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #663 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #663 (line in Coconut source)

@_coconut_tco  #667 (line in Coconut source)
def setChoicesWith(func: _coconut.typing.Callable[[_coconut_typevar_A_25, Tiered[_coconut_typevar_A_25]], _coconut_typevar_B_13], xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_25]]) -> Tiered[_coconut_typevar_B_13]:  #663 (line in Coconut source)
    """
    setChoicesWith :: (a -> [[a]] -> b) -> [[a]] -> [[b]]
    -- func of each value and the tiers after it
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(_choosing)(func, (lambda found, n, i: normalizeT(_from(found, n, i + 1))), xss)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChoicesWith)  #663 (line in Coconut source)


def _chosen_lists(choosing: T.Any, xss: T.Any) -> Tiered[T.Any]:  #671 (line in Coconut source)
    """Lists whose next value is always from what's left after the one before."""  #672 (line in Coconut source)
    return cons0([]) | delay(concatT(choosing(  #673 (line in Coconut source)
        lambda x, rest: mapT((lambda xs: [x, *xs]), _chosen_lists(choosing, rest)), xss)))  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen_lists)  #671 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #678 (line in Coconut source)

@_coconut_tco  #682 (line in Coconut source)
def noDupListsOf(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_26]]) -> Tiered[_coconut.typing.Sequence[_coconut_typevar_A_26]]:  #678 (line in Coconut source)
    """
    noDupListsOf :: [[a]] -> [[[a]]]
    -- lists without repetitions
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(_chosen_lists)(choicesWith, xss)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noDupListsOf)  #678 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #686 (line in Coconut source)

@_coconut_tco  #690 (line in Coconut source)
def bagsOf(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_27]]) -> Tiered[_coconut.typing.Sequence[_coconut_typevar_A_27]]:  #686 (line in Coconut source)
    """
    bagsOf :: [[a]] -> [[[a]]]
    -- lists in the values' order, so that each bag is found once
    """  #690 (line in Coconut source)
    return _coconut_tail_call_of(_chosen_lists)(bagChoicesWith, xss)  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bagsOf)  #686 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #694 (line in Coconut source)

@_coconut_tco  #699 (line in Coconut source)
def setsOf(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_28]]) -> Tiered[_coconut.typing.Sequence[_coconut_typevar_A_28]]:  #694 (line in Coconut source)
    """
    setsOf :: [[a]] -> [[[a]]]
    -- lists in the values' order without repetitions, so that each set is
    --  found once
    """  #699 (line in Coconut source)
    return _coconut_tail_call_of(_chosen_lists)(setChoicesWith, xss)  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setsOf)  #694 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #703 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #703 (line in Coconut source)

@_coconut_tco  #707 (line in Coconut source)
def maps(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_29]], yss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_B_14]]) -> Tiered[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_29, _coconut_typevar_B_14])]]:  #703 (line in Coconut source)
    """
    maps :: [[a]] -> [[b]] -> [[[(a,b)]]]
    -- lists of pairs, whose first parts are setsOf(xss)
    """  #707 (line in Coconut source)
    return _coconut_tail_call_of(concatMapT)(  #708 (line in Coconut source)
        lambda keys: mapT((lambda values: [*zip(keys, values),]), products((yss for _ in keys))),  #709 (line in Coconut source)
        setsOf(xss))  #710 (line in Coconut source)


# Testable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maps)  #703 (line in Coconut source)


class Typed(_coconut.NamedTuple("Typed", [("prop", 'T.Any'), ("types", '_coconut.typing.Sequence[T.Any]')])):  #717 (line in Coconut source)
    """A property and the types of its arguments."""  #718 (line in Coconut source)

    __slots__ = ()  #717 (line in Coconut source)
    _coconut_is_data = True  #717 (line in Coconut source)
    __match_args__ = ('prop', 'types')  #717 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #717 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #717 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #717 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #717 (line in Coconut source)
    def __eq__(self, other):  #717 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #717 (line in Coconut source)
    def __hash__(self):  #717 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #717 (line in Coconut source)
    if not TYPE_CHECKING:  #717 (line in Coconut source)
        prop: T.Any  #717 (line in Coconut source)
        types: _coconut.typing.Sequence[T.Any]  #717 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #717 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #717 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #717 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #717 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #717 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prop, types,) = _coconut.data_field_getters(2)  #717 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #717 (line in Coconut source)

    @_coconut_tco  #720 (line in Coconut source)
    def __call__(self, *args: T.Any) -> T.Any:  #720 (line in Coconut source)
        return _coconut_tail_call_of(self.prop)(*args)  #720 (line in Coconut source)


    def __argumentTypes__(self) -> _coconut.typing.Sequence[T.Any]:  #722 (line in Coconut source)
        return [*self.types,  #723 (line in Coconut source)
            *[self.types[-1],] * (len(_arguments_of(self.prop)) - len(self.types))]  #724 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prop', 'types'))  #722 (line in Coconut source)

def typed(prop: T.Any, *types: T.Any) -> T.Any:  #728 (line in Coconut source)
    """
    typed(prop, *types) is a property whose arguments have these types, for a
    function without annotations, such as what Utils' isCommutative makes:
    check(typed(isAssociative((+)), str)). The last one is used for any
    arguments that are left. (In Haskell, Utils.TypeBinding has operators for
    it.)
    """  #735 (line in Coconut source)
    return Typed(prop, types)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed)  #728 (line in Coconut source)


@_coconut_tco  #739 (line in Coconut source)
def _arguments_of(func: T.Any) -> _coconut.typing.Sequence[T.Any]:  #739 (line in Coconut source)
    """The types of a function's arguments, which those that we make say themselves."""  #740 (line in Coconut source)
    if (defines)(func, "__argumentTypes__"):  #743 (line in Coconut source)
        return _coconut_tail_call_of(func.__argumentTypes__)()  #742 (line in Coconut source)
    return _coconut_tail_call_of(_param_types)(func)  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments_of)  #739 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def _tested(prop: T.Any) -> Tiered[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], _coconut.typing.Callable[[], T.Any]])]:  #748 (line in Coconut source)
    """
    The arguments that a property gets, and what runs it: later, since it might raise an error,
    which is a result of that test.
    """  #752 (line in Coconut source)
    _coconut_where_called_0: T.Any = () if (_coconut.isinstance)(prop, bool) or not callable(prop) else mapT(  #758 (line in Coconut source)
        (lambda args: (tuple(args), lambda: prop(*args))),  #759 (line in Coconut source)
        products((tiers(tp) for tp in _arguments_of(prop))))  #760 (line in Coconut source)
    _coconut_where_another_0 = not (_coconut.isinstance)(prop, bool) and _gives_function(_coconut_where_called_0)  #762 (line in Coconut source)


    if (_coconut.isinstance)(prop, bool) or not callable(prop):  #754 (line in Coconut source)
        return _coconut_tail_call_of(cons0)(((), lambda: prop))  #754 (line in Coconut source)
    if _coconut_where_another_0:  #755 (line in Coconut source)
        return _coconut_tail_call_of(concatMapT)(_more_arguments, _coconut_where_called_0)  #755 (line in Coconut source)
    return _coconut_where_called_0  #755 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tested)  #748 (line in Coconut source)


@_coconut_tco  #765 (line in Coconut source)
def _gives_function(called: T.Any) -> bool:  #765 (line in Coconut source)
    """Whether a property gives another one, which takes more arguments."""  #766 (line in Coconut source)
    _coconut_where_first_2 = next((safe_call(run) for _, run in flattenT(called)), None)  #773 (line in Coconut source)


    if not (  #769 (line in Coconut source)
        _coconut_where_first_2 is not None):  #768 (line in Coconut source)
        return False  #769 (line in Coconut source)
    if not (_coconut_where_first_2.error is None):  #769 (line in Coconut source)
        return False  #769 (line in Coconut source)
    if (_coconut.isinstance)(_coconut_where_first_2.result, bool):  #770 (line in Coconut source)
        return False  #770 (line in Coconut source)
    return _coconut_tail_call_of(callable)(_coconut_where_first_2.result)  #771 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives_function)  #765 (line in Coconut source)


if TYPE_CHECKING:  #776 (line in Coconut source)
    @_coconut_tco  #776 (line in Coconut source)
    def _more_arguments(test: T.Any) -> Tiered[T.Any]:  #776 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #776 (line in Coconut source)
            if _coconut.isinstance(test, _coconut.tuple) and _coconut.len(test) == 2:  #776 (line in Coconut source)
                pass  #776 (line in Coconut source)
            else:  #776 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(test, test if not _coconut.isinstance(test, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #776 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((test,)))  #778 (line in Coconut source)
        if _coconut.isinstance(test, _coconut.abc.Sequence) and not _coconut.isinstance(test, (_coconut.str, _coconut.bytes)) and _coconut.len(test) == 2:  #778 (line in Coconut source)
            args = test[0]  # pyright: ignore[reportGeneralTypeIssues]  #778 (line in Coconut source)
            run = test[1]  # pyright: ignore[reportGeneralTypeIssues]  #778 (line in Coconut source)
            if TYPE_CHECKING:  #778 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((*args, *more), rerun)) for [more, rerun] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #779 (line in Coconut source)
            else:  #778 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #778 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
                    if TYPE_CHECKING:  #778 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut.unmatched  #778 (line in Coconut source)
                        _coconut_match_set_name_rerun = _coconut.unmatched  #778 (line in Coconut source)
                        more = _coconut.unmatched  #779 (line in Coconut source)
                        rerun = _coconut.unmatched  #779 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #779 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #778 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #778 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((more, rerun))', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #778 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #778 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((more, rerun))', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_21[0]  #778 (line in Coconut source)
                    _coconut_match_set_name_rerun = _coconut_match_temp_21[1]  #778 (line in Coconut source)
                    if _coconut_match_kwargs:  #778 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((more, rerun))', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)
                    more = _coconut_match_set_name_more  #778 (line in Coconut source)
                    rerun = _coconut_match_set_name_rerun  #778 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #778 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((more, rerun))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #778 (line in Coconut source)
                    return ((*args, *more), rerun)  #779 (line in Coconut source)

            return mapT(  #778 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(((*args, *more), rerun)) for [more, rerun] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _tested(run()))  #779 (line in Coconut source)


        raise _coconut.NotImplementedError  #776 (line in Coconut source)
else:  #776 (line in Coconut source)
    @_coconut_tco  #776 (line in Coconut source)
    @_coconut_match_params('1 test', {"test": 'T.Any', "return": 'Tiered[T.Any]'})  #776 (line in Coconut source)
    def _more_arguments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #776 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #776 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #776 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #776 (line in Coconut source)
        if not _coconut_match_check_6:  #778 (line in Coconut source)
            if _coconut_match_args_len == 1:  #778 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #778 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 2):  #778 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_22[0]  #778 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_22[1]  #778 (line in Coconut source)
                    if not _coconut_match_kwargs:  #778 (line in Coconut source)
                        _coconut_match_check_6 = True  #778 (line in Coconut source)
            if _coconut_match_check_6:  #778 (line in Coconut source)
                args = _coconut_match_set_name_args  #778 (line in Coconut source)
                run = _coconut_match_set_name_run  #778 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #778 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((args, run))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #778 (line in Coconut source)

                if TYPE_CHECKING:  #778 (line in Coconut source)
                    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((*args, *more), rerun)) for [more, rerun] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #779 (line in Coconut source)
                else:  #778 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #778 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
                        if TYPE_CHECKING:  #778 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut.unmatched  #778 (line in Coconut source)
                            _coconut_match_set_name_rerun = _coconut.unmatched  #778 (line in Coconut source)
                            more = _coconut.unmatched  #779 (line in Coconut source)
                            rerun = _coconut.unmatched  #779 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #779 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #778 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #778 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((more, rerun))', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[0]  #778 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2)):  #778 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((more, rerun))', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_21[0]  #778 (line in Coconut source)
                        _coconut_match_set_name_rerun = _coconut_match_temp_21[1]  #778 (line in Coconut source)
                        if _coconut_match_kwargs:  #778 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((more, rerun))', _coconut_match_args, _coconut_match_kwargs)  #778 (line in Coconut source)
                        more = _coconut_match_set_name_more  #778 (line in Coconut source)
                        rerun = _coconut_match_set_name_rerun  #778 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #778 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((more, rerun))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #778 (line in Coconut source)
                        return ((*args, *more), rerun)  #779 (line in Coconut source)

                return _coconut_tail_call_of(mapT)(  #778 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([(((*args, *more), rerun)) for [more, rerun] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), _tested(run()))  #779 (line in Coconut source)



        if _coconut_match_check_6 is False:  #776 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _more_arguments', _coconut_match_args, _coconut_match_kwargs)  #776 (line in Coconut source)




if TYPE_CHECKING:  #783 (line in Coconut source)
    @_coconut_tco  #783 (line in Coconut source)
    def _came_true(result: T.Any) -> bool:  #783 (line in Coconut source)
        """Whether a test succeeded. An action does if it doesn't raise an error."""  #783 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #786 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_0):  #786 (line in Coconut source)
            io = result  #786 (line in Coconut source)
            return (seq)(unIO(io), True)  #786 (line in Coconut source)
        x = result  #787 (line in Coconut source)
        return bool(x)  #787 (line in Coconut source)


else:  #783 (line in Coconut source)
    @_coconut_tco  #783 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'bool'})  #783 (line in Coconut source)
    def _came_true(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #783 (line in Coconut source)
        """Whether a test succeeded. An action does if it doesn't raise an error."""  #783 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #783 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #783 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #783 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #783 (line in Coconut source)
        if not _coconut_match_check_7:  #786 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #786 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("io" in _coconut_match_kwargs)):  #786 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("io")  #786 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, IO):  #786 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_23  #786 (line in Coconut source)
                    if not _coconut_match_kwargs:  #786 (line in Coconut source)
                        _coconut_match_check_7 = True  #786 (line in Coconut source)
            if _coconut_match_check_7:  #786 (line in Coconut source)
                io = _coconut_match_set_name_io  #786 (line in Coconut source)

                return _coconut_tail_call_of((seq))(unIO(io), True)  #786 (line in Coconut source)

        if not _coconut_match_check_7:  #787 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #787 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #787 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #787 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #787 (line in Coconut source)
                if not _coconut_match_kwargs:  #787 (line in Coconut source)
                    _coconut_match_check_7 = True  #787 (line in Coconut source)
            if _coconut_match_check_7:  #787 (line in Coconut source)
                x = _coconut_match_set_name_x  #787 (line in Coconut source)

                return bool(x)  #787 (line in Coconut source)



        if _coconut_match_check_7 is False:  #783 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _came_true', _coconut_match_args, _coconut_match_kwargs)  #783 (line in Coconut source)




def tests(prop: T.Any) -> T.Iterator[(_coconut.typing.Tuple[T.List[str], _coconut.typing.Callable[[], bool]])]:  #790 (line in Coconut source)
    """
    tests(prop) is a property's tests, smallest first: the arguments, as
    they're shown, and a function that runs it with them.
    """  #794 (line in Coconut source)
    if TYPE_CHECKING:  #795 (line in Coconut source)
        _coconut_lambda_2 = (  #797 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #796 (line in Coconut source)
                [showsPrec(11, arg)("") for arg in args],  #797 (line in Coconut source)
                _coconut_base_compose(run, (_came_true, 0, False)))) for  #798 (line in Coconut source)
            [args, run] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #796 (line in Coconut source)
    else:  #795 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #795 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #795 (line in Coconut source)
            if TYPE_CHECKING:  #795 (line in Coconut source)
                _coconut_match_set_name_args = _coconut.unmatched  #795 (line in Coconut source)
                _coconut_match_set_name_run = _coconut.unmatched  #795 (line in Coconut source)
                args = _coconut.unmatched  #795 (line in Coconut source)
                run = _coconut.unmatched  #795 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #797 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #795 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #795 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((args, run))', _coconut_match_args, _coconut_match_kwargs)  #795 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_args[0]  #795 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2)):  #795 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((args, run))', _coconut_match_args, _coconut_match_kwargs)  #795 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_match_temp_25[0]  #795 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_match_temp_25[1]  #795 (line in Coconut source)
            if _coconut_match_kwargs:  #795 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((args, run))', _coconut_match_args, _coconut_match_kwargs)  #795 (line in Coconut source)
            args = _coconut_match_set_name_args  #795 (line in Coconut source)
            run = _coconut_match_set_name_run  #795 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #795 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((args, run))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #795 (line in Coconut source)
            return ([showsPrec(11, arg)("") for arg in args],  #797 (line in Coconut source)
                    _coconut_base_compose(run, (_came_true, 0, False)))  #798 (line in Coconut source)

    return (iter)(  #800 (line in Coconut source)
        (map)(  #795 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #796 (line in Coconut source)
            [showsPrec(11, arg)("") for arg in args],  #797 (line in Coconut source)
            _coconut_base_compose(run, (_came_true, 0, False)))) for  #798 (line in Coconut source)
        [args, run] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #796 (line in Coconut source)
        flattenT(_tested(prop))))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tests)  #790 (line in Coconut source)


def results(prop: T.Any) -> T.Iterator[(_coconut.typing.Tuple[T.List[str], bool])]:  #803 (line in Coconut source)
    """
    results :: Testable a => a -> [([String],Bool)]
    -- every test's arguments and result
    """  #807 (line in Coconut source)
    return ((args, run()) for args, run in tests(prop))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #803 (line in Coconut source)


def counterExamples(n: int, prop: T.Any) -> T.List[T.List[str]]:  #811 (line in Coconut source)
    """
    counterExamples :: Testable a => Int -> a -> [[String]]
    -- the arguments for which a property is False, among the first n
    """  #815 (line in Coconut source)
    return [args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if not ok]  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterExamples)  #811 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def counterExample(n: int, prop: T.Any) -> Maybe[T.List[str]]:  #819 (line in Coconut source)
    """
    counterExample :: Testable a => Int -> a -> Maybe [String]
    -- the smallest arguments for which a property is False, if there are any
    --  among the first n
    """  #824 (line in Coconut source)
    return _coconut_tail_call_of(_first)((args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if not ok))  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterExample)  #819 (line in Coconut source)


def witnesses(n: int, prop: T.Any) -> T.List[T.List[str]]:  #828 (line in Coconut source)
    """
    witnesses :: Testable a => Int -> a -> [[String]]
    -- the arguments for which a property is True, among the first n
    """  #832 (line in Coconut source)
    return [args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if ok]  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(witnesses)  #828 (line in Coconut source)


@_coconut_tco  #836 (line in Coconut source)
def witness(n: int, prop: T.Any) -> Maybe[T.List[str]]:  #836 (line in Coconut source)
    """
    witness :: Testable a => Int -> a -> Maybe [String]
    """  #839 (line in Coconut source)
    return _coconut_tail_call_of(_first)((args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if ok))  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(witness)  #836 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #843 (line in Coconut source)

def _first(xs: _coconut.typing.Iterable[_coconut_typevar_A_30]) -> Maybe[_coconut_typevar_A_30]:  #843 (line in Coconut source)
    return next(map(Just, xs), nothing)  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #843 (line in Coconut source)


def holds(n: int, prop: T.Any) -> bool:  #846 (line in Coconut source)
    """
    holds :: Testable a => Int -> a -> Bool
    -- whether a property is True for the first n choices of its arguments
    """  #850 (line in Coconut source)
    return all((ok for _, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n))))  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds)  #846 (line in Coconut source)


def fails(n: int, prop: T.Any) -> bool:  #854 (line in Coconut source)
    """
    fails :: Testable a => Int -> a -> Bool
    """  #857 (line in Coconut source)
    return not holds(n, prop)  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails)  #854 (line in Coconut source)


def exists(n: int, prop: T.Any) -> bool:  #861 (line in Coconut source)
    """
    exists :: Testable a => Int -> a -> Bool
    -- whether a property is True for any of the first n choices of its
    --  arguments
    """  #866 (line in Coconut source)
    return any((ok for _, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n))))  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #861 (line in Coconut source)


def _coconut_op_U3d_U3d_U3e(cond: bool, then: T.Any) -> bool:  #870 (line in Coconut source)
    """
    (==>) :: Bool -> Bool -> Bool
    -- implication; what follows can be a function without parameters, if it
    --  can only be worked out when the condition is True
    """  #875 (line in Coconut source)
    return not cond or bool(then() if callable(then) else then)  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #870 (line in Coconut source)


__all__ = [  #879 (line in Coconut source)
    "addWeight",  #880 (line in Coconut source)
    "alternate",  #881 (line in Coconut source)
    "asTiers",  #882 (line in Coconut source)
    "bagChoicesWith",  #883 (line in Coconut source)
    "bagsOf",  #884 (line in Coconut source)
    "choicesWith",  #885 (line in Coconut source)
    "concatMapT",  #886 (line in Coconut source)
    "concatT",  #887 (line in Coconut source)
    "cons",  #888 (line in Coconut source)
    "cons0",  #889 (line in Coconut source)
    "cons1",  #890 (line in Coconut source)
    "cons2",  #891 (line in Coconut source)
    "cons3",  #892 (line in Coconut source)
    "cons4",  #893 (line in Coconut source)
    "cons5",  #894 (line in Coconut source)
    "counterExample",  #895 (line in Coconut source)
    "counterExamples",  #896 (line in Coconut source)
    "delay",  #897 (line in Coconut source)
    "exists",  #898 (line in Coconut source)
    "fails",  #899 (line in Coconut source)
    "filterT",  #900 (line in Coconut source)
    "flattenT",  #901 (line in Coconut source)
    "holds",  #902 (line in Coconut source)
    "list_",  #903 (line in Coconut source)
    "listBounded",  #904 (line in Coconut source)
    "listsOf",  #905 (line in Coconut source)
    "maps",  #906 (line in Coconut source)
    "mapT",  #907 (line in Coconut source)
    "noDupListsOf",  #908 (line in Coconut source)
    "normalizeT",  #909 (line in Coconut source)
    "ofWeight",  #910 (line in Coconut source)
    "products",  #911 (line in Coconut source)
    "productWith",  #912 (line in Coconut source)
    "reset",  #913 (line in Coconut source)
    "results",  #914 (line in Coconut source)
    "setChoicesWith",  #915 (line in Coconut source)
    "setsOf",  #916 (line in Coconut source)
    "suchThat",  #917 (line in Coconut source)
    "tests",  #918 (line in Coconut source)
    "Tiered",  #919 (line in Coconut source)
    "tiers",  #920 (line in Coconut source)
    "tiersFloating",  #921 (line in Coconut source)
    "tiersFractional",  #922 (line in Coconut source)
    "tiersFrom",  #923 (line in Coconut source)
    "toTiers",  #924 (line in Coconut source)
    "Typed",  #925 (line in Coconut source)
    "typed",  #926 (line in Coconut source)
    "witness",  #927 (line in Coconut source)
    "witnesses", "_coconut_op_U2b_U7c", "_coconut_op_U3e_U3c", "_coconut_op_U3d_U3d_U3e"]  #928 (line in Coconut source)
