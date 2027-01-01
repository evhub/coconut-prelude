#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c169551

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/Monoid/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Internal: the classes of Haskell's monoid-subclasses package, which
Data.Semigroup.Cancellative and Factorial and Data.Monoid.Null, Factorial, GCD,
LCM, and Monus share, with their instances for the prelude's types.

A type gets them from a few methods:
    __factors__          its value as a list of factors that can't be split any more
    __stripPrefix__      (self is the prefix) what's left without it, as a Maybe
    __stripSuffix__      (self is the suffix) the same for a suffix
    __commonPrefix__     the longest prefix that two values share
    __commonSuffix__     the longest suffix that two values share
    __stripOverlap__     two values without the end of one that's the start of the other
or, if its mappend is commutative, these instead of the ones about prefixes and suffixes:
    __minusMaybe__       (</>)
    __monus__            (<\\>)
    __gcdMonoid__        the most that two values share
    __lcmMonoid__        the least that has both values in it
For speed, it can also have __null__, __length__, and __slice__(i, j), its factors
from the ith to the jth, joined together (to the end if j is None), __slices__,
which does that for a list of pairs of i and j, and __joined__(parts), which joins parts
that were made from its value, if there's anything to keep from it.

Tuples get all of the classes from their elements.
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)
from math import gcd as _math_gcd  #27 (line in Coconut source)

from prelude.base.classes import Mempty  #29 (line in Coconut source)
from prelude.base.classes import asTypeOf  #29 (line in Coconut source)
from prelude.base.classes import mconcat  #29 (line in Coconut source)
from prelude.base.classes import mempty  #29 (line in Coconut source)
from prelude.base.classes import rebuild  #29 (line in Coconut source)
from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.foldable import traverse  #31 (line in Coconut source)
from prelude.base.foldable import mapM_ as _mapM_  #32 (line in Coconut source)
from prelude.base.instances import defines  #33 (line in Coconut source)
from prelude.base.instances import instance  #33 (line in Coconut source)
from prelude.base.instances import method  #33 (line in Coconut source)
from prelude.base.instances import noInstance  #33 (line in Coconut source)
from prelude.base.newtype import Wrapper  #34 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Nothing  #35 (line in Coconut source)
from prelude.base.types import error  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #36 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #37 (line in Coconut source)
from prelude.Data.Monoid import All  #38 (line in Coconut source)
from prelude.Data.Monoid import Any  #38 (line in Coconut source)
from prelude.Data.Monoid import Dual  #38 (line in Coconut source)
from prelude.Data.Monoid import Max  #38 (line in Coconut source)
from prelude.Data.Monoid import Min  #38 (line in Coconut source)
from prelude.Data.Monoid import Product  #38 (line in Coconut source)
from prelude.Data.Monoid import Sum  #38 (line in Coconut source)
from prelude.Data.Ord import Down  #39 (line in Coconut source)
from prelude.Data.Semigroup import WrappedMonoid  #40 (line in Coconut source)
from prelude.Data.Sequence import Seq  #41 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #42 (line in Coconut source)


def _is_tuple(x: T.Any) -> bool:  #45 (line in Coconut source)
    """Whether x is a Haskell tuple, rather than a data type."""  #46 (line in Coconut source)
    return type(x) is tuple  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_tuple)  #45 (line in Coconut source)


def _is_unit(x: T.Any) -> bool:  #50 (line in Coconut source)
    return x is None  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unit)  #50 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #53 (line in Coconut source)

def _each(func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_B_0], x: T.Any, y: T.Any) -> T.Tuple[_coconut_typevar_B_0, ...]:  #53 (line in Coconut source)
    """func on the elements of two tuples in the same places."""  #54 (line in Coconut source)
    if len(x) != len(y):  #55 (line in Coconut source)
        raise TypeError("tuples must have the same length")  #56 (line in Coconut source)
    return tuple(map(func, x, y))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #53 (line in Coconut source)


def _transposed(n: int, tuples: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #60 (line in Coconut source)
    """A tuple of n-tuples as an n-tuple of tuples."""  #61 (line in Coconut source)
    return tuple((tuple((xs[i] for xs in tuples)) for i in range(n)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transposed)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _allJust(found: T.Tuple[Maybe[T.Any], ...]) -> Maybe[T.Any]:  #65 (line in Coconut source)
    """The values of a tuple of Justs, or Nothing."""  #66 (line in Coconut source)
    if all(((isinstance)(m, Just) for m in found)):  # type: ignore  #67 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tuple((m.x for m in found)))  # type: ignore  #67 (line in Coconut source)
    return nothing  # type: ignore  #67 (line in Coconut source)


# Data.Monoid.Null:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allJust)  #65 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def null(x: T.Any) -> bool:  #73 (line in Coconut source)
        """
    null :: MonoidNull m => m -> Bool
    -- whether something is mempty
    """  #73 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_x_0 = x  #79 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__null__"):  #79 (line in Coconut source)
            return method(_coconut_case_x_0, "__null__")()  #79 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #80 (line in Coconut source)
            return True  #80 (line in Coconut source)
        if x is None:  #81 (line in Coconut source)
            return True  #81 (line in Coconut source)
        _coconut_case_item_0 = x  #82 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #82 (line in Coconut source)
            return all(map(null, _coconut_case_x_1))  #82 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #83 (line in Coconut source)
        return _coconut_case_x_2 == ((asTypeOf)(mempty, _coconut_case_x_2))  #83 (line in Coconut source)


# Data.Semigroup.Cancellative:


else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #73 (line in Coconut source)
    def null(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    null :: MonoidNull m => m -> Bool
    -- whether something is mempty
    """  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                if (defines)(x, "__null__"):  #79 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__null__"))()  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #80 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #80 (line in Coconut source)
                        _coconut_match_check_0 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Mempty, 'Mempty', 0, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)

                return True  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                if _coconut_match_args[0] is None:  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)

                return True  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_3):  #82 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)

                return all(map(null, x))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return x == ((asTypeOf)(mempty, x))  #83 (line in Coconut source)






        if not _coconut_match_check_0:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def null', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #73 (line in Coconut source)




if TYPE_CHECKING:  #89 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def stripPrefix(prefix: _coconut_typevar_M_0, x: _coconut_typevar_M_0) -> Maybe[_coconut_typevar_M_0]:  #89 (line in Coconut source)
        """
    stripPrefix :: LeftReductive m => m -> m -> Maybe m
    -- the second argument without the first at its start, if that's what it starts with
    """  #89 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(prefix, _coconut_case_instance_1):  #95 (line in Coconut source)
            return Just(x)  #95 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #96 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #96 (line in Coconut source)
            _coconut_case_p_0 = prefix  #96 (line in Coconut source)
            return stripPrefix(_coconut_case_p_0, (asTypeOf)(mempty, _coconut_case_p_0))  #96 (line in Coconut source)
        if (defines)(prefix, "__stripPrefix__"):  #97 (line in Coconut source)
            _coconut_case_p_1 = prefix  #97 (line in Coconut source)
            return method(_coconut_case_p_1, "__stripPrefix__")(x)  #97 (line in Coconut source)
        _coconut_case_p_2 = _coconut_sentinel  #98 (line in Coconut source)
        if (defines)(_coconut_case_p_2, "__minusMaybe__"):  #98 (line in Coconut source)
            return method(x, "__minusMaybe__")(_coconut_case_p_2)  #98 (line in Coconut source)
        if _coconut.bool():  #99 (line in Coconut source)
            _coconut_case_p_3 = _coconut_sentinel  #99 (line in Coconut source)
            return Just(x)  #99 (line in Coconut source)
        if _coconut.bool():  #100 (line in Coconut source)
            _coconut_case_p_4 = _coconut_sentinel  #100 (line in Coconut source)
            return (_allJust)(_each(stripPrefix, _coconut_case_p_4, x))  #100 (line in Coconut source)
        _coconut_case_p_5 = _coconut_sentinel  #101 (line in Coconut source)
        return noInstance("LeftReductive", _coconut_case_p_5)  #101 (line in Coconut source)


else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('1 prefix, x')  #89 (line in Coconut source)
    def stripPrefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """
    stripPrefix :: LeftReductive m => m -> m -> Maybe m
    -- the second argument without the first at its start, if that's what it starts with
    """  #89 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #89 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #89 (line in Coconut source)
        while True:  #89 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
            if not _coconut_match_check_1:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #95 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #95 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  #95 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #95 (line in Coconut source)
                            _coconut_match_check_1 = None  #95 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_5, Mempty, 'Mempty', 0, ())  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #95 (line in Coconut source)

            if not _coconut_match_check_1:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #96 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #96 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_1 = True  #96 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #96 (line in Coconut source)
                            _coconut_match_check_1 = None  #96 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_8, Mempty, 'Mempty', 0, ())  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    p = _coconut_match_set_name_p  #96 (line in Coconut source)

                    try:  #96 (line in Coconut source)
                        _coconut_tre_check_0 = stripPrefix is _coconut_recursive_func_0  #96 (line in Coconut source)
                    except _coconut.NameError:  #96 (line in Coconut source)
                        _coconut_tre_check_0 = False  #96 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #96 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(p, (asTypeOf)(mempty, p))  #96 (line in Coconut source)
                        continue  #96 (line in Coconut source)
                    else:  #96 (line in Coconut source)
                        return _coconut_tail_call_of(stripPrefix)(p, (asTypeOf)(mempty, p))  #96 (line in Coconut source)


            if not _coconut_match_check_1:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #97 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_10  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
                if _coconut_match_check_1:  #97 (line in Coconut source)
                    p = _coconut_match_set_name_p  #97 (line in Coconut source)
                    x = _coconut_match_set_name_x  #97 (line in Coconut source)
                    if (defines)(p, "__stripPrefix__"):  #97 (line in Coconut source)

                        return _coconut_tail_call_of(method(p, "__stripPrefix__"))(x)  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_check_1 = False  #97 (line in Coconut source)

            if not _coconut_match_check_1:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #98 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_12  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_1 = True  #98 (line in Coconut source)
                if _coconut_match_check_1:  #98 (line in Coconut source)
                    p = _coconut_match_set_name_p  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                    if (defines)(p, "__minusMaybe__"):  #98 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__minusMaybe__"))(p)  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        _coconut_match_check_1 = False  #98 (line in Coconut source)

            if not _coconut_match_check_1:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #99 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                    if (_is_unit)(_coconut_match_temp_14):  #99 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_14  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_1 = True  #99 (line in Coconut source)
                if _coconut_match_check_1:  #99 (line in Coconut source)
                    p = _coconut_match_set_name_p  #99 (line in Coconut source)
                    x = _coconut_match_set_name_x  #99 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #99 (line in Coconut source)

            if not _coconut_match_check_1:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #100 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                    if (_is_tuple)(_coconut_match_temp_16):  #100 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_16  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
                if _coconut_match_check_1:  #100 (line in Coconut source)
                    p = _coconut_match_set_name_p  #100 (line in Coconut source)
                    x = _coconut_match_set_name_x  #100 (line in Coconut source)

                    return _coconut_tail_call_of((_allJust))(_each(stripPrefix, p, x))  #100 (line in Coconut source)

            if not _coconut_match_check_1:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_args[0]  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_1 = True  #101 (line in Coconut source)
                if _coconut_match_check_1:  #101 (line in Coconut source)
                    p = _coconut_match_set_name_p  #101 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("LeftReductive", p)  #101 (line in Coconut source)



            if not _coconut_match_check_1:  #89 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def stripPrefix[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #89 (line in Coconut source)
            return None  #89 (line in Coconut source)

    _coconut_recursive_func_0 = stripPrefix  #89 (line in Coconut source)



if TYPE_CHECKING:  #104 (line in Coconut source)
    _coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def stripSuffix(suffix: _coconut_typevar_M_1, x: _coconut_typevar_M_1) -> Maybe[_coconut_typevar_M_1]:  #104 (line in Coconut source)
        """
    stripSuffix :: RightReductive m => m -> m -> Maybe m
    -- the second argument without the first at its end, if that's what it ends with
    """  #104 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(suffix, _coconut_case_instance_3):  #110 (line in Coconut source)
            return Just(x)  #110 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #111 (line in Coconut source)
            _coconut_case_s_0 = suffix  #111 (line in Coconut source)
            return stripSuffix(_coconut_case_s_0, (asTypeOf)(mempty, _coconut_case_s_0))  #111 (line in Coconut source)
        if (defines)(suffix, "__stripSuffix__"):  #112 (line in Coconut source)
            _coconut_case_s_1 = suffix  #112 (line in Coconut source)
            return method(_coconut_case_s_1, "__stripSuffix__")(x)  #112 (line in Coconut source)
        _coconut_case_s_2 = _coconut_sentinel  #113 (line in Coconut source)
        if (defines)(_coconut_case_s_2, "__minusMaybe__"):  #113 (line in Coconut source)
            return method(x, "__minusMaybe__")(_coconut_case_s_2)  #113 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_s_3 = _coconut_sentinel  #114 (line in Coconut source)
            return Just(x)  #114 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_s_4 = _coconut_sentinel  #115 (line in Coconut source)
            return (_allJust)(_each(stripSuffix, _coconut_case_s_4, x))  #115 (line in Coconut source)
        _coconut_case_s_5 = _coconut_sentinel  #116 (line in Coconut source)
        return noInstance("RightReductive", _coconut_case_s_5)  #116 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('1 suffix, x')  #104 (line in Coconut source)
    def stripSuffix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    stripSuffix :: RightReductive m => m -> m -> Maybe m
    -- the second argument without the first at its end, if that's what it ends with
    """  #104 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #104 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #104 (line in Coconut source)
        while True:  #104 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
            if not _coconut_match_check_2:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #110 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #110 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #110 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_2 = True  #110 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #110 (line in Coconut source)
                            _coconut_match_check_2 = None  #110 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_18, Mempty, 'Mempty', 0, ())  #110 (line in Coconut source)
                if _coconut_match_check_2:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #110 (line in Coconut source)

            if not _coconut_match_check_2:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[0]  #111 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #111 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_2 = True  #111 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #111 (line in Coconut source)
                            _coconut_match_check_2 = None  #111 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_21, Mempty, 'Mempty', 0, ())  #111 (line in Coconut source)
                if _coconut_match_check_2:  #111 (line in Coconut source)
                    s = _coconut_match_set_name_s  #111 (line in Coconut source)

                    try:  #111 (line in Coconut source)
                        _coconut_tre_check_0 = stripSuffix is _coconut_recursive_func_1  #111 (line in Coconut source)
                    except _coconut.NameError:  #111 (line in Coconut source)
                        _coconut_tre_check_0 = False  #111 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #111 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s, (asTypeOf)(mempty, s))  #111 (line in Coconut source)
                        continue  #111 (line in Coconut source)
                    else:  #111 (line in Coconut source)
                        return _coconut_tail_call_of(stripSuffix)(s, (asTypeOf)(mempty, s))  #111 (line in Coconut source)


            if not _coconut_match_check_2:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #112 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_2 = True  #112 (line in Coconut source)
                if _coconut_match_check_2:  #112 (line in Coconut source)
                    s = _coconut_match_set_name_s  #112 (line in Coconut source)
                    x = _coconut_match_set_name_x  #112 (line in Coconut source)
                    if (defines)(s, "__stripSuffix__"):  #112 (line in Coconut source)

                        return _coconut_tail_call_of(method(s, "__stripSuffix__"))(x)  #112 (line in Coconut source)
                    else:  #112 (line in Coconut source)
                        _coconut_match_check_2 = False  #112 (line in Coconut source)

            if not _coconut_match_check_2:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #113 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_25  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)
                if _coconut_match_check_2:  #113 (line in Coconut source)
                    s = _coconut_match_set_name_s  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)
                    if (defines)(s, "__minusMaybe__"):  #113 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__minusMaybe__"))(s)  #113 (line in Coconut source)
                    else:  #113 (line in Coconut source)
                        _coconut_match_check_2 = False  #113 (line in Coconut source)

            if not _coconut_match_check_2:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #114 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                    if (_is_unit)(_coconut_match_temp_27):  #114 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_27  #114 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
                if _coconut_match_check_2:  #114 (line in Coconut source)
                    s = _coconut_match_set_name_s  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #114 (line in Coconut source)

            if not _coconut_match_check_2:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #115 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                    if (_is_tuple)(_coconut_match_temp_29):  #115 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_29  #115 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
                if _coconut_match_check_2:  #115 (line in Coconut source)
                    s = _coconut_match_set_name_s  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)

                    return _coconut_tail_call_of((_allJust))(_each(stripSuffix, s, x))  #115 (line in Coconut source)

            if not _coconut_match_check_2:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_args[0]  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    s = _coconut_match_set_name_s  #116 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("RightReductive", s)  #116 (line in Coconut source)



            if not _coconut_match_check_2:  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def stripSuffix[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #104 (line in Coconut source)
            return None  #104 (line in Coconut source)

    _coconut_recursive_func_1 = stripSuffix  #104 (line in Coconut source)



_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #119 (line in Coconut source)

def isPrefixOf(prefix: _coconut_typevar_M_2, x: _coconut_typevar_M_2) -> bool:  #119 (line in Coconut source)
    """
    isPrefixOf :: LeftReductive m => m -> m -> Bool
    """  #122 (line in Coconut source)
    return (isinstance)(stripPrefix(prefix, x), Just)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #119 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #126 (line in Coconut source)

def isSuffixOf(suffix: _coconut_typevar_M_3, x: _coconut_typevar_M_3) -> bool:  #126 (line in Coconut source)
    """
    isSuffixOf :: RightReductive m => m -> m -> Bool
    """  #129 (line in Coconut source)
    return (isinstance)(stripSuffix(suffix, x), Just)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #126 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    _coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def minusMaybe(x: _coconut_typevar_M_4, y: _coconut_typevar_M_4) -> Maybe[_coconut_typevar_M_4]:  #133 (line in Coconut source)
        """
    minusMaybe :: Reductive m => m -> m -> Maybe m
    minusMaybe = (</>)
    -- what has to be mappended to the second argument to make the first, if there's
    --  anything. The operator is in Data.Semigroup.Cancellative.
    """  #133 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #141 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_5):  #141 (line in Coconut source)
            return Just(x)  #141 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #142 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #142 (line in Coconut source)
            return minusMaybe((asTypeOf)(mempty, y), y)  #142 (line in Coconut source)
        if (defines)(x, "__minusMaybe__"):  #143 (line in Coconut source)
            return method(x, "__minusMaybe__")(y)  #143 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #144 (line in Coconut source)
            return Just(_coconut_case_x_3)  #144 (line in Coconut source)
        if _coconut.bool():  #145 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #145 (line in Coconut source)
            return (_allJust)(_each(minusMaybe, _coconut_case_x_4, y))  #145 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #146 (line in Coconut source)
        return noInstance("Reductive", _coconut_case_x_5)  #146 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #133 (line in Coconut source)
    def minusMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """
    minusMaybe :: Reductive m => m -> m -> Maybe m
    minusMaybe = (</>)
    -- what has to be mappended to the second argument to make the first, if there's
    --  anything. The operator is in Data.Semigroup.Cancellative.
    """  #133 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #133 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #133 (line in Coconut source)
        while True:  #133 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #133 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
            if not _coconut_match_check_3:  #141 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #141 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1]  #141 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #141 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #141 (line in Coconut source)
                            if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                _coconut_match_check_3 = True  #141 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #141 (line in Coconut source)
                            _coconut_match_check_3 = None  #141 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_31, Mempty, 'Mempty', 0, ())  #141 (line in Coconut source)
                if _coconut_match_check_3:  #141 (line in Coconut source)
                    x = _coconut_match_set_name_x  #141 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #141 (line in Coconut source)

            if not _coconut_match_check_3:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #142 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #142 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #142 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_34  #142 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #142 (line in Coconut source)
                            if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                _coconut_match_check_3 = True  #142 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #142 (line in Coconut source)
                            _coconut_match_check_3 = None  #142 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_33, Mempty, 'Mempty', 0, ())  #142 (line in Coconut source)
                if _coconut_match_check_3:  #142 (line in Coconut source)
                    y = _coconut_match_set_name_y  #142 (line in Coconut source)

                    try:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = minusMaybe is _coconut_recursive_func_2  #142 (line in Coconut source)
                    except _coconut.NameError:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = False  #142 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #142 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2((asTypeOf)(mempty, y), y)  #142 (line in Coconut source)
                        continue  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        return _coconut_tail_call_of(minusMaybe)((asTypeOf)(mempty, y), y)  #142 (line in Coconut source)


            if not _coconut_match_check_3:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #143 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #143 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_37  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_3 = True  #143 (line in Coconut source)
                if _coconut_match_check_3:  #143 (line in Coconut source)
                    x = _coconut_match_set_name_x  #143 (line in Coconut source)
                    y = _coconut_match_set_name_y  #143 (line in Coconut source)
                    if (defines)(x, "__minusMaybe__"):  #143 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__minusMaybe__"))(y)  #143 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        _coconut_match_check_3 = False  #143 (line in Coconut source)

            if not _coconut_match_check_3:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                    if (_is_unit)(_coconut_match_args[0]):  #144 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_3 = True  #144 (line in Coconut source)
                if _coconut_match_check_3:  #144 (line in Coconut source)
                    x = _coconut_match_set_name_x  #144 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #144 (line in Coconut source)

            if not _coconut_match_check_3:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #145 (line in Coconut source)
                    if (_is_tuple)(_coconut_match_temp_38):  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38  #145 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_39  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_3 = True  #145 (line in Coconut source)
                if _coconut_match_check_3:  #145 (line in Coconut source)
                    x = _coconut_match_set_name_x  #145 (line in Coconut source)
                    y = _coconut_match_set_name_y  #145 (line in Coconut source)

                    return _coconut_tail_call_of((_allJust))(_each(minusMaybe, x, y))  #145 (line in Coconut source)

            if not _coconut_match_check_3:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_3 = True  #146 (line in Coconut source)
                if _coconut_match_check_3:  #146 (line in Coconut source)
                    x = _coconut_match_set_name_x  #146 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Reductive", x)  #146 (line in Coconut source)



            if not _coconut_match_check_3:  #133 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def minusMaybe[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #133 (line in Coconut source)
            return None  #133 (line in Coconut source)

    _coconut_recursive_func_2 = minusMaybe  #133 (line in Coconut source)



if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def cancelAddition(x: T.Any, y: T.Any) -> Maybe[T.Any]:  #149 (line in Coconut source)
        """
    cancelAddition :: SumCancellative a => a -> a -> Maybe a
    -- the difference of two numbers, if they have one (a Natural might not)
    """  #149 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(Natural, _coconut.typing.cast(Natural, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #155 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #156 (line in Coconut source)
            _coconut_case_x_6 = x  #156 (line in Coconut source)
            return (Just(Natural(int(_coconut_case_x_6) - int(y))) if _coconut_case_x_6 >= y else nothing)  #156 (line in Coconut source)
        return Just(x - y)  #158 (line in Coconut source)


# Data.Semigroup.Factorial:


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'Maybe[T.Any]'})  #149 (line in Coconut source)
    def cancelAddition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    cancelAddition :: SumCancellative a => a -> a -> Maybe a
    -- the difference of two numbers, if they have one (a Natural might not)
    """  #149 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_4:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #155 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, Natural):  #155 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  #155 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_41  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_4 = True  #155 (line in Coconut source)
            if _coconut_match_check_4:  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)
                y = _coconut_match_set_name_y  #155 (line in Coconut source)

                if x >= y:  #156 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(Natural(int(x) - int(y)))  #156 (line in Coconut source)
                return nothing  #156 (line in Coconut source)

        if not _coconut_match_check_4:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #158 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_43  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_4 = True  #158 (line in Coconut source)
            if _coconut_match_check_4:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
                y = _coconut_match_set_name_y  #158 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x - y)  #158 (line in Coconut source)






        if _coconut_match_check_4 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cancelAddition', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




if TYPE_CHECKING:  #164 (line in Coconut source)
    _coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    def factors(x: _coconut_typevar_M_5) -> T.List[_coconut_typevar_M_5]:  #164 (line in Coconut source)
        """
    factors :: Factorial m => m -> [m]
    -- the parts of something that can't be split any more, such as a str's characters,
    --  which mconcat puts together again
    """  #164 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        if (defines)(x, "__factors__"):  #171 (line in Coconut source)
            return list(method(x, "__factors__")())  #171 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #172 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #172 (line in Coconut source)
            return []  #172 (line in Coconut source)
        if x is None:  #173 (line in Coconut source)
            return []  #173 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            xs = _coconut_sentinel  #174 (line in Coconut source)
            return [_alone(i, factor, xs) for i, x in enumerate(xs) for factor in factors(x)]  #175 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #177 (line in Coconut source)
        return noInstance("Factorial", _coconut_case_x_7)  #177 (line in Coconut source)


else:  #164 (line in Coconut source)
    @_coconut_tco  #164 (line in Coconut source)
    @_coconut_match_params('0 x')  #164 (line in Coconut source)
    def factors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """
    factors :: Factorial m => m -> [m]
    -- the parts of something that can't be split any more, such as a str's characters,
    --  which mconcat puts together again
    """  #164 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #164 (line in Coconut source)
        if not _coconut_match_check_5:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #171 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_5 = True  #171 (line in Coconut source)
            if _coconut_match_check_5:  #171 (line in Coconut source)
                x = _coconut_match_set_name_x  #171 (line in Coconut source)
                if (defines)(x, "__factors__"):  #171 (line in Coconut source)

                    return list(method(x, "__factors__")())  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_5 = False  #171 (line in Coconut source)

        if not _coconut_match_check_5:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #172 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_5 = True  #172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #172 (line in Coconut source)
                        _coconut_match_check_5 = None  #172 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_45, Mempty, 'Mempty', 0, ())  #172 (line in Coconut source)
            if _coconut_match_check_5:  #172 (line in Coconut source)

                return []  #172 (line in Coconut source)

        if not _coconut_match_check_5:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                if _coconut_match_args[0] is None:  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_5 = True  #173 (line in Coconut source)
            if _coconut_match_check_5:  #173 (line in Coconut source)

                return []  #173 (line in Coconut source)

        if not _coconut_match_check_5:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #174 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_47):  #174 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_47  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_5 = True  #174 (line in Coconut source)
            if _coconut_match_check_5:  #174 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #174 (line in Coconut source)

                return [_alone(i, factor, xs) for i, x in enumerate(xs) for factor in factors(x)]  #175 (line in Coconut source)

        if not _coconut_match_check_5:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_48  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_5 = True  #177 (line in Coconut source)
            if _coconut_match_check_5:  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Factorial", x)  #177 (line in Coconut source)



        if not _coconut_match_check_5:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def factors[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_4)  #164 (line in Coconut source)




def _alone(i: int, part: T.Any, xs: T.Any) -> T.Any:  #180 (line in Coconut source)
    """A tuple like xs, with a part in the ith place, and mempty in the others."""  #181 (line in Coconut source)
    return tuple((part if j == i else (asTypeOf)(mempty, x) for j, x in enumerate(xs)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alone)  #180 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    _coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _slice(i: int, j: _coconut.typing.Optional[int], x: _coconut_typevar_M_6) -> _coconut_typevar_M_6:  #185 (line in Coconut source)
        """The factors of something from the ith to the jth (or all of the rest), joined."""  #185 (line in Coconut source)

        if (defines)(x, "__slice__"):  #188 (line in Coconut source)
            return method(x, "__slice__")(i, j)  #188 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #189 (line in Coconut source)
        return (asTypeOf)(mconcat(factors(_coconut_case_x_8)[i:j]), _coconut_case_x_8)  #189 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 i, j, x', {"i": 'int', "j": '_coconut.typing.Optional[int]'})  #185 (line in Coconut source)
    def _slice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """The factors of something from the ith to the jth (or all of the rest), joined."""  #185 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_6:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("j" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #188 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("j")  #188 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #188 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_49  #188 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_50  #188 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_51  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_6 = True  #188 (line in Coconut source)
            if _coconut_match_check_6:  #188 (line in Coconut source)
                i = _coconut_match_set_name_i  #188 (line in Coconut source)
                j = _coconut_match_set_name_j  #188 (line in Coconut source)
                x = _coconut_match_set_name_x  #188 (line in Coconut source)
                if (defines)(x, "__slice__"):  #188 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__slice__"))(i, j)  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_6 = False  #188 (line in Coconut source)

        if not _coconut_match_check_6:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("j" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #189 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("j")  #189 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_52  #189 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_temp_53  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_54  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_6 = True  #189 (line in Coconut source)
            if _coconut_match_check_6:  #189 (line in Coconut source)
                i = _coconut_match_set_name_i  #189 (line in Coconut source)
                j = _coconut_match_set_name_j  #189 (line in Coconut source)
                x = _coconut_match_set_name_x  #189 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mconcat(factors(x)[i:j]), x)  #189 (line in Coconut source)



        if _coconut_match_check_6 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _slice[M]', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




_coconut_typevar_M_7 = _coconut.typing.TypeVar("_coconut_typevar_M_7", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def _slices(bounds: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, _coconut.typing.Optional[int]])], x: _coconut_typevar_M_7) -> T.List[_coconut_typevar_M_7]:  #192 (line in Coconut source)
    """The slices of something between each of some pairs of places."""  #193 (line in Coconut source)
    if (defines)(x, "__slices__"):  #194 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__slices__"))(bounds)  #195 (line in Coconut source)
    if (defines)(x, "__slice__"):  #196 (line in Coconut source)
        return [_slice(i, j, x) for i, j in bounds]  #197 (line in Coconut source)
    parts = factors(x)  #198 (line in Coconut source)
    return [(asTypeOf)(mconcat(parts[i:j]), x) for i, j in bounds]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slices)  #192 (line in Coconut source)


if TYPE_CHECKING:  #202 (line in Coconut source)
    _coconut_typevar_M_8 = _coconut.typing.TypeVar("_coconut_typevar_M_8", infer_variance=True)  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _joined(x: _coconut_typevar_M_8, parts: _coconut.typing.Iterable[_coconut_typevar_M_8]) -> _coconut_typevar_M_8:  #202 (line in Coconut source)
        """Parts made from something, back together."""  #202 (line in Coconut source)

        if (defines)(x, "__joined__"):  #205 (line in Coconut source)
            return method(x, "__joined__")(parts)  #205 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #206 (line in Coconut source)
        return (asTypeOf)(mconcat(parts), _coconut_case_x_9)  #206 (line in Coconut source)


else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('0 x, parts')  #202 (line in Coconut source)
    def _joined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)
        """Parts made from something, back together."""  #202 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #202 (line in Coconut source)
        if not _coconut_match_check_7:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #205 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #205 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_56  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_7 = True  #205 (line in Coconut source)
            if _coconut_match_check_7:  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  #205 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #205 (line in Coconut source)
                if (defines)(x, "__joined__"):  #205 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__joined__"))(parts)  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    _coconut_match_check_7 = False  #205 (line in Coconut source)

        if not _coconut_match_check_7:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("parts" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #206 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("parts")  #206 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_57  #206 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_58  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_7 = True  #206 (line in Coconut source)
            if _coconut_match_check_7:  #206 (line in Coconut source)
                x = _coconut_match_set_name_x  #206 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #206 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mconcat(parts), x)  #206 (line in Coconut source)



        if _coconut_match_check_7 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joined[M]', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def length(x: T.Any) -> int:  #209 (line in Coconut source)
        """
    length :: Factorial m => m -> Int
    -- how many factors something has
    """  #209 (line in Coconut source)

        _coconut_case_x_10 = x  #215 (line in Coconut source)
        if (defines)(_coconut_case_x_10, "__length__"):  #215 (line in Coconut source)
            return method(_coconut_case_x_10, "__length__")()  #215 (line in Coconut source)
        _coconut_case_item_1 = x  #216 (line in Coconut source)
        if _coconut.bool():  #216 (line in Coconut source)
            xs = _coconut_sentinel  #216 (line in Coconut source)
            return sum(map(length, xs))  #216 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #217 (line in Coconut source)
        return len(factors(_coconut_case_x_11))  #217 (line in Coconut source)


else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #209 (line in Coconut source)
    def length(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        """
    length :: Factorial m => m -> Int
    -- how many factors something has
    """  #209 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #209 (line in Coconut source)
        if not _coconut_match_check_8:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_8 = True  #215 (line in Coconut source)
            if _coconut_match_check_8:  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)
                if (defines)(x, "__length__"):  #215 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__length__"))()  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_8 = False  #215 (line in Coconut source)

        if not _coconut_match_check_8:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #216 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_60):  #216 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_60  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_8 = True  #216 (line in Coconut source)
            if _coconut_match_check_8:  #216 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #216 (line in Coconut source)

                return sum(map(length, xs))  #216 (line in Coconut source)

        if not _coconut_match_check_8:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #217 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_8 = True  #217 (line in Coconut source)
            if _coconut_match_check_8:  #217 (line in Coconut source)
                x = _coconut_match_set_name_x  #217 (line in Coconut source)

                return len(factors(x))  #217 (line in Coconut source)



        if _coconut_match_check_8 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def length', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




_coconut_typevar_M_9 = _coconut.typing.TypeVar("_coconut_typevar_M_9", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def primePrefix(x: _coconut_typevar_M_9) -> _coconut_typevar_M_9:  #220 (line in Coconut source)
    """
    primePrefix :: Factorial m => m -> m
    -- the first factor, or mempty
    """  #224 (line in Coconut source)
    if length(x):  #225 (line in Coconut source)
        return _coconut_tail_call_of(_slice)(0, 1, x)  #225 (line in Coconut source)
    return x  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(primePrefix)  #220 (line in Coconut source)


_coconut_typevar_M_10 = _coconut.typing.TypeVar("_coconut_typevar_M_10", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def primeSuffix(x: _coconut_typevar_M_10) -> _coconut_typevar_M_10:  #228 (line in Coconut source)
    """
    primeSuffix :: Factorial m => m -> m
    -- the last factor, or mempty
    """  #232 (line in Coconut source)
    _coconut_where_n_0 = length(x)  #234 (line in Coconut source)


    if _coconut_where_n_0:  #233 (line in Coconut source)
        return _coconut_tail_call_of(_slice)(_coconut_where_n_0 - 1, None, x)  #233 (line in Coconut source)
    return x  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(primeSuffix)  #228 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #237 (line in Coconut source)
_coconut_typevar_M_11 = _coconut.typing.TypeVar("_coconut_typevar_M_11", infer_variance=True)  #237 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_M_11], _coconut_typevar_A_1], initial: _coconut_typevar_A_1, x: _coconut_typevar_M_11) -> _coconut_typevar_A_1:  #237 (line in Coconut source)
    """
    foldl :: Factorial m => (a -> m -> a) -> a -> m -> a
    -- over the factors
    """  #241 (line in Coconut source)
    return reduce(func, factors(x), initial)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #237 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_M_12 = _coconut.typing.TypeVar("_coconut_typevar_M_12", infer_variance=True)  #245 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[_coconut_typevar_M_12, _coconut_typevar_A_2], _coconut_typevar_A_2], initial: _coconut_typevar_A_2, x: _coconut_typevar_M_12) -> _coconut_typevar_A_2:  #245 (line in Coconut source)
    """
    foldr :: Factorial m => (m -> a -> a) -> a -> m -> a
    -- over the factors
    """  #249 (line in Coconut source)
    return reduce(lambda acc, factor: func(factor, acc), reversed(factors(x)), initial)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #245 (line in Coconut source)


_coconut_typevar_M_13 = _coconut.typing.TypeVar("_coconut_typevar_M_13", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[_coconut_typevar_M_13], _coconut_typevar_N_0], x: _coconut_typevar_M_13) -> _coconut_typevar_N_0:  #253 (line in Coconut source)
    """
    foldMap :: (Factorial m, Monoid n) => (m -> n) -> m -> n
    -- over the factors
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of((mconcat))(  #258 (line in Coconut source)
        (map)(func,  #261 (line in Coconut source)
        (factors)(x)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #253 (line in Coconut source)


_coconut_typevar_M_14 = _coconut.typing.TypeVar("_coconut_typevar_M_14", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def reverse(x: _coconut_typevar_M_14) -> _coconut_typevar_M_14:  #266 (line in Coconut source)
    """
    reverse :: Factorial m => m -> m
    -- the same factors, in the opposite order
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(x, factors(x)[::-1])  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #266 (line in Coconut source)


_coconut_typevar_M_15 = _coconut.typing.TypeVar("_coconut_typevar_M_15", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[_coconut_typevar_M_15], T.Any], x: _coconut_typevar_M_15) -> T.Any:  #274 (line in Coconut source)
    """
    mapM :: (Factorial a, Monoid b, Monad m) => (a -> m b) -> a -> m b
    -- does something with each factor, and joins the results
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(mconcat, traverse(func, factors(x)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #274 (line in Coconut source)


_coconut_typevar_M_16 = _coconut.typing.TypeVar("_coconut_typevar_M_16", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[_coconut_typevar_M_16], T.Any], x: _coconut_typevar_M_16) -> T.Any:  #282 (line in Coconut source)
    """
    mapM_ :: (Factorial a, Applicative m) => (a -> m b) -> a -> m ()
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, factors(x))  #286 (line in Coconut source)


# Data.Monoid.Factorial:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #282 (line in Coconut source)


_coconut_typevar_M_17 = _coconut.typing.TypeVar("_coconut_typevar_M_17", infer_variance=True)  #292 (line in Coconut source)

def splitAt(n: int, x: _coconut_typevar_M_17) -> (_coconut.typing.Tuple[_coconut_typevar_M_17, _coconut_typevar_M_17]):  #292 (line in Coconut source)
    """
    splitAt :: FactorialMonoid m => Int -> m -> (m, m)
    -- the first n factors, and the rest
    """  #296 (line in Coconut source)
    _coconut_where_k_0 = max(n, 0)  #298 (line in Coconut source)


    return (_slice(0, _coconut_where_k_0, x), _slice(_coconut_where_k_0, None, x))  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #292 (line in Coconut source)


_coconut_typevar_M_18 = _coconut.typing.TypeVar("_coconut_typevar_M_18", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def drop(n: int, x: _coconut_typevar_M_18) -> _coconut_typevar_M_18:  #301 (line in Coconut source)
    """
    drop :: FactorialMonoid m => Int -> m -> m
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_slice)(max(n, 0), None, x)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #301 (line in Coconut source)


_coconut_typevar_M_19 = _coconut.typing.TypeVar("_coconut_typevar_M_19", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def take(n: int, x: _coconut_typevar_M_19) -> _coconut_typevar_M_19:  #308 (line in Coconut source)
    """
    take :: FactorialMonoid m => Int -> m -> m
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(_slice)(0, max(n, 0), x)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #308 (line in Coconut source)


_coconut_typevar_M_20 = _coconut.typing.TypeVar("_coconut_typevar_M_20", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def splitPrimePrefix(x: _coconut_typevar_M_20) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_M_20, _coconut_typevar_M_20])]:  #315 (line in Coconut source)
    """
    splitPrimePrefix :: FactorialMonoid m => m -> Maybe (m, m)
    -- the first factor and the rest, unless it's mempty
    """  #319 (line in Coconut source)
    if length(x):  #320 (line in Coconut source)
        return _coconut_tail_call_of(Just)(splitAt(1, x))  #320 (line in Coconut source)
    return nothing  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPrimePrefix)  #315 (line in Coconut source)


_coconut_typevar_M_21 = _coconut.typing.TypeVar("_coconut_typevar_M_21", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def splitPrimeSuffix(x: _coconut_typevar_M_21) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_M_21, _coconut_typevar_M_21])]:  #323 (line in Coconut source)
    """
    splitPrimeSuffix :: FactorialMonoid m => m -> Maybe (m, m)
    -- everything but the last factor, and the last one, unless it's mempty
    """  #327 (line in Coconut source)
    _coconut_where_n_1 = length(x)  #329 (line in Coconut source)


    if _coconut_where_n_1:  #328 (line in Coconut source)
        return _coconut_tail_call_of(Just)(splitAt(_coconut_where_n_1 - 1, x))  #328 (line in Coconut source)
    return nothing  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPrimeSuffix)  #323 (line in Coconut source)


_coconut_typevar_M_22 = _coconut.typing.TypeVar("_coconut_typevar_M_22", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def inits(x: _coconut_typevar_M_22) -> T.List[_coconut_typevar_M_22]:  #332 (line in Coconut source)
    """
    inits :: FactorialMonoid m => m -> [m]
    -- everything that something starts with, the shortest first
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_slices)([(0, i) for i in range(length(x) + 1)], x)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #332 (line in Coconut source)


_coconut_typevar_M_23 = _coconut.typing.TypeVar("_coconut_typevar_M_23", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def tails(x: _coconut_typevar_M_23) -> T.List[_coconut_typevar_M_23]:  #340 (line in Coconut source)
    """
    tails :: FactorialMonoid m => m -> [m]
    -- everything that something ends with, the longest first
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_slices)([(i, None) for i in range(length(x) + 1)], x)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #340 (line in Coconut source)


def _agreeing(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut.typing.Iterable[T.Any]) -> int:  #348 (line in Coconut source)
    """How many of the first items satisfy a predicate."""  #349 (line in Coconut source)
    return sum((1 for _ in takewhile(pred, xs)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_agreeing)  #348 (line in Coconut source)


_coconut_typevar_M_24 = _coconut.typing.TypeVar("_coconut_typevar_M_24", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[_coconut_typevar_M_24], bool], x: _coconut_typevar_M_24) -> (_coconut.typing.Tuple[_coconut_typevar_M_24, _coconut_typevar_M_24]):  #353 (line in Coconut source)
    """
    span :: FactorialMonoid m => (m -> Bool) -> m -> (m, m)
    -- the factors at the start that satisfy a predicate, and the rest
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(_agreeing(pred, factors(x)), x)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #353 (line in Coconut source)


_coconut_typevar_M_25 = _coconut.typing.TypeVar("_coconut_typevar_M_25", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[_coconut_typevar_M_25], bool], x: _coconut_typevar_M_25) -> (_coconut.typing.Tuple[_coconut_typevar_M_25, _coconut_typevar_M_25]):  #361 (line in Coconut source)
    """
    break :: FactorialMonoid m => (m -> Bool) -> m -> (m, m)
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(span)(lambda factor: not pred(factor), x)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #361 (line in Coconut source)


_coconut_typevar_M_26 = _coconut.typing.TypeVar("_coconut_typevar_M_26", infer_variance=True)  #368 (line in Coconut source)

def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_M_26], bool], x: _coconut_typevar_M_26) -> _coconut_typevar_M_26:  #368 (line in Coconut source)
    """
    takeWhile :: FactorialMonoid m => (m -> Bool) -> m -> m
    """  #371 (line in Coconut source)
    return span(pred, x)[0]  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #368 (line in Coconut source)


_coconut_typevar_M_27 = _coconut.typing.TypeVar("_coconut_typevar_M_27", infer_variance=True)  #375 (line in Coconut source)

def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_M_27], bool], x: _coconut_typevar_M_27) -> _coconut_typevar_M_27:  #375 (line in Coconut source)
    """
    dropWhile :: FactorialMonoid m => (m -> Bool) -> m -> m
    """  #378 (line in Coconut source)
    return span(pred, x)[1]  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #375 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def _stepping(  #382 (line in Coconut source)
    step: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_3], Maybe[_coconut_typevar_S_0]],  #383 (line in Coconut source)
    state: _coconut_typevar_S_0,  #384 (line in Coconut source)
    items: T.List[_coconut_typevar_A_3],  #385 (line in Coconut source)
    i: int=0) -> (  #386 (line in Coconut source)
    _coconut.typing.Tuple[int, _coconut_typevar_S_0]):  #387 (line in Coconut source)
    """How many items a step goes on for, and its state after them."""  #388 (line in Coconut source)
    while True:  #382 (line in Coconut source)
        if i == len(items):  #389 (line in Coconut source)
            return i, state  #390 (line in Coconut source)
        _coconut_case_match_to_0 = step(state, items[i])  #391 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #392 (line in Coconut source)
        if TYPE_CHECKING:  #392 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_sentinel  #392 (line in Coconut source)
            after = _coconut_sentinel  #392 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #392 (line in Coconut source)
            _coconut_match_temp_62 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #392 (line in Coconut source)
            if _coconut_match_temp_62 is not None:  #392 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_62[0]  #392 (line in Coconut source)
                _coconut_case_match_check_0 = True  #392 (line in Coconut source)
        if _coconut_case_match_check_0:  #392 (line in Coconut source)
            after = _coconut_match_set_name_after  #392 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #392 (line in Coconut source)
            try:  #393 (line in Coconut source)
                _coconut_tre_check_0 = _stepping is _coconut_recursive_func_3  #393 (line in Coconut source)
            except _coconut.NameError:  #393 (line in Coconut source)
                _coconut_tre_check_0 = False  #393 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #393 (line in Coconut source)
                (step, state, items, i,) = (step, after, items, i + 1,)  #393 (line in Coconut source)
                continue  #393 (line in Coconut source)
            else:  #393 (line in Coconut source)
                return _coconut_tail_call_of(_stepping)(step, after, items, i + 1)  #393 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #394 (line in Coconut source)
            return i, state  #395 (line in Coconut source)
        return None  #382 (line in Coconut source)

_coconut_recursive_func_3 = _stepping  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stepping)  #382 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #398 (line in Coconut source)
_coconut_typevar_M_28 = _coconut.typing.TypeVar("_coconut_typevar_M_28", infer_variance=True)  #398 (line in Coconut source)

def spanMaybe(state: _coconut_typevar_S_1, step: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_M_28], Maybe[_coconut_typevar_S_1]], x: _coconut_typevar_M_28) -> (_coconut.typing.Tuple[_coconut_typevar_M_28, _coconut_typevar_M_28, _coconut_typevar_S_1]):  #398 (line in Coconut source)
    """
    spanMaybe :: FactorialMonoid m => s -> (s -> m -> Maybe s) -> m -> (m, m, s)
    -- like span, with a state that each factor changes, until it gives Nothing (Haskell's
    --  spanMaybe', which is stricter, is the same)
    """  #403 (line in Coconut source)
    _coconut_where_n_2, _coconut_where_after_0 = _stepping(step, state, factors(x))  #405 (line in Coconut source)


    return (*splitAt(_coconut_where_n_2, x), _coconut_where_after_0)  #404 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanMaybe)  #398 (line in Coconut source)


_coconut_typevar_M_29 = _coconut.typing.TypeVar("_coconut_typevar_M_29", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def split(pred: _coconut.typing.Callable[[_coconut_typevar_M_29], bool], x: _coconut_typevar_M_29) -> T.List[_coconut_typevar_M_29]:  #408 (line in Coconut source)
    """
    split :: FactorialMonoid m => (m -> Bool) -> m -> [m]
    -- what's between the factors that satisfy a predicate
    """  #412 (line in Coconut source)
    _coconut_where_found_0 = [i for i, factor in enumerate(factors(x)) if pred(factor)]  #414 (line in Coconut source)


    # Data.Monoid.GCD:


    return _coconut_tail_call_of(_slices)(zip([0, *map((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), _coconut_where_found_0)], [*_coconut_where_found_0, None]), x)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #408 (line in Coconut source)


if TYPE_CHECKING:  #420 (line in Coconut source)
    _coconut_typevar_M_30 = _coconut.typing.TypeVar("_coconut_typevar_M_30", infer_variance=True)  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    def commonPrefix(x: _coconut_typevar_M_30, y: _coconut_typevar_M_30) -> _coconut_typevar_M_30:  #420 (line in Coconut source)
        """
    commonPrefix :: LeftGCDMonoid m => m -> m -> m
    -- the longest prefix that both have
    """  #420 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #426 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #426 (line in Coconut source)
            return (asTypeOf)(mempty, y)  #426 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #427 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_10):  #427 (line in Coconut source)
            return (asTypeOf)(mempty, x)  #427 (line in Coconut source)
        if (defines)(x, "__commonPrefix__"):  #428 (line in Coconut source)
            return method(x, "__commonPrefix__")(y)  #428 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #429 (line in Coconut source)
        if (defines)(_coconut_case_x_12, "__gcdMonoid__"):  #429 (line in Coconut source)
            return method(_coconut_case_x_12, "__gcdMonoid__")(y)  #429 (line in Coconut source)
        if _coconut.bool():  #430 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #430 (line in Coconut source)
            return _coconut_case_x_13  #430 (line in Coconut source)
        if _coconut.bool():  #431 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #431 (line in Coconut source)
            return _each(commonPrefix, _coconut_case_x_14, y)  #431 (line in Coconut source)
        _coconut_case_x_15 = _coconut_sentinel  #432 (line in Coconut source)
        return noInstance("LeftGCDMonoid", _coconut_case_x_15)  #432 (line in Coconut source)


else:  #420 (line in Coconut source)
    @_coconut_tco  #420 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #420 (line in Coconut source)
    def commonPrefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #420 (line in Coconut source)
        """
    commonPrefix :: LeftGCDMonoid m => m -> m -> m
    -- the longest prefix that both have
    """  #420 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #420 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #420 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #420 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #420 (line in Coconut source)
        if not _coconut_match_check_9:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #426 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #426 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_64  #426 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_9 = True  #426 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #426 (line in Coconut source)
                        _coconut_match_check_9 = None  #426 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_63, Mempty, 'Mempty', 0, ())  #426 (line in Coconut source)
            if _coconut_match_check_9:  #426 (line in Coconut source)
                y = _coconut_match_set_name_y  #426 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mempty, y)  #426 (line in Coconut source)

        if not _coconut_match_check_9:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #427 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #427 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #427 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_9 = True  #427 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #427 (line in Coconut source)
                        _coconut_match_check_9 = None  #427 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_66, Mempty, 'Mempty', 0, ())  #427 (line in Coconut source)
            if _coconut_match_check_9:  #427 (line in Coconut source)
                x = _coconut_match_set_name_x  #427 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mempty, x)  #427 (line in Coconut source)

        if not _coconut_match_check_9:  #428 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #428 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #428 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #428 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_68  #428 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_69  #428 (line in Coconut source)
                if not _coconut_match_kwargs:  #428 (line in Coconut source)
                    _coconut_match_check_9 = True  #428 (line in Coconut source)
            if _coconut_match_check_9:  #428 (line in Coconut source)
                x = _coconut_match_set_name_x  #428 (line in Coconut source)
                y = _coconut_match_set_name_y  #428 (line in Coconut source)
                if (defines)(x, "__commonPrefix__"):  #428 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__commonPrefix__"))(y)  #428 (line in Coconut source)
                else:  #428 (line in Coconut source)
                    _coconut_match_check_9 = False  #428 (line in Coconut source)

        if not _coconut_match_check_9:  #429 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #429 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #429 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #429 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #429 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_70  #429 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_71  #429 (line in Coconut source)
                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                    _coconut_match_check_9 = True  #429 (line in Coconut source)
            if _coconut_match_check_9:  #429 (line in Coconut source)
                x = _coconut_match_set_name_x  #429 (line in Coconut source)
                y = _coconut_match_set_name_y  #429 (line in Coconut source)
                if (defines)(x, "__gcdMonoid__"):  #429 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__gcdMonoid__"))(y)  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    _coconut_match_check_9 = False  #429 (line in Coconut source)

        if not _coconut_match_check_9:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #430 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                if (_is_unit)(_coconut_match_args[0]):  #430 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #430 (line in Coconut source)
                    if not _coconut_match_kwargs:  #430 (line in Coconut source)
                        _coconut_match_check_9 = True  #430 (line in Coconut source)
            if _coconut_match_check_9:  #430 (line in Coconut source)
                x = _coconut_match_set_name_x  #430 (line in Coconut source)

                return x  #430 (line in Coconut source)

        if not _coconut_match_check_9:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #431 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #431 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #431 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_72):  #431 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_72  #431 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_73  #431 (line in Coconut source)
                    if not _coconut_match_kwargs:  #431 (line in Coconut source)
                        _coconut_match_check_9 = True  #431 (line in Coconut source)
            if _coconut_match_check_9:  #431 (line in Coconut source)
                x = _coconut_match_set_name_x  #431 (line in Coconut source)
                y = _coconut_match_set_name_y  #431 (line in Coconut source)

                return _coconut_tail_call_of(_each)(commonPrefix, x, y)  #431 (line in Coconut source)

        if not _coconut_match_check_9:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #432 (line in Coconut source)
                if not _coconut_match_kwargs:  #432 (line in Coconut source)
                    _coconut_match_check_9 = True  #432 (line in Coconut source)
            if _coconut_match_check_9:  #432 (line in Coconut source)
                x = _coconut_match_set_name_x  #432 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("LeftGCDMonoid", x)  #432 (line in Coconut source)



        if not _coconut_match_check_9:  #420 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def commonPrefix[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_5)  #420 (line in Coconut source)




if TYPE_CHECKING:  #435 (line in Coconut source)
    _coconut_typevar_M_31 = _coconut.typing.TypeVar("_coconut_typevar_M_31", infer_variance=True)  #435 (line in Coconut source)
    @_coconut_tco  #435 (line in Coconut source)
    def commonSuffix(x: _coconut_typevar_M_31, y: _coconut_typevar_M_31) -> _coconut_typevar_M_31:  #435 (line in Coconut source)
        """
    commonSuffix :: RightGCDMonoid m => m -> m -> m
    -- the longest suffix that both have
    """  #435 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #441 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #442 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #441 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  #441 (line in Coconut source)
            return (asTypeOf)(mempty, y)  #441 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #442 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_12):  #442 (line in Coconut source)
            return (asTypeOf)(mempty, x)  #442 (line in Coconut source)
        if (defines)(x, "__commonSuffix__"):  #443 (line in Coconut source)
            return method(x, "__commonSuffix__")(y)  #443 (line in Coconut source)
        _coconut_case_x_16 = _coconut_sentinel  #444 (line in Coconut source)
        if (defines)(_coconut_case_x_16, "__gcdMonoid__"):  #444 (line in Coconut source)
            return method(_coconut_case_x_16, "__gcdMonoid__")(y)  #444 (line in Coconut source)
        if _coconut.bool():  #445 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #445 (line in Coconut source)
            return _coconut_case_x_17  #445 (line in Coconut source)
        if _coconut.bool():  #446 (line in Coconut source)
            _coconut_case_x_18 = _coconut_sentinel  #446 (line in Coconut source)
            return _each(commonSuffix, _coconut_case_x_18, y)  #446 (line in Coconut source)
        _coconut_case_x_19 = _coconut_sentinel  #447 (line in Coconut source)
        return noInstance("RightGCDMonoid", _coconut_case_x_19)  #447 (line in Coconut source)


else:  #435 (line in Coconut source)
    @_coconut_tco  #435 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #435 (line in Coconut source)
    def commonSuffix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #435 (line in Coconut source)
        """
    commonSuffix :: RightGCDMonoid m => m -> m -> m
    -- the longest suffix that both have
    """  #435 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #435 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #435 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #435 (line in Coconut source)
        if not _coconut_match_check_10:  #441 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #441 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #441 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #441 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_74, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #441 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_75  #441 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_10 = True  #441 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #441 (line in Coconut source)
                        _coconut_match_check_10 = None  #441 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_74, Mempty, 'Mempty', 0, ())  #441 (line in Coconut source)
            if _coconut_match_check_10:  #441 (line in Coconut source)
                y = _coconut_match_set_name_y  #441 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mempty, y)  #441 (line in Coconut source)

        if not _coconut_match_check_10:  #442 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #442 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #442 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #442 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1]  #442 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #442 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_fields(_coconut_match_temp_77, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #442 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #442 (line in Coconut source)
                        if not _coconut_match_kwargs:  #442 (line in Coconut source)
                            _coconut_match_check_10 = True  #442 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_78 is None:  #442 (line in Coconut source)
                        _coconut_match_check_10 = None  #442 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_77, Mempty, 'Mempty', 0, ())  #442 (line in Coconut source)
            if _coconut_match_check_10:  #442 (line in Coconut source)
                x = _coconut_match_set_name_x  #442 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mempty, x)  #442 (line in Coconut source)

        if not _coconut_match_check_10:  #443 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #443 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #443 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #443 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #443 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_79  #443 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_80  #443 (line in Coconut source)
                if not _coconut_match_kwargs:  #443 (line in Coconut source)
                    _coconut_match_check_10 = True  #443 (line in Coconut source)
            if _coconut_match_check_10:  #443 (line in Coconut source)
                x = _coconut_match_set_name_x  #443 (line in Coconut source)
                y = _coconut_match_set_name_y  #443 (line in Coconut source)
                if (defines)(x, "__commonSuffix__"):  #443 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__commonSuffix__"))(y)  #443 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    _coconut_match_check_10 = False  #443 (line in Coconut source)

        if not _coconut_match_check_10:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #444 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #444 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #444 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #444 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_81  #444 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_82  #444 (line in Coconut source)
                if not _coconut_match_kwargs:  #444 (line in Coconut source)
                    _coconut_match_check_10 = True  #444 (line in Coconut source)
            if _coconut_match_check_10:  #444 (line in Coconut source)
                x = _coconut_match_set_name_x  #444 (line in Coconut source)
                y = _coconut_match_set_name_y  #444 (line in Coconut source)
                if (defines)(x, "__gcdMonoid__"):  #444 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__gcdMonoid__"))(y)  #444 (line in Coconut source)
                else:  #444 (line in Coconut source)
                    _coconut_match_check_10 = False  #444 (line in Coconut source)

        if not _coconut_match_check_10:  #445 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #445 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #445 (line in Coconut source)
                if (_is_unit)(_coconut_match_args[0]):  #445 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                        _coconut_match_check_10 = True  #445 (line in Coconut source)
            if _coconut_match_check_10:  #445 (line in Coconut source)
                x = _coconut_match_set_name_x  #445 (line in Coconut source)

                return x  #445 (line in Coconut source)

        if not _coconut_match_check_10:  #446 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #446 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #446 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #446 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_83):  #446 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #446 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #446 (line in Coconut source)
                    if not _coconut_match_kwargs:  #446 (line in Coconut source)
                        _coconut_match_check_10 = True  #446 (line in Coconut source)
            if _coconut_match_check_10:  #446 (line in Coconut source)
                x = _coconut_match_set_name_x  #446 (line in Coconut source)
                y = _coconut_match_set_name_y  #446 (line in Coconut source)

                return _coconut_tail_call_of(_each)(commonSuffix, x, y)  #446 (line in Coconut source)

        if not _coconut_match_check_10:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #447 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #447 (line in Coconut source)
                if not _coconut_match_kwargs:  #447 (line in Coconut source)
                    _coconut_match_check_10 = True  #447 (line in Coconut source)
            if _coconut_match_check_10:  #447 (line in Coconut source)
                x = _coconut_match_set_name_x  #447 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("RightGCDMonoid", x)  #447 (line in Coconut source)



        if not _coconut_match_check_10:  #435 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def commonSuffix[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_6)  #435 (line in Coconut source)




_coconut_typevar_M_32 = _coconut.typing.TypeVar("_coconut_typevar_M_32", infer_variance=True)  #450 (line in Coconut source)

@_coconut_tco  #450 (line in Coconut source)
def _stripped(found: Maybe[_coconut_typevar_M_32]) -> _coconut_typevar_M_32:  #450 (line in Coconut source)
    _coconut_case_match_to_1 = found  #450 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #451 (line in Coconut source)
    if TYPE_CHECKING:  #451 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #451 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #451 (line in Coconut source)
        x = _coconut_sentinel  #451 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #451 (line in Coconut source)
        _coconut_match_temp_85 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #451 (line in Coconut source)
        if _coconut_match_temp_85 is not None:  #451 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_85[0]  #451 (line in Coconut source)
            _coconut_case_match_check_1 = True  #451 (line in Coconut source)
    if _coconut_case_match_check_1:  #451 (line in Coconut source)
        x = _coconut_match_set_name_x  #451 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #451 (line in Coconut source)
        return x  #451 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #452 (line in Coconut source)
        if TYPE_CHECKING:  #452 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #452 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #452 (line in Coconut source)
            _coconut_match_temp_86 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #452 (line in Coconut source)
            if _coconut_match_temp_86 is not None:  #452 (line in Coconut source)
                _coconut_case_match_check_1 = True  #452 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #452 (line in Coconut source)
            return _coconut_tail_call_of(error)("stripPrefix or stripSuffix: a common part isn't a part")  #452 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #450 (line in Coconut source)
        if TYPE_CHECKING:  #450 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #450 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #450 (line in Coconut source)
                _coconut.match_already_handled()  #450 (line in Coconut source)
            else:  #450 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #450 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #450 (line in Coconut source)

    raise _coconut_MatchError('def _stripped[M](found: Maybe[M]) -> M = match found:', _coconut_case_match_to_1)  #450 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stripped)  #450 (line in Coconut source)


_coconut_typevar_M_33 = _coconut.typing.TypeVar("_coconut_typevar_M_33", infer_variance=True)  #455 (line in Coconut source)

def stripCommonPrefix(x: _coconut_typevar_M_33, y: _coconut_typevar_M_33) -> (_coconut.typing.Tuple[_coconut_typevar_M_33, _coconut_typevar_M_33, _coconut_typevar_M_33]):  #455 (line in Coconut source)
    """
    stripCommonPrefix :: LeftGCDMonoid m => m -> m -> (m, m, m)
    -- the longest prefix that both have, and what's after it in each
    """  #459 (line in Coconut source)
    _coconut_where_prefix_0 = commonPrefix(x, y)  #461 (line in Coconut source)


    return (_coconut_where_prefix_0, _stripped(stripPrefix(_coconut_where_prefix_0, x)), _stripped(stripPrefix(_coconut_where_prefix_0, y)))  #460 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripCommonPrefix)  #455 (line in Coconut source)


_coconut_typevar_M_34 = _coconut.typing.TypeVar("_coconut_typevar_M_34", infer_variance=True)  #464 (line in Coconut source)

def stripCommonSuffix(x: _coconut_typevar_M_34, y: _coconut_typevar_M_34) -> (_coconut.typing.Tuple[_coconut_typevar_M_34, _coconut_typevar_M_34, _coconut_typevar_M_34]):  #464 (line in Coconut source)
    """
    stripCommonSuffix :: RightGCDMonoid m => m -> m -> (m, m, m)
    -- what's before the longest suffix that both have in each, and that suffix
    """  #468 (line in Coconut source)
    _coconut_where_suffix_0 = commonSuffix(x, y)  #470 (line in Coconut source)


    return (_stripped(stripSuffix(_coconut_where_suffix_0, x)), _stripped(stripSuffix(_coconut_where_suffix_0, y)), _coconut_where_suffix_0)  #469 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripCommonSuffix)  #464 (line in Coconut source)


if TYPE_CHECKING:  #473 (line in Coconut source)
    _coconut_typevar_M_35 = _coconut.typing.TypeVar("_coconut_typevar_M_35", infer_variance=True)  #473 (line in Coconut source)
    @_coconut_tco  #473 (line in Coconut source)
    def gcd(x: _coconut_typevar_M_35, y: _coconut_typevar_M_35) -> _coconut_typevar_M_35:  #473 (line in Coconut source)
        """
    gcd :: GCDMonoid m => m -> m -> m
    -- the most that's in both, for a commutative Monoid
    """  #473 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #479 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #480 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #479 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_13):  #479 (line in Coconut source)
            return (asTypeOf)(mempty, y)  #479 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #480 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_14):  #480 (line in Coconut source)
            return (asTypeOf)(mempty, x)  #480 (line in Coconut source)
        if (defines)(x, "__gcdMonoid__"):  #481 (line in Coconut source)
            return method(x, "__gcdMonoid__")(y)  #481 (line in Coconut source)
        if _coconut.bool():  #482 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #482 (line in Coconut source)
            return _coconut_case_x_20  #482 (line in Coconut source)
        if _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_x_21 = _coconut_sentinel  #483 (line in Coconut source)
            return _each(gcd, _coconut_case_x_21, y)  #483 (line in Coconut source)
        _coconut_case_x_22 = _coconut_sentinel  #484 (line in Coconut source)
        return noInstance("GCDMonoid", _coconut_case_x_22)  #484 (line in Coconut source)


# Data.Monoid.LCM:


else:  #473 (line in Coconut source)
    @_coconut_tco  #473 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #473 (line in Coconut source)
    def gcd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #473 (line in Coconut source)
        """
    gcd :: GCDMonoid m => m -> m -> m
    -- the most that's in both, for a commutative Monoid
    """  #473 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #473 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #473 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #473 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #473 (line in Coconut source)
        if not _coconut_match_check_11:  #479 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #479 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #479 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #479 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #479 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_87, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #479 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_88  #479 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #479 (line in Coconut source)
                        if not _coconut_match_kwargs:  #479 (line in Coconut source)
                            _coconut_match_check_11 = True  #479 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_89 is None:  #479 (line in Coconut source)
                        _coconut_match_check_11 = None  #479 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_87, Mempty, 'Mempty', 0, ())  #479 (line in Coconut source)
            if _coconut_match_check_11:  #479 (line in Coconut source)
                y = _coconut_match_set_name_y  #479 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mempty, y)  #479 (line in Coconut source)

        if not _coconut_match_check_11:  #480 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #480 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #480 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #480 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1]  #480 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #480 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #480 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #480 (line in Coconut source)
                        if not _coconut_match_kwargs:  #480 (line in Coconut source)
                            _coconut_match_check_11 = True  #480 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #480 (line in Coconut source)
                        _coconut_match_check_11 = None  #480 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_90, Mempty, 'Mempty', 0, ())  #480 (line in Coconut source)
            if _coconut_match_check_11:  #480 (line in Coconut source)
                x = _coconut_match_set_name_x  #480 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mempty, x)  #480 (line in Coconut source)

        if not _coconut_match_check_11:  #481 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #481 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #481 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #481 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #481 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_92  #481 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_93  #481 (line in Coconut source)
                if not _coconut_match_kwargs:  #481 (line in Coconut source)
                    _coconut_match_check_11 = True  #481 (line in Coconut source)
            if _coconut_match_check_11:  #481 (line in Coconut source)
                x = _coconut_match_set_name_x  #481 (line in Coconut source)
                y = _coconut_match_set_name_y  #481 (line in Coconut source)
                if (defines)(x, "__gcdMonoid__"):  #481 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__gcdMonoid__"))(y)  #481 (line in Coconut source)
                else:  #481 (line in Coconut source)
                    _coconut_match_check_11 = False  #481 (line in Coconut source)

        if not _coconut_match_check_11:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #482 (line in Coconut source)
                if (_is_unit)(_coconut_match_args[0]):  #482 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_11 = True  #482 (line in Coconut source)
            if _coconut_match_check_11:  #482 (line in Coconut source)
                x = _coconut_match_set_name_x  #482 (line in Coconut source)

                return x  #482 (line in Coconut source)

        if not _coconut_match_check_11:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #483 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #483 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_94):  #483 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_94  #483 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_95  #483 (line in Coconut source)
                    if not _coconut_match_kwargs:  #483 (line in Coconut source)
                        _coconut_match_check_11 = True  #483 (line in Coconut source)
            if _coconut_match_check_11:  #483 (line in Coconut source)
                x = _coconut_match_set_name_x  #483 (line in Coconut source)
                y = _coconut_match_set_name_y  #483 (line in Coconut source)

                return _coconut_tail_call_of(_each)(gcd, x, y)  #483 (line in Coconut source)

        if not _coconut_match_check_11:  #484 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #484 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #484 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #484 (line in Coconut source)
                if not _coconut_match_kwargs:  #484 (line in Coconut source)
                    _coconut_match_check_11 = True  #484 (line in Coconut source)
            if _coconut_match_check_11:  #484 (line in Coconut source)
                x = _coconut_match_set_name_x  #484 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("GCDMonoid", x)  #484 (line in Coconut source)






        if not _coconut_match_check_11:  #473 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gcd[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_7)  #473 (line in Coconut source)




if TYPE_CHECKING:  #490 (line in Coconut source)
    _coconut_typevar_M_36 = _coconut.typing.TypeVar("_coconut_typevar_M_36", infer_variance=True)  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def lcm(x: _coconut_typevar_M_36, y: _coconut_typevar_M_36) -> _coconut_typevar_M_36:  #490 (line in Coconut source)
        """
    lcm :: LCMMonoid m => m -> m -> m
    -- the least that has both in it, for a commutative Monoid
    """  #490 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #496 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #497 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #496 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_15):  #496 (line in Coconut source)
            return y  #496 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #497 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_16):  #497 (line in Coconut source)
            return x  #497 (line in Coconut source)
        if (defines)(x, "__lcmMonoid__"):  #498 (line in Coconut source)
            return method(x, "__lcmMonoid__")(y)  #498 (line in Coconut source)
        if _coconut.bool():  #499 (line in Coconut source)
            _coconut_case_x_23 = _coconut_sentinel  #499 (line in Coconut source)
            return _coconut_case_x_23  #499 (line in Coconut source)
        if _coconut.bool():  #500 (line in Coconut source)
            _coconut_case_x_24 = _coconut_sentinel  #500 (line in Coconut source)
            return _each(lcm, _coconut_case_x_24, y)  #500 (line in Coconut source)
        _coconut_case_x_25 = _coconut_sentinel  #501 (line in Coconut source)
        return noInstance("LCMMonoid", _coconut_case_x_25)  #501 (line in Coconut source)


# Data.Monoid.Monus:


else:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #490 (line in Coconut source)
    def lcm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)
        """
    lcm :: LCMMonoid m => m -> m -> m
    -- the least that has both in it, for a commutative Monoid
    """  #490 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #490 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #490 (line in Coconut source)
        if not _coconut_match_check_12:  #496 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #496 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0]  #496 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #496 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #496 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_fields(_coconut_match_temp_96, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #496 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_97  #496 (line in Coconut source)
                    if _coconut_match_temp_98 is not None:  #496 (line in Coconut source)
                        if not _coconut_match_kwargs:  #496 (line in Coconut source)
                            _coconut_match_check_12 = True  #496 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_98 is None:  #496 (line in Coconut source)
                        _coconut_match_check_12 = None  #496 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_96, Mempty, 'Mempty', 0, ())  #496 (line in Coconut source)
            if _coconut_match_check_12:  #496 (line in Coconut source)
                y = _coconut_match_set_name_y  #496 (line in Coconut source)

                return y  #496 (line in Coconut source)

        if not _coconut_match_check_12:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #497 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #497 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1]  #497 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #497 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #497 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #497 (line in Coconut source)
                        if not _coconut_match_kwargs:  #497 (line in Coconut source)
                            _coconut_match_check_12 = True  #497 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_100 is None:  #497 (line in Coconut source)
                        _coconut_match_check_12 = None  #497 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_99, Mempty, 'Mempty', 0, ())  #497 (line in Coconut source)
            if _coconut_match_check_12:  #497 (line in Coconut source)
                x = _coconut_match_set_name_x  #497 (line in Coconut source)

                return x  #497 (line in Coconut source)

        if not _coconut_match_check_12:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #498 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #498 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_101  #498 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_102  #498 (line in Coconut source)
                if not _coconut_match_kwargs:  #498 (line in Coconut source)
                    _coconut_match_check_12 = True  #498 (line in Coconut source)
            if _coconut_match_check_12:  #498 (line in Coconut source)
                x = _coconut_match_set_name_x  #498 (line in Coconut source)
                y = _coconut_match_set_name_y  #498 (line in Coconut source)
                if (defines)(x, "__lcmMonoid__"):  #498 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__lcmMonoid__"))(y)  #498 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut_match_check_12 = False  #498 (line in Coconut source)

        if not _coconut_match_check_12:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #499 (line in Coconut source)
                if (_is_unit)(_coconut_match_args[0]):  #499 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #499 (line in Coconut source)
                    if not _coconut_match_kwargs:  #499 (line in Coconut source)
                        _coconut_match_check_12 = True  #499 (line in Coconut source)
            if _coconut_match_check_12:  #499 (line in Coconut source)
                x = _coconut_match_set_name_x  #499 (line in Coconut source)

                return x  #499 (line in Coconut source)

        if not _coconut_match_check_12:  #500 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #500 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #500 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #500 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #500 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_103):  #500 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_103  #500 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_104  #500 (line in Coconut source)
                    if not _coconut_match_kwargs:  #500 (line in Coconut source)
                        _coconut_match_check_12 = True  #500 (line in Coconut source)
            if _coconut_match_check_12:  #500 (line in Coconut source)
                x = _coconut_match_set_name_x  #500 (line in Coconut source)
                y = _coconut_match_set_name_y  #500 (line in Coconut source)

                return _coconut_tail_call_of(_each)(lcm, x, y)  #500 (line in Coconut source)

        if not _coconut_match_check_12:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #501 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #501 (line in Coconut source)
                if not _coconut_match_kwargs:  #501 (line in Coconut source)
                    _coconut_match_check_12 = True  #501 (line in Coconut source)
            if _coconut_match_check_12:  #501 (line in Coconut source)
                x = _coconut_match_set_name_x  #501 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("LCMMonoid", x)  #501 (line in Coconut source)






        if not _coconut_match_check_12:  #490 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lcm[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_8)  #490 (line in Coconut source)




if TYPE_CHECKING:  #507 (line in Coconut source)
    _coconut_typevar_M_37 = _coconut.typing.TypeVar("_coconut_typevar_M_37", infer_variance=True)  #507 (line in Coconut source)
    @_coconut_tco  #507 (line in Coconut source)
    def monus(x: _coconut_typevar_M_37, y: _coconut_typevar_M_37) -> _coconut_typevar_M_37:  #507 (line in Coconut source)
        """
    monus :: Monus m => m -> m -> m
    monus = (<\\>)
    -- the first argument, without whatever is in the second
    """  #507 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #514 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #514 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_17):  #514 (line in Coconut source)
            return x  #514 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #515 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_18):  #515 (line in Coconut source)
            return (asTypeOf)(mempty, y)  #515 (line in Coconut source)
        if (defines)(x, "__monus__"):  #516 (line in Coconut source)
            return method(x, "__monus__")(y)  #516 (line in Coconut source)
        if _coconut.bool():  #517 (line in Coconut source)
            _coconut_case_x_26 = _coconut_sentinel  #517 (line in Coconut source)
            return _coconut_case_x_26  #517 (line in Coconut source)
        if _coconut.bool():  #518 (line in Coconut source)
            _coconut_case_x_27 = _coconut_sentinel  #518 (line in Coconut source)
            return _each(monus, _coconut_case_x_27, y)  #518 (line in Coconut source)
        _coconut_case_x_28 = _coconut_sentinel  #519 (line in Coconut source)
        return noInstance("Monus", _coconut_case_x_28)  #519 (line in Coconut source)


else:  #507 (line in Coconut source)
    @_coconut_tco  #507 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #507 (line in Coconut source)
    def monus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #507 (line in Coconut source)
        """
    monus :: Monus m => m -> m -> m
    monus = (<\\>)
    -- the first argument, without whatever is in the second
    """  #507 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #507 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #507 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #507 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #507 (line in Coconut source)
        if not _coconut_match_check_13:  #514 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #514 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #514 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[1]  #514 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #514 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_fields(_coconut_match_temp_105, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #514 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #514 (line in Coconut source)
                        if not _coconut_match_kwargs:  #514 (line in Coconut source)
                            _coconut_match_check_13 = True  #514 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_106 is None:  #514 (line in Coconut source)
                        _coconut_match_check_13 = None  #514 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_105, Mempty, 'Mempty', 0, ())  #514 (line in Coconut source)
            if _coconut_match_check_13:  #514 (line in Coconut source)
                x = _coconut_match_set_name_x  #514 (line in Coconut source)

                return x  #514 (line in Coconut source)

        if not _coconut_match_check_13:  #515 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #515 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #515 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_107, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #515 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_107, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #515 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #515 (line in Coconut source)
                        if not _coconut_match_kwargs:  #515 (line in Coconut source)
                            _coconut_match_check_13 = True  #515 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_109 is None:  #515 (line in Coconut source)
                        _coconut_match_check_13 = None  #515 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_107, Mempty, 'Mempty', 0, ())  #515 (line in Coconut source)
            if _coconut_match_check_13:  #515 (line in Coconut source)
                y = _coconut_match_set_name_y  #515 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mempty, y)  #515 (line in Coconut source)

        if not _coconut_match_check_13:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #516 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #516 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #516 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #516 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_110  #516 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_111  #516 (line in Coconut source)
                if not _coconut_match_kwargs:  #516 (line in Coconut source)
                    _coconut_match_check_13 = True  #516 (line in Coconut source)
            if _coconut_match_check_13:  #516 (line in Coconut source)
                x = _coconut_match_set_name_x  #516 (line in Coconut source)
                y = _coconut_match_set_name_y  #516 (line in Coconut source)
                if (defines)(x, "__monus__"):  #516 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__monus__"))(y)  #516 (line in Coconut source)
                else:  #516 (line in Coconut source)
                    _coconut_match_check_13 = False  #516 (line in Coconut source)

        if not _coconut_match_check_13:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #517 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                if (_is_unit)(_coconut_match_args[0]):  #517 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #517 (line in Coconut source)
                    if not _coconut_match_kwargs:  #517 (line in Coconut source)
                        _coconut_match_check_13 = True  #517 (line in Coconut source)
            if _coconut_match_check_13:  #517 (line in Coconut source)
                x = _coconut_match_set_name_x  #517 (line in Coconut source)

                return x  #517 (line in Coconut source)

        if not _coconut_match_check_13:  #518 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #518 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #518 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #518 (line in Coconut source)
                if (_is_tuple)(_coconut_match_temp_112):  #518 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_112  #518 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_113  #518 (line in Coconut source)
                    if not _coconut_match_kwargs:  #518 (line in Coconut source)
                        _coconut_match_check_13 = True  #518 (line in Coconut source)
            if _coconut_match_check_13:  #518 (line in Coconut source)
                x = _coconut_match_set_name_x  #518 (line in Coconut source)
                y = _coconut_match_set_name_y  #518 (line in Coconut source)

                return _coconut_tail_call_of(_each)(monus, x, y)  #518 (line in Coconut source)

        if not _coconut_match_check_13:  #519 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #519 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #519 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #519 (line in Coconut source)
                if not _coconut_match_kwargs:  #519 (line in Coconut source)
                    _coconut_match_check_13 = True  #519 (line in Coconut source)
            if _coconut_match_check_13:  #519 (line in Coconut source)
                x = _coconut_match_set_name_x  #519 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monus", x)  #519 (line in Coconut source)



        if not _coconut_match_check_13:  #507 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def monus[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_9)  #507 (line in Coconut source)




if TYPE_CHECKING:  #522 (line in Coconut source)
    _coconut_typevar_M_38 = _coconut.typing.TypeVar("_coconut_typevar_M_38", infer_variance=True)  #522 (line in Coconut source)
    @_coconut_tco  #522 (line in Coconut source)
    def stripOverlap(x: _coconut_typevar_M_38, y: _coconut_typevar_M_38) -> (_coconut.typing.Tuple[_coconut_typevar_M_38, _coconut_typevar_M_38, _coconut_typevar_M_38]):  #522 (line in Coconut source)
        """
    stripOverlap :: OverlappingGCDMonoid m => m -> m -> (m, m, m)
    -- the first argument without its overlap with the second, the longest suffix of it
    --  that the second one starts with; that overlap; and the second without it
    """  #522 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #532 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #529 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_19):  #530 (line in Coconut source)
            return (stripOverlap(x, (asTypeOf)(mempty, x)) if not (isinstance)  #530 (line in Coconut source)
                (x, Mempty) else  #529 (line in Coconut source)
                (x, x, x))  #530 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #532 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_20):  #532 (line in Coconut source)
            return stripOverlap((asTypeOf)(mempty, y), y)  #532 (line in Coconut source)
        if (defines)(x, "__stripOverlap__"):  #533 (line in Coconut source)
            return method(x, "__stripOverlap__")(y)  #533 (line in Coconut source)
        _coconut_case_x_29 = _coconut_sentinel  #534 (line in Coconut source)
        if (defines)(_coconut_case_x_29, "__monus__"):  #534 (line in Coconut source)
            return (monus(_coconut_case_x_29, y), gcd(_coconut_case_x_29, y), monus(y, _coconut_case_x_29))  #534 (line in Coconut source)
        if _coconut.bool():  #535 (line in Coconut source)
            _coconut_case_x_30 = _coconut_sentinel  #535 (line in Coconut source)
            return (_coconut_case_x_30, _coconut_case_x_30, _coconut_case_x_30)  #535 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_x_31 = _coconut_sentinel  #536 (line in Coconut source)
            return (_transposed)(3, _each(stripOverlap, _coconut_case_x_31, y))  #536 (line in Coconut source)
        _coconut_case_x_32 = _coconut_sentinel  #537 (line in Coconut source)
        return noInstance("OverlappingGCDMonoid", _coconut_case_x_32)  #537 (line in Coconut source)


else:  #522 (line in Coconut source)
    @_coconut_tco  #522 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #522 (line in Coconut source)
    def stripOverlap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #522 (line in Coconut source)
        """
    stripOverlap :: OverlappingGCDMonoid m => m -> m -> (m, m, m)
    -- the first argument without its overlap with the second, the longest suffix of it
    --  that the second one starts with; that overlap; and the second without it
    """  #522 (line in Coconut source)
        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #522 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #522 (line in Coconut source)
        while True:  #522 (line in Coconut source)

            _coconut_match_check_14 = False  # type: _coconut.bool  #522 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #522 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #522 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #522 (line in Coconut source)
            if not _coconut_match_check_14:  #529 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #529 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1]  #529 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_114, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #529 (line in Coconut source)
                        _coconut_match_temp_115 = _coconut_match_fields(_coconut_match_temp_114, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #529 (line in Coconut source)
                        if _coconut_match_temp_115 is not None:  #529 (line in Coconut source)
                            if not _coconut_match_kwargs:  #529 (line in Coconut source)
                                _coconut_match_check_14 = True  #529 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_115 is None:  #529 (line in Coconut source)
                            _coconut_match_check_14 = None  #529 (line in Coconut source)
                            _coconut_match_left_out_10 = (_coconut_match_temp_114, Mempty, 'Mempty', 0, ())  #529 (line in Coconut source)
                if _coconut_match_check_14:  #529 (line in Coconut source)
                    x = _coconut_match_set_name_x  #529 (line in Coconut source)

                    if not (isinstance)(x, Mempty):  #530 (line in Coconut source)
                        try:  #530 (line in Coconut source)
                            _coconut_tre_check_0 = stripOverlap is _coconut_recursive_func_4  #530 (line in Coconut source)
                        except _coconut.NameError:  #530 (line in Coconut source)
                            _coconut_tre_check_0 = False  #530 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #530 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(x,  #529 (line in Coconut source)
                                (asTypeOf)(mempty, x))  #530 (line in Coconut source)
                            continue  #529 (line in Coconut source)
                        else:  #530 (line in Coconut source)
                            return _coconut_tail_call_of(stripOverlap)(x, (asTypeOf)(mempty, x))  #530 (line in Coconut source)
                    return (x, x, x)  #530 (line in Coconut source)

            if not _coconut_match_check_14:  #532 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #532 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[0]  #532 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #532 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_116, Mempty if TYPE_CHECKING or _coconut_type(Mempty) is _coconut_type else _coconut_checkable(Mempty)):  #532 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut_match_fields(_coconut_match_temp_116, Mempty, 'Mempty', 0)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_117  #532 (line in Coconut source)
                        if _coconut_match_temp_118 is not None:  #532 (line in Coconut source)
                            if not _coconut_match_kwargs:  #532 (line in Coconut source)
                                _coconut_match_check_14 = True  #532 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_118 is None:  #532 (line in Coconut source)
                            _coconut_match_check_14 = None  #532 (line in Coconut source)
                            _coconut_match_left_out_10 = (_coconut_match_temp_116, Mempty, 'Mempty', 0, ())  #532 (line in Coconut source)
                if _coconut_match_check_14:  #532 (line in Coconut source)
                    y = _coconut_match_set_name_y  #532 (line in Coconut source)

                    try:  #532 (line in Coconut source)
                        _coconut_tre_check_0 = stripOverlap is _coconut_recursive_func_4  #532 (line in Coconut source)
                    except _coconut.NameError:  #532 (line in Coconut source)
                        _coconut_tre_check_0 = False  #532 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #532 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3((asTypeOf)(mempty, y), y)  #532 (line in Coconut source)
                        continue  #532 (line in Coconut source)
                    else:  #532 (line in Coconut source)
                        return _coconut_tail_call_of(stripOverlap)((asTypeOf)(mempty, y), y)  #532 (line in Coconut source)


            if not _coconut_match_check_14:  #533 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #533 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #533 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #533 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #533 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_119  #533 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_120  #533 (line in Coconut source)
                    if not _coconut_match_kwargs:  #533 (line in Coconut source)
                        _coconut_match_check_14 = True  #533 (line in Coconut source)
                if _coconut_match_check_14:  #533 (line in Coconut source)
                    x = _coconut_match_set_name_x  #533 (line in Coconut source)
                    y = _coconut_match_set_name_y  #533 (line in Coconut source)
                    if (defines)(x, "__stripOverlap__"):  #533 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__stripOverlap__"))(y)  #533 (line in Coconut source)
                    else:  #533 (line in Coconut source)
                        _coconut_match_check_14 = False  #533 (line in Coconut source)

            if not _coconut_match_check_14:  #534 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #534 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #534 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #534 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #534 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_121  #534 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_122  #534 (line in Coconut source)
                    if not _coconut_match_kwargs:  #534 (line in Coconut source)
                        _coconut_match_check_14 = True  #534 (line in Coconut source)
                if _coconut_match_check_14:  #534 (line in Coconut source)
                    x = _coconut_match_set_name_x  #534 (line in Coconut source)
                    y = _coconut_match_set_name_y  #534 (line in Coconut source)
                    if (defines)(x, "__monus__"):  #534 (line in Coconut source)

                        return (monus(x, y), gcd(x, y), monus(y, x))  #534 (line in Coconut source)
                    else:  #534 (line in Coconut source)
                        _coconut_match_check_14 = False  #534 (line in Coconut source)

            if not _coconut_match_check_14:  #535 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #535 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #535 (line in Coconut source)
                    if (_is_unit)(_coconut_match_args[0]):  #535 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_14 = True  #535 (line in Coconut source)
                if _coconut_match_check_14:  #535 (line in Coconut source)
                    x = _coconut_match_set_name_x  #535 (line in Coconut source)

                    return (x, x, x)  #535 (line in Coconut source)

            if not _coconut_match_check_14:  #536 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #536 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #536 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #536 (line in Coconut source)
                    if (_is_tuple)(_coconut_match_temp_123):  #536 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_123  #536 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_124  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_14 = True  #536 (line in Coconut source)
                if _coconut_match_check_14:  #536 (line in Coconut source)
                    x = _coconut_match_set_name_x  #536 (line in Coconut source)
                    y = _coconut_match_set_name_y  #536 (line in Coconut source)

                    return _coconut_tail_call_of((_transposed))(3, _each(stripOverlap, x, y))  #536 (line in Coconut source)

            if not _coconut_match_check_14:  #537 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #537 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #537 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #537 (line in Coconut source)
                    if not _coconut_match_kwargs:  #537 (line in Coconut source)
                        _coconut_match_check_14 = True  #537 (line in Coconut source)
                if _coconut_match_check_14:  #537 (line in Coconut source)
                    x = _coconut_match_set_name_x  #537 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("OverlappingGCDMonoid", x)  #537 (line in Coconut source)



            if not _coconut_match_check_14:  #522 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def stripOverlap[M]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_14 is None and _coconut_match_left_out_10)  #522 (line in Coconut source)
            return None  #522 (line in Coconut source)

    _coconut_recursive_func_4 = stripOverlap  #522 (line in Coconut source)



_coconut_typevar_M_39 = _coconut.typing.TypeVar("_coconut_typevar_M_39", infer_variance=True)  #540 (line in Coconut source)

def overlap(x: _coconut_typevar_M_39, y: _coconut_typevar_M_39) -> _coconut_typevar_M_39:  #540 (line in Coconut source)
    """
    overlap :: OverlappingGCDMonoid m => m -> m -> m
    -- the longest suffix of the first argument that the second one starts with
    """  #544 (line in Coconut source)
    return stripOverlap(x, y)[1]  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlap)  #540 (line in Coconut source)


_coconut_typevar_M_40 = _coconut.typing.TypeVar("_coconut_typevar_M_40", infer_variance=True)  #548 (line in Coconut source)

def stripPrefixOverlap(x: _coconut_typevar_M_40, y: _coconut_typevar_M_40) -> _coconut_typevar_M_40:  #548 (line in Coconut source)
    """
    stripPrefixOverlap :: OverlappingGCDMonoid m => m -> m -> m
    -- the second argument, without what it starts with that the first one ends with
    """  #552 (line in Coconut source)
    return stripOverlap(x, y)[2]  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefixOverlap)  #548 (line in Coconut source)


_coconut_typevar_M_41 = _coconut.typing.TypeVar("_coconut_typevar_M_41", infer_variance=True)  #556 (line in Coconut source)

def stripSuffixOverlap(x: _coconut_typevar_M_41, y: _coconut_typevar_M_41) -> _coconut_typevar_M_41:  #556 (line in Coconut source)
    """
    stripSuffixOverlap :: OverlappingGCDMonoid m => m -> m -> m
    -- the second argument, without what it ends with that the first one starts with
    """  #560 (line in Coconut source)
    return stripOverlap(y, x)[0]  #561 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffixOverlap)  #556 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def _cut(x: T.Any, i: _coconut.typing.Optional[int], j: _coconut.typing.Optional[int]) -> T.Any:  #567 (line in Coconut source)
    """x[i:j], of the same type as x."""  #568 (line in Coconut source)
    _coconut_where_part_0 = x[i:j]  #570 (line in Coconut source)


    if type(_coconut_where_part_0) is type(x):  #569 (line in Coconut source)
        return _coconut_where_part_0  #569 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(x, _coconut_where_part_0)  #569 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #567 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def _shared(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> int:  #573 (line in Coconut source)
    """How many of the first items of two lists are the same."""  #574 (line in Coconut source)
    if TYPE_CHECKING:  #575 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #575 (line in Coconut source)
    else:  #575 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #575 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #575 (line in Coconut source)
            if TYPE_CHECKING:  #575 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #575 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #575 (line in Coconut source)
                x = _coconut_sentinel  #575 (line in Coconut source)
                y = _coconut_sentinel  #575 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #575 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #575 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #575 (line in Coconut source)
            _coconut_match_temp_125 = _coconut_match_args[0]  #575 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_125, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_125, _coconut.list) or _coconut.isinstance(_coconut_match_temp_125, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_125, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_125) == 2)):  #575 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #575 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_125[0]  #575 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_125[1]  #575 (line in Coconut source)
            if _coconut_match_kwargs:  #575 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #575 (line in Coconut source)
            x = _coconut_match_set_name_x  #575 (line in Coconut source)
            y = _coconut_match_set_name_y  #575 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_125, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_125, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_125, _coconut.str_like_types)):  #575 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #575 (line in Coconut source)
            return x == y  #575 (line in Coconut source)

    return _coconut_tail_call_of(_agreeing)((((lambda _coconut_lambda_arg_0: ([(x == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), zip(xs, ys))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shared)  #573 (line in Coconut source)


@instance(str, bytes, list, Seq)  #578 (line in Coconut source)
class _Sequences(list):  #579 (line in Coconut source)
    """Lists: the elements are the factors."""  #580 (line in Coconut source)
    def __null__(self) -> bool:  #581 (line in Coconut source)
        return len(self) == 0  #581 (line in Coconut source)


    def __length__(self) -> int:  #583 (line in Coconut source)
        return len(self)  #583 (line in Coconut source)


    @_coconut_tco  #585 (line in Coconut source)
    def __slice__(self, i: int, j: _coconut.typing.Optional[int]) -> T.Any:  #585 (line in Coconut source)
        return _coconut_tail_call_of(_cut)(self, i, j)  #585 (line in Coconut source)


    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  #587 (line in Coconut source)
        return [_cut(self, i, i + 1) for i in range(len(self))]  #587 (line in Coconut source)


    @_coconut_tco  #589 (line in Coconut source)
    def __stripPrefix__(self, x: T.Any) -> Maybe[T.Any]:  #589 (line in Coconut source)
        _coconut_where_n_3 = len(self)  #591 (line in Coconut source)

        if _coconut_where_n_3 <= len(x) and x[:_coconut_where_n_3] == self[:]:  #590 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_cut(x, _coconut_where_n_3, None))  #590 (line in Coconut source)
        return nothing  #590 (line in Coconut source)


    @_coconut_tco  #593 (line in Coconut source)
    def __stripSuffix__(self, x: T.Any) -> Maybe[T.Any]:  #593 (line in Coconut source)
        _coconut_where_k_1 = len(x) - len(self)  #595 (line in Coconut source)

        if _coconut_where_k_1 >= 0 and x[_coconut_where_k_1:] == self[:]:  #594 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_cut(x, 0, _coconut_where_k_1))  #594 (line in Coconut source)
        return nothing  #594 (line in Coconut source)


    @_coconut_tco  #597 (line in Coconut source)
    def __commonPrefix__(self, y: T.Any) -> T.Any:  #597 (line in Coconut source)
        return _coconut_tail_call_of(_cut)(self, 0, _shared(self, y))  #598 (line in Coconut source)


    @_coconut_tco  #600 (line in Coconut source)
    def __commonSuffix__(self, y: T.Any) -> T.Any:  #600 (line in Coconut source)
        _coconut_where_n_4 = _shared(reversed(self), reversed(y))  #602 (line in Coconut source)

        return _coconut_tail_call_of(_cut)(self, len(self) - _coconut_where_n_4, None)  #601 (line in Coconut source)


    def __stripOverlap__(self, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #604 (line in Coconut source)
        _coconut_where_n_5 = next(  #606 (line in Coconut source)
            (k  #607 (line in Coconut source)
            for k in range(min(len(self), len(y)), -1, -1)  #608 (line in Coconut source)
            if self[len(self) - k:] == y[:k]))  #609 (line in Coconut source)


        return (_cut(self, 0, len(self) - _coconut_where_n_5), _cut(y, 0, _coconut_where_n_5), _cut(y, _coconut_where_n_5, None))  #605 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #606 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #606 (line in Coconut source)

@instance(set, frozenset)  #613 (line in Coconut source)
class _Sets(frozenset):  #614 (line in Coconut source)
    """Sets, under union: the factors are their elements, in order."""  #615 (line in Coconut source)
    def __null__(self) -> bool:  #616 (line in Coconut source)
        return not self  #616 (line in Coconut source)


    def __length__(self) -> int:  #618 (line in Coconut source)
        return len(self)  #618 (line in Coconut source)


    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  #620 (line in Coconut source)
        return [type(self)((x,)) for x in sorted(self)]  #620 (line in Coconut source)


    @_coconut_tco  #622 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #622 (line in Coconut source)
        if y <= self:  #623 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self - y)  #623 (line in Coconut source)
        return nothing  #623 (line in Coconut source)


    def __monus__(self, y: T.Any) -> T.Any:  #625 (line in Coconut source)
        return self - y  #625 (line in Coconut source)


    def __gcdMonoid__(self, y: T.Any) -> T.Any:  #627 (line in Coconut source)
        return self & y  #627 (line in Coconut source)


    def __lcmMonoid__(self, y: T.Any) -> T.Any:  #629 (line in Coconut source)
        return self | y  #629 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #629 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #629 (line in Coconut source)

@_coconut_tco  #632 (line in Coconut source)
def _left_biased(x: T.Any, y: T.Any, name: str) -> T.Any:  #632 (line in Coconut source)
    """
    y, unless x is a type of map with its own mappend, such as MonoidalMap, since taking
    away what a left-biased union adds isn't the opposite of any other.
    """  #636 (line in Coconut source)
    if (defines)(x, "__mappend__"):  #637 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)(name, x)  #637 (line in Coconut source)
    return y  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_left_biased)  #632 (line in Coconut source)


@instance(dict, frozendict)  #640 (line in Coconut source)
class _Maps(dict):  #641 (line in Coconut source)
    """Maps, under left-biased union: the factors are their items, in the order of the keys."""  #642 (line in Coconut source)
    def __null__(self) -> bool:  #643 (line in Coconut source)
        return not self  #643 (line in Coconut source)


    def __length__(self) -> int:  #645 (line in Coconut source)
        return len(self)  #645 (line in Coconut source)


    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  #647 (line in Coconut source)
        return [rebuild(self, [(k, self[k]),]) for k in sorted(self)]  #648 (line in Coconut source)


    @_coconut_tco  #651 (line in Coconut source)
    def __stripPrefix__(self, x: T.Any) -> Maybe[T.Any]:  #651 (line in Coconut source)
        _coconut_where_ys_0 = _left_biased(self, x, "LeftReductive")  #656 (line in Coconut source)

        if all((k in _coconut_where_ys_0 and _coconut_where_ys_0[k] == v for k, v in self.items())):  #653 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_without(_coconut_where_ys_0, lambda k, _: k in self))  #652 (line in Coconut source)
        return nothing  #654 (line in Coconut source)


    @_coconut_tco  #658 (line in Coconut source)
    def __stripSuffix__(self, x: T.Any) -> Maybe[T.Any]:  #658 (line in Coconut source)
        _coconut_where_ys_1 = _left_biased(self, x, "RightReductive")  #663 (line in Coconut source)

        if all((k in _coconut_where_ys_1 for k in self)):  #660 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_without(_coconut_where_ys_1, lambda k, v: k in self and self[k] == v))  #659 (line in Coconut source)
        return nothing  #661 (line in Coconut source)


    @_coconut_tco  #665 (line in Coconut source)
    def __commonPrefix__(self, y: T.Any) -> T.Any:  #665 (line in Coconut source)
        _coconut_where_ys_2 = _left_biased(self, y, "LeftGCDMonoid")  #667 (line in Coconut source)

        return _coconut_tail_call_of(_without)(self, lambda k, v: k not in _coconut_where_ys_2 or _coconut_where_ys_2[k] != v)  #666 (line in Coconut source)


    def __stripOverlap__(self, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #669 (line in Coconut source)
        _coconut_where_ys_3 = _left_biased(self, y, "OverlappingGCDMonoid")  #674 (line in Coconut source)


        return (_without(self, lambda k, v: k in _coconut_where_ys_3 and _coconut_where_ys_3[k] == v),  #670 (line in Coconut source)
            _without(_coconut_where_ys_3, lambda k, _: k not in self),  #671 (line in Coconut source)
            _without(_coconut_where_ys_3, lambda k, _: k in self))  #672 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #674 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #674 (line in Coconut source)

@_coconut_tco  #677 (line in Coconut source)
def _without(x: T.Any, pred: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> T.Any:  #677 (line in Coconut source)
    """A map without the items that satisfy a predicate."""  #678 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(x, [(k, v) for k, v in x.items() if not pred(k, v)])  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #677 (line in Coconut source)


def _nonnegative(x: T.Any) -> T.Any:  #682 (line in Coconut source)
    """x, if it's a natural number, which is what a Sum or Product with a gcd has to hold."""  #683 (line in Coconut source)
    if x < 0:  #684 (line in Coconut source)
        raise ValueError(f"expected a natural number, but got {x!r}")  #685 (line in Coconut source)
    return x  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonnegative)  #682 (line in Coconut source)


def _sign(n: T.Any) -> T.Any:  #689 (line in Coconut source)
    return (n > 0) - (n < 0)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #689 (line in Coconut source)


@instance(Sum)  #692 (line in Coconut source)
class _Sum(Sum[T.Any]):  #693 (line in Coconut source)
    """
    Sums: the factors are ones (or minus ones). For what's only for natural numbers in
    Haskell, an int has to be one, but doesn't have to be a Natural.
    """  #697 (line in Coconut source)
    def __null__(self) -> bool:  #698 (line in Coconut source)
        return self.getSum == 0  #698 (line in Coconut source)


    def __length__(self) -> int:  #700 (line in Coconut source)
        return abs(int(self.getSum))  #700 (line in Coconut source)


    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  #702 (line in Coconut source)
        return ([Sum(_like(self.getSum, _sign(self.getSum))),] * abs(self.getSum))  #703 (line in Coconut source)


    @_coconut_tco  #706 (line in Coconut source)
    def __slice__(self, i: int, j: _coconut.typing.Optional[int]) -> T.Any:  #706 (line in Coconut source)
        return _coconut_tail_call_of(Sum)(  #706 (line in Coconut source)
            _like(self.getSum, _sign(self.getSum) * len(range(abs(self.getSum))[i:j])))  #707 (line in Coconut source)


    @_coconut_tco  #710 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #710 (line in Coconut source)
        return _coconut_tail_call_of(cancelAddition(self.getSum, y.getSum).__fmap__)(Sum)  #711 (line in Coconut source)


    @_coconut_tco  #713 (line in Coconut source)
    def __monus__(self, y: T.Any) -> T.Any:  #713 (line in Coconut source)
        _coconut_where_a_0, _coconut_where_b_0 = _nonnegative(self.getSum), _nonnegative(y.getSum)  #714 (line in Coconut source)

        return _coconut_tail_call_of(Sum)(_coconut_where_b_0 - _coconut_where_b_0 if _coconut_where_a_0 <= _coconut_where_b_0 else _coconut_where_a_0 - _coconut_where_b_0)  #713 (line in Coconut source)


    @_coconut_tco  #716 (line in Coconut source)
    def __gcdMonoid__(self, y: T.Any) -> T.Any:  #716 (line in Coconut source)
        return _coconut_tail_call_of(Sum)(min(_nonnegative(self.getSum), _nonnegative(y.getSum)))  #717 (line in Coconut source)


    @_coconut_tco  #719 (line in Coconut source)
    def __lcmMonoid__(self, y: T.Any) -> T.Any:  #719 (line in Coconut source)
        return _coconut_tail_call_of(Sum)(max(_nonnegative(self.getSum), _nonnegative(y.getSum)))  #720 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #720 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #720 (line in Coconut source)

@_coconut_tco  #723 (line in Coconut source)
def _like(x: T.Any, n: int) -> T.Any:  #723 (line in Coconut source)
    """n as a Natural, if x is one."""  #724 (line in Coconut source)
    if (isinstance)(x, Natural):  #725 (line in Coconut source)
        return _coconut_tail_call_of(Natural)(n)  #725 (line in Coconut source)
    return n  #725 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #723 (line in Coconut source)


def _prime_factors(n: int) -> _coconut.typing.Sequence[int]:  #728 (line in Coconut source)
    """n's prime factors, after a -1 if it's negative; 0 has only itself."""  #729 (line in Coconut source)
    from prelude.Math.NumberTheory.Primes.Internal import factor_int  #730 (line in Coconut source)
    if n == 0:  #731 (line in Coconut source)
        return [0,]  #732 (line in Coconut source)
    return [-1,] * (n < 0) + [p for p, k in factor_int(abs(n)) for _ in range(k)]  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prime_factors)  #728 (line in Coconut source)


@instance(Product)  #736 (line in Coconut source)
class _Product(Product[T.Any]):  #737 (line in Coconut source)
    """
    Products of ints: the factors are prime. As with Sum, only natural numbers have the
    instances that are for those in Haskell.
    """  #741 (line in Coconut source)
    def __null__(self) -> bool:  #742 (line in Coconut source)
        return self.getProduct == 1  #742 (line in Coconut source)


    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  #744 (line in Coconut source)
        return [Product(_like(self.getProduct, p)) for p in _prime_factors(self.getProduct)]  #745 (line in Coconut source)


    @_coconut_tco  #747 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #747 (line in Coconut source)
        _coconut_case_match_to_2 = (self.getProduct, y.getProduct)  #748 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #750 (line in Coconut source)
        if TYPE_CHECKING:  #750 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #750 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #750 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #750 (line in Coconut source)
            a = _coconut_sentinel  #750 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2) and (_coconut_case_match_to_2[1] == 0):  #750 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_case_match_to_2[0]  #750 (line in Coconut source)
            _coconut_case_match_check_2 = True  #750 (line in Coconut source)
        if _coconut_case_match_check_2:  #750 (line in Coconut source)
            a = _coconut_match_set_name_a  #750 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #750 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (a, 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #750 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #750 (line in Coconut source)
            if a == 0:  #750 (line in Coconut source)
                return _coconut_tail_call_of(Just)(self)  #750 (line in Coconut source)
            return nothing  #750 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #751 (line in Coconut source)
            if TYPE_CHECKING:  #751 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #751 (line in Coconut source)
                assert _coconut_case_match_to_2[1] not in (0,)  #751 (line in Coconut source)
                _coconut_case_match_to_2 = (_coconut_case_match_to_2[0], _coconut_case_match_to_2[1])  #751 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #751 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #751 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #751 (line in Coconut source)
                a = _coconut_sentinel  #751 (line in Coconut source)
                b = _coconut_sentinel  #751 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #751 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_case_match_to_2[0]  #751 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_case_match_to_2[1]  #751 (line in Coconut source)
                _coconut_case_match_check_2 = True  #751 (line in Coconut source)
            if _coconut_case_match_check_2:  #751 (line in Coconut source)
                a = _coconut_match_set_name_a  #751 (line in Coconut source)
                b = _coconut_match_set_name_b  #751 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #751 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (a, b)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #751 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #751 (line in Coconut source)
                if a % b == 0:  #751 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(Product(a // b))  #751 (line in Coconut source)
                return nothing  #751 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #747 (line in Coconut source)
            if TYPE_CHECKING:  #747 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #747 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) and _coconut.len(_coconut_case_match_to_2) == 2:  #747 (line in Coconut source)
                    _coconut.match_already_handled()  #747 (line in Coconut source)
                else:  #747 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_2, _coconut_case_match_to_2 if not _coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #747 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #747 (line in Coconut source)

        raise _coconut_MatchError('def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any] = match (self.getProduct, y.getProduct):', _coconut_case_match_to_2)  #747 (line in Coconut source)


    @_coconut_tco  #753 (line in Coconut source)
    def __monus__(self, y: T.Any) -> T.Any:  #753 (line in Coconut source)
        _coconut_where_a_1, _coconut_where_b_1 = _nonnegative(self.getProduct), _nonnegative(y.getProduct)  #756 (line in Coconut source)

        if _coconut_where_a_1 == _coconut_where_b_1 == 0:  #754 (line in Coconut source)
            return _coconut_tail_call_of(Product)(_like(_coconut_where_a_1, 1))  #754 (line in Coconut source)
        return _coconut_tail_call_of(Product)(_coconut_where_a_1 // _math_gcd(_coconut_where_a_1, _coconut_where_b_1))  #754 (line in Coconut source)


    @_coconut_tco  #758 (line in Coconut source)
    def __gcdMonoid__(self, y: T.Any) -> T.Any:  #758 (line in Coconut source)
        return _coconut_tail_call_of(Product)(  #758 (line in Coconut source)
            _like(  #759 (line in Coconut source)
                self.getProduct,  #760 (line in Coconut source)
                _math_gcd(_nonnegative(self.getProduct), _nonnegative(y.getProduct))))  #761 (line in Coconut source)


    @_coconut_tco  #765 (line in Coconut source)
    def __lcmMonoid__(self, y: T.Any) -> T.Any:  #765 (line in Coconut source)
        _coconut_where_a_2, _coconut_where_b_2 = _nonnegative(self.getProduct), _nonnegative(y.getProduct)  #768 (line in Coconut source)


        return _coconut_tail_call_of(Product)(  #765 (line in Coconut source)
            _coconut_where_a_2 // (_math_gcd(_coconut_where_a_2, _coconut_where_b_2) or 1) * _coconut_where_b_2)  #766 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #768 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #768 (line in Coconut source)

@instance(Max)  #771 (line in Coconut source)
class _Max(Max[T.Any]):  #772 (line in Coconut source)
    @_coconut_tco  #773 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #773 (line in Coconut source)
        if y.getMax <= self.getMax:  #774 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self)  #774 (line in Coconut source)
        return nothing  #774 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #774 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #774 (line in Coconut source)

@instance(Min)  #777 (line in Coconut source)
class _Min(Min[T.Any]):  #778 (line in Coconut source)
    @_coconut_tco  #779 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #779 (line in Coconut source)
        if self.getMin <= y.getMin:  #780 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self)  #780 (line in Coconut source)
        return nothing  #780 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #780 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #780 (line in Coconut source)

@instance(Any)  #783 (line in Coconut source)
class _Any(Any):  #784 (line in Coconut source)
    @_coconut_tco  #785 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #785 (line in Coconut source)
        if self.getAny or not y.getAny:  #786 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self)  #786 (line in Coconut source)
        return nothing  #786 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #786 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #786 (line in Coconut source)

@instance(All)  #789 (line in Coconut source)
class _All(All):  #790 (line in Coconut source)
    @_coconut_tco  #791 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #791 (line in Coconut source)
        if y.getAll or not self.getAll:  #792 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self)  #792 (line in Coconut source)
        return nothing  #792 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #792 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #792 (line in Coconut source)

@_coconut_tco  #795 (line in Coconut source)
def _unless_null(x: T.Any) -> Maybe[T.Any]:  #795 (line in Coconut source)
    if null(x):  #795 (line in Coconut source)
        return nothing  #795 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_null)  #795 (line in Coconut source)


@instance(Maybe)  #798 (line in Coconut source)
class _Maybe():  #799 (line in Coconut source)
    """Maybes of a Semigroup, where Nothing is mempty (and Just(mempty) isn't)."""  #800 (line in Coconut source)

    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  #802 (line in Coconut source)
        _coconut_case_match_to_3 = self  #802 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #803 (line in Coconut source)
        if TYPE_CHECKING:  #803 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #803 (line in Coconut source)
            x = _coconut_sentinel  #803 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #803 (line in Coconut source)
            _coconut_match_temp_126 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #803 (line in Coconut source)
            if _coconut_match_temp_126 is not None:  #803 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_126[0]  #803 (line in Coconut source)
                _coconut_case_match_check_3 = True  #803 (line in Coconut source)
        if _coconut_case_match_check_3:  #803 (line in Coconut source)
            x = _coconut_match_set_name_x  #803 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #803 (line in Coconut source)
            return list(map(Just, factors(x) or [x,]))  #803 (line in Coconut source)
        return []  #804 (line in Coconut source)


    def __null__(self) -> bool:  #806 (line in Coconut source)
        return (isinstance)(self, Nothing)  #806 (line in Coconut source)


    @_coconut_tco  #808 (line in Coconut source)
    def __stripPrefix__(self, y: T.Any) -> Maybe[T.Any]:  #808 (line in Coconut source)
        return _coconut_tail_call_of(_strip_maybe)(  #808 (line in Coconut source)
            stripPrefix, self, y)  #809 (line in Coconut source)


    @_coconut_tco  #812 (line in Coconut source)
    def __stripSuffix__(self, y: T.Any) -> Maybe[T.Any]:  #812 (line in Coconut source)
        return _coconut_tail_call_of(_strip_maybe)(  #812 (line in Coconut source)
            stripSuffix, self, y)  #813 (line in Coconut source)


    @_coconut_tco  #816 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> Maybe[T.Any]:  #816 (line in Coconut source)
        return _coconut_tail_call_of(_strip_maybe)(lambda b, a: minusMaybe(a, b), y, self)  #817 (line in Coconut source)


    @_coconut_tco  #819 (line in Coconut source)
    def __commonPrefix__(self, y: T.Any) -> T.Any:  #819 (line in Coconut source)
        return _coconut_tail_call_of(_if_both)(commonPrefix, self, y)  #819 (line in Coconut source)


    @_coconut_tco  #821 (line in Coconut source)
    def __commonSuffix__(self, y: T.Any) -> T.Any:  #821 (line in Coconut source)
        return _coconut_tail_call_of(_if_both)(commonSuffix, self, y)  #821 (line in Coconut source)


    @_coconut_tco  #823 (line in Coconut source)
    def __monus__(self, y: T.Any) -> T.Any:  #823 (line in Coconut source)
        _coconut_case_match_to_4 = (self, y)  #823 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #824 (line in Coconut source)
        if TYPE_CHECKING:  #824 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #824 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #824 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #824 (line in Coconut source)
            a = _coconut_sentinel  #824 (line in Coconut source)
            b = _coconut_sentinel  #824 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #824 (line in Coconut source)
            _coconut_match_temp_127 = _coconut_case_match_to_4[0]  #824 (line in Coconut source)
            _coconut_match_temp_128 = _coconut_case_match_to_4[1]  #824 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_127, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_128, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #824 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_127, Just, 'Just', 1)  # type: _coconut_matched_fields  #824 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_fields(_coconut_match_temp_128, Just, 'Just', 1)  # type: _coconut_matched_fields  #824 (line in Coconut source)
                if (_coconut_match_temp_129 is not None) and (_coconut_match_temp_130 is not None):  #824 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_129[0]  #824 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_130[0]  #824 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #824 (line in Coconut source)
        if _coconut_case_match_check_4:  #824 (line in Coconut source)
            a = _coconut_match_set_name_a  #824 (line in Coconut source)
            b = _coconut_match_set_name_b  #824 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #824 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(a), Just(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #824 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #824 (line in Coconut source)
            return _coconut_tail_call_of(_unless_null)(monus(a, b))  #824 (line in Coconut source)
        return self  #825 (line in Coconut source)


    def __stripOverlap__(self, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any, T.Any]):  #827 (line in Coconut source)
        _coconut_case_match_to_5 = self, y  #828 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #829 (line in Coconut source)
        if TYPE_CHECKING:  #829 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #829 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #829 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #829 (line in Coconut source)
            a = _coconut_sentinel  #829 (line in Coconut source)
            b = _coconut_sentinel  #829 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_5) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0)):  #829 (line in Coconut source)
            _coconut_match_temp_131 = _coconut.tuple(_coconut_case_match_to_5)  #829 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_131) == 2:  #829 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_temp_131[0]  #829 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_temp_131[1]  #829 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_132, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_133, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #829 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_fields(_coconut_match_temp_132, Just, 'Just', 1)  # type: _coconut_matched_fields  #829 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_133, Just, 'Just', 1)  # type: _coconut_matched_fields  #829 (line in Coconut source)
                    if (_coconut_match_temp_134 is not None) and (_coconut_match_temp_135 is not None):  #829 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_134[0]  #829 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_135[0]  #829 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #829 (line in Coconut source)
        if _coconut_case_match_check_5:  #829 (line in Coconut source)
            a = _coconut_match_set_name_a  #829 (line in Coconut source)
            b = _coconut_match_set_name_b  #829 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types))):  #829 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just(a), Just(b)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #829 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #829 (line in Coconut source)
            before, both, after = stripOverlap(a, b)  #830 (line in Coconut source)
            return _unless_null(before), Just(both), _unless_null(after)  #831 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #832 (line in Coconut source)
            return self, nothing, y  #833 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #833 (line in Coconut source)

if TYPE_CHECKING:  #836 (line in Coconut source)
    @_coconut_tco  #836 (line in Coconut source)
    def _strip_maybe(strip: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]], part: T.Any, whole: T.Any) -> Maybe[T.Any]:  #836 (line in Coconut source)
        """Takes the first Maybe from the second, given a function that does that to values."""  #836 (line in Coconut source)

        _coconut_case_fields_20 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #843 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #844 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #843 (line in Coconut source)
        if _coconut.is_instance(part, _coconut_case_instance_21):  #843 (line in Coconut source)
            _coconut_case_y_0 = whole  #843 (line in Coconut source)
            return Just(_coconut_case_y_0)  #843 (line in Coconut source)
        _coconut_case_item_2 = part  #844 (line in Coconut source)
        _coconut_case_item_3 = whole  #844 (line in Coconut source)
        if _coconut.bool():  #844 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #844 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Just)  #844 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_2))[0]  #844 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_3))[0]  #844 (line in Coconut source)
            return strip(x, _coconut_case_y_1).__fmap__(Just)  #844 (line in Coconut source)
        return nothing  #845 (line in Coconut source)


else:  #836 (line in Coconut source)
    @_coconut_tco  #836 (line in Coconut source)
    @_coconut_match_params('3 strip, part, whole', {"strip": '_coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]]', "part": 'T.Any', "whole": 'T.Any', "return": 'Maybe[T.Any]'})  #836 (line in Coconut source)
    def _strip_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #836 (line in Coconut source)
        """Takes the first Maybe from the second, given a function that does that to values."""  #836 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #836 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #836 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #836 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #836 (line in Coconut source)
        if not _coconut_match_check_15:  #843 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #843 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #843 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1]  #843 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #843 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #843 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_fields(_coconut_match_temp_136, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #843 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_137  #843 (line in Coconut source)
                    if _coconut_match_temp_138 is not None:  #843 (line in Coconut source)
                        if not _coconut_match_kwargs:  #843 (line in Coconut source)
                            _coconut_match_check_15 = True  #843 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_138 is None:  #843 (line in Coconut source)
                        _coconut_match_check_15 = None  #843 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_136, Nothing, 'Nothing', 0, ())  #843 (line in Coconut source)
            if _coconut_match_check_15:  #843 (line in Coconut source)
                y = _coconut_match_set_name_y  #843 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y)  #843 (line in Coconut source)

        if not _coconut_match_check_15:  #844 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #844 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("strip" not in _coconut_match_kwargs):  #844 (line in Coconut source)
                _coconut_match_set_name_strip = _coconut_match_args[0]  #844 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[1]  #844 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[2]  #844 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_139, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_140, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #844 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_139, Just, 'Just', 1)  # type: _coconut_matched_fields  #844 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut_match_fields(_coconut_match_temp_140, Just, 'Just', 1)  # type: _coconut_matched_fields  #844 (line in Coconut source)
                    if (_coconut_match_temp_141 is not None) and (_coconut_match_temp_142 is not None):  #844 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_141[0]  #844 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_142[0]  #844 (line in Coconut source)
                        if not _coconut_match_kwargs:  #844 (line in Coconut source)
                            _coconut_match_check_15 = True  #844 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_141 is None:  #844 (line in Coconut source)
                        _coconut_match_check_15 = None  #844 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_139, Just, 'Just', 1, ())  #844 (line in Coconut source)
            if _coconut_match_check_15:  #844 (line in Coconut source)
                strip = _coconut_match_set_name_strip  #844 (line in Coconut source)
                x = _coconut_match_set_name_x  #844 (line in Coconut source)
                y = _coconut_match_set_name_y  #844 (line in Coconut source)

                return _coconut_tail_call_of(strip(x, y).__fmap__)(Just)  #844 (line in Coconut source)

        if not _coconut_match_check_15:  #845 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #845 (line in Coconut source)
            if _coconut_match_args_len == 3:  #845 (line in Coconut source)
                if not _coconut_match_kwargs:  #845 (line in Coconut source)
                    _coconut_match_check_15 = True  #845 (line in Coconut source)
            if _coconut_match_check_15:  #845 (line in Coconut source)

                return nothing  #845 (line in Coconut source)



        if not _coconut_match_check_15:  #836 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strip_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_11)  #836 (line in Coconut source)




if TYPE_CHECKING:  #848 (line in Coconut source)
    @_coconut_tco  #848 (line in Coconut source)
    def _if_both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> Maybe[T.Any]:  #848 (line in Coconut source)
        """A function of two values on Maybes, if there are two."""  #848 (line in Coconut source)

        _coconut_case_fields_22 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #851 (line in Coconut source)
        _coconut_case_item_4 = x  #851 (line in Coconut source)
        _coconut_case_item_5 = y  #851 (line in Coconut source)
        if _coconut.bool():  #851 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #851 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Just)  #851 (line in Coconut source)
            _coconut_case_x_33 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #851 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_5))[0]  #851 (line in Coconut source)
            return Just(func(_coconut_case_x_33, _coconut_case_y_2))  #851 (line in Coconut source)
        return nothing  #852 (line in Coconut source)


else:  #848 (line in Coconut source)
    @_coconut_tco  #848 (line in Coconut source)
    @_coconut_match_params('3 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'T.Any', "y": 'T.Any', "return": 'Maybe[T.Any]'})  #848 (line in Coconut source)
    def _if_both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #848 (line in Coconut source)
        """A function of two values on Maybes, if there are two."""  #848 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #848 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #848 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #848 (line in Coconut source)
        if not _coconut_match_check_16:  #851 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #851 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #851 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[1]  #851 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[2]  #851 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_143, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_144, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #851 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_143, Just, 'Just', 1)  # type: _coconut_matched_fields  #851 (line in Coconut source)
                    _coconut_match_temp_146 = _coconut_match_fields(_coconut_match_temp_144, Just, 'Just', 1)  # type: _coconut_matched_fields  #851 (line in Coconut source)
                    if (_coconut_match_temp_145 is not None) and (_coconut_match_temp_146 is not None):  #851 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_145[0]  #851 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_146[0]  #851 (line in Coconut source)
                        if not _coconut_match_kwargs:  #851 (line in Coconut source)
                            _coconut_match_check_16 = True  #851 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_145 is None:  #851 (line in Coconut source)
                        _coconut_match_check_16 = None  #851 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_143, Just, 'Just', 1, ())  #851 (line in Coconut source)
            if _coconut_match_check_16:  #851 (line in Coconut source)
                func = _coconut_match_set_name_func  #851 (line in Coconut source)
                x = _coconut_match_set_name_x  #851 (line in Coconut source)
                y = _coconut_match_set_name_y  #851 (line in Coconut source)

                return _coconut_tail_call_of(Just)(func(x, y))  #851 (line in Coconut source)

        if not _coconut_match_check_16:  #852 (line in Coconut source)
            if _coconut_match_args_len == 3:  #852 (line in Coconut source)
                if not _coconut_match_kwargs:  #852 (line in Coconut source)
                    _coconut_match_check_16 = True  #852 (line in Coconut source)
            if _coconut_match_check_16:  #852 (line in Coconut source)

                return nothing  #852 (line in Coconut source)



        if not _coconut_match_check_16:  #848 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_both', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_16 is None and _coconut_match_left_out_12)  #848 (line in Coconut source)




@_coconut_tco  #855 (line in Coconut source)
def _mapped(self: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #855 (line in Coconut source)
    """func on what's in two newtypes, back in self's type."""  #856 (line in Coconut source)
    return _coconut_tail_call_of(type(self))(func(x.unwrap(), y.unwrap()))  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #855 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def _mapped_maybe(  #860 (line in Coconut source)
    self: T.Any,  #861 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], Maybe[T.Any]],  #862 (line in Coconut source)
    x: T.Any,  #863 (line in Coconut source)
    y: T.Any  #864 (line in Coconut source)
    ) -> Maybe[T.Any]:  #865 (line in Coconut source)
    """The same for a function that might not have a result."""  #866 (line in Coconut source)
    return _coconut_tail_call_of(func(x.unwrap(), y.unwrap()).__fmap__)(type(self))  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped_maybe)  #860 (line in Coconut source)


@instance(Identity, Const, Down, WrappedMonoid)  #870 (line in Coconut source)
class _Wrappers(Wrapper):  #871 (line in Coconut source)
    """Newtypes with the same Monoid as what's in them."""  #872 (line in Coconut source)
    @_coconut_tco  #873 (line in Coconut source)
    def __null__(self) -> bool:  #873 (line in Coconut source)
        return _coconut_tail_call_of(null)(self.unwrap())  #873 (line in Coconut source)


    @_coconut_tco  #875 (line in Coconut source)
    def __length__(self) -> int:  #875 (line in Coconut source)
        return _coconut_tail_call_of(length)(self.unwrap())  #875 (line in Coconut source)


    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  # type: ignore  #877 (line in Coconut source)
        return list(map(type(self), factors(self.unwrap())))  # type: ignore  #877 (line in Coconut source)


    @_coconut_tco  #879 (line in Coconut source)
    def __slice__(self, i: int, j: _coconut.typing.Optional[int]) -> T.Any:  #879 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(_slice(i, j, self.unwrap()))  # type: ignore  #880 (line in Coconut source)


    @_coconut_tco  #882 (line in Coconut source)
    def __stripPrefix__(self, y: T.Any) -> T.Any:  #882 (line in Coconut source)
        return _coconut_tail_call_of(_mapped_maybe)(  #882 (line in Coconut source)
            self, stripPrefix, self, y)  #883 (line in Coconut source)


    @_coconut_tco  #886 (line in Coconut source)
    def __stripSuffix__(self, y: T.Any) -> T.Any:  #886 (line in Coconut source)
        return _coconut_tail_call_of(_mapped_maybe)(  #886 (line in Coconut source)
            self, stripSuffix, self, y)  #887 (line in Coconut source)


    @_coconut_tco  #890 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> T.Any:  #890 (line in Coconut source)
        return _coconut_tail_call_of(_mapped_maybe)(  #890 (line in Coconut source)
            self, minusMaybe, self, y)  #891 (line in Coconut source)


    @_coconut_tco  #894 (line in Coconut source)
    def __commonPrefix__(self, y: T.Any) -> T.Any:  #894 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, commonPrefix, self, y)  #894 (line in Coconut source)


    @_coconut_tco  #896 (line in Coconut source)
    def __commonSuffix__(self, y: T.Any) -> T.Any:  #896 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, commonSuffix, self, y)  #896 (line in Coconut source)


    @_coconut_tco  #898 (line in Coconut source)
    def __gcdMonoid__(self, y: T.Any) -> T.Any:  #898 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, gcd, self, y)  #898 (line in Coconut source)


    @_coconut_tco  #900 (line in Coconut source)
    def __lcmMonoid__(self, y: T.Any) -> T.Any:  #900 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, lcm, self, y)  #900 (line in Coconut source)


    @_coconut_tco  #902 (line in Coconut source)
    def __monus__(self, y: T.Any) -> T.Any:  #902 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, monus, self, y)  #902 (line in Coconut source)


    def __stripOverlap__(self, y: T.Any) -> T.Any:  #904 (line in Coconut source)
        return tuple(map(type(self), stripOverlap(self.unwrap(), y.unwrap())))  # type: ignore  #905 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore  #905 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #905 (line in Coconut source)

@instance(Dual)  #908 (line in Coconut source)
class _Dual(Dual[T.Any]):  #909 (line in Coconut source)
    """The other way round, so prefixes are suffixes."""  #910 (line in Coconut source)
    @_coconut_tco  #911 (line in Coconut source)
    def __null__(self) -> bool:  #911 (line in Coconut source)
        return _coconut_tail_call_of(null)(self.getDual)  #911 (line in Coconut source)


    @_coconut_tco  #913 (line in Coconut source)
    def __length__(self) -> int:  #913 (line in Coconut source)
        return _coconut_tail_call_of(length)(self.getDual)  #913 (line in Coconut source)


    def __factors__(self) -> _coconut.typing.Sequence[T.Any]:  #915 (line in Coconut source)
        return list(map(Dual, factors(self.getDual)[::-1]))  #915 (line in Coconut source)


    @_coconut_tco  #917 (line in Coconut source)
    def __stripPrefix__(self, y: T.Any) -> T.Any:  #917 (line in Coconut source)
        return _coconut_tail_call_of(_mapped_maybe)(  #917 (line in Coconut source)
            self, stripSuffix, self, y)  #918 (line in Coconut source)


    @_coconut_tco  #921 (line in Coconut source)
    def __stripSuffix__(self, y: T.Any) -> T.Any:  #921 (line in Coconut source)
        return _coconut_tail_call_of(_mapped_maybe)(  #921 (line in Coconut source)
            self, stripPrefix, self, y)  #922 (line in Coconut source)


    @_coconut_tco  #925 (line in Coconut source)
    def __minusMaybe__(self, y: T.Any) -> T.Any:  #925 (line in Coconut source)
        return _coconut_tail_call_of(_mapped_maybe)(  #925 (line in Coconut source)
            self, minusMaybe, self, y)  #926 (line in Coconut source)


    @_coconut_tco  #929 (line in Coconut source)
    def __commonPrefix__(self, y: T.Any) -> T.Any:  #929 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, commonSuffix, self, y)  #929 (line in Coconut source)


    @_coconut_tco  #931 (line in Coconut source)
    def __commonSuffix__(self, y: T.Any) -> T.Any:  #931 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, commonPrefix, self, y)  #931 (line in Coconut source)


    @_coconut_tco  #933 (line in Coconut source)
    def __gcdMonoid__(self, y: T.Any) -> T.Any:  #933 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, gcd, self, y)  #933 (line in Coconut source)


    @_coconut_tco  #935 (line in Coconut source)
    def __lcmMonoid__(self, y: T.Any) -> T.Any:  #935 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, lcm, self, y)  #935 (line in Coconut source)


    @_coconut_tco  #937 (line in Coconut source)
    def __monus__(self, y: T.Any) -> T.Any:  #937 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, monus, self, y)  #937 (line in Coconut source)


    def __stripOverlap__(self, y: T.Any) -> T.Any:  #939 (line in Coconut source)
        return ((tuple)(  #943 (line in Coconut source)
            (map)(Dual,  #942 (line in Coconut source)
            (reversed)(  #941 (line in Coconut source)
            stripOverlap(y.getDual, self.getDual)))))  #940 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #939 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #939 (line in Coconut source)

__all__ = [  #947 (line in Coconut source)
    "null",  #948 (line in Coconut source)
    "stripPrefix",  #949 (line in Coconut source)
    "stripSuffix",  #950 (line in Coconut source)
    "isPrefixOf",  #951 (line in Coconut source)
    "isSuffixOf",  #952 (line in Coconut source)
    "minusMaybe",  #953 (line in Coconut source)
    "cancelAddition",  #954 (line in Coconut source)
    "factors",  #955 (line in Coconut source)
    "length",  #956 (line in Coconut source)
    "primePrefix",  #957 (line in Coconut source)
    "primeSuffix",  #958 (line in Coconut source)
    "foldl",  #959 (line in Coconut source)
    "foldr",  #960 (line in Coconut source)
    "foldMap",  #961 (line in Coconut source)
    "reverse",  #962 (line in Coconut source)
    "mapM",  #963 (line in Coconut source)
    "mapM_",  #964 (line in Coconut source)
    "splitAt",  #965 (line in Coconut source)
    "drop",  #966 (line in Coconut source)
    "take",  #967 (line in Coconut source)
    "splitPrimePrefix",  #968 (line in Coconut source)
    "splitPrimeSuffix",  #969 (line in Coconut source)
    "inits",  #970 (line in Coconut source)
    "tails",  #971 (line in Coconut source)
    "span",  #972 (line in Coconut source)
    "break_",  #973 (line in Coconut source)
    "takeWhile",  #974 (line in Coconut source)
    "dropWhile",  #975 (line in Coconut source)
    "spanMaybe",  #976 (line in Coconut source)
    "split",  #977 (line in Coconut source)
    "commonPrefix",  #978 (line in Coconut source)
    "commonSuffix",  #979 (line in Coconut source)
    "stripCommonPrefix",  #980 (line in Coconut source)
    "stripCommonSuffix",  #981 (line in Coconut source)
    "gcd",  #982 (line in Coconut source)
    "lcm",  #983 (line in Coconut source)
    "monus",  #984 (line in Coconut source)
    "stripOverlap",  #985 (line in Coconut source)
    "overlap",  #986 (line in Coconut source)
    "stripPrefixOverlap",  #987 (line in Coconut source)
    "stripSuffixOverlap"]  #988 (line in Coconut source)
