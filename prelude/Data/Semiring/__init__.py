#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a6ac88d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Semiring/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Semiring: types with an addition and a multiplication (the semirings
package). The same algorithm then does many things, depending on the
semiring that it runs in: sum of products counts paths with ints, finds
whether there's a path with bools, and finds the shortest path with
Data.Semiring.Tropical:

    def dot(xs, ys) = sum(map(times, xs, ys))

    dot([2, 3], [4, 5]) == 23
    dot([True, False], [False, True]) is False
    dot([Tropical(Sum(2)), Tropical(Sum(3))], [Tropical(Sum(4)), Tropical(Sum(5))]) == Tropical(Sum(6))

Instances: numbers; bools, with or and and; Maybe, where Nothing is zero;
tuples and functions, piece by piece; sets of a Monoid's values, where times
combines every pair (so sets of strs are languages: {"a"} times {"b", ""} is
{"ab", "a"}); mappings from a Monoid to a semiring, where times multiplies
them like polynomials; IO and Ap; and the wrappers here and in Identity,
Dual, Down, and Const. A type of your own is a semiring if it has __plus__,
__times__, and either __zero__ and __one__ or __fromNatural__, and a ring if
it also has __negate__. (__zero__, __one__, and __fromNatural__ can be
static, or use the value that the result is going to be combined with.)

zero, one, and fromNatural(n) are placeholders (like mempty) that take the
type of what they're combined with. power is Haskell's (^), sum_ and
product_ are sum' and product', and every number is a WrappedNum already.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #29 (line in Coconut source)
from decimal import Decimal as _Decimal  #30 (line in Coconut source)
from numbers import Number as _Number  #31 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #32 (line in Coconut source)
from collections.abc import Set as _Set  #32 (line in Coconut source)

from prelude.base.instances import defines  #34 (line in Coconut source)
from prelude.base.instances import method  #34 (line in Coconut source)
from prelude.base.instances import instance  #34 (line in Coconut source)
from prelude.base.instances import noInstance  #34 (line in Coconut source)
from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.classes import mappend  #35 (line in Coconut source)
from prelude.base.classes import mempty  #35 (line in Coconut source)
from prelude.base.classes import asTypeOf  #35 (line in Coconut source)
from prelude.base.classes import liftA2  #35 (line in Coconut source)
from prelude.base.classes import pure  #35 (line in Coconut source)
from prelude.base.classes import ByType  #35 (line in Coconut source)
from prelude.base.classes import Deferred  #35 (line in Coconut source)
from prelude.base.classes import Polymorphic  #35 (line in Coconut source)
from prelude.base.classes import _is_function  #35 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #35 (line in Coconut source)
from prelude.base.foldable import toList  #48 (line in Coconut source)
from prelude.base.io import IO  #49 (line in Coconut source)
from prelude.base.newtype import Newtype  #50 (line in Coconut source)
from prelude.base.newtype import Wrapper  #50 (line in Coconut source)
from prelude.base.types import Maybe  #51 (line in Coconut source)
from prelude.base.types import Just  #51 (line in Coconut source)
from prelude.base.types import Nothing  #51 (line in Coconut source)
from prelude.base.types import nothing  #51 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #52 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #53 (line in Coconut source)
from prelude.Data.Map import unionWith  #54 (line in Coconut source)
from prelude.Data.Map import fromListWith  #54 (line in Coconut source)
from prelude.Data.Monoid import Ap  #55 (line in Coconut source)
from prelude.Data.Monoid import Dual  #55 (line in Coconut source)
from prelude.Data.Ord import Down  #56 (line in Coconut source)


class Semiring(T.Protocol):  #59 (line in Coconut source)
    """
    class Semiring a where
        plus        :: a -> a -> a
        zero        :: a
        times       :: a -> a -> a
        one         :: a
        fromNatural :: Natural -> a
    -- (define zero and one, or fromNatural)
    """  #68 (line in Coconut source)
    def __plus__(self, other: T.Any, /) -> T.Any:  #69 (line in Coconut source)
        ...  #69 (line in Coconut source)

    def __times__(self, other: T.Any, /) -> T.Any:  #70 (line in Coconut source)
        ...  #70 (line in Coconut source)

    def __fromNatural__(self, n: int, /) -> T.Any:  #71 (line in Coconut source)
        ...  #71 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #71 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #71 (line in Coconut source)

class Ring(Semiring, T.Protocol):  #74 (line in Coconut source)
    """
    class Semiring a => Ring a where
        negate :: a -> a
    """  #78 (line in Coconut source)
    def __negate__(self) -> T.Any:  #79 (line in Coconut source)
        ...  #79 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #79 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

def _is_num(x: T.Any) -> bool:  #82 (line in Coconut source)
    """Whether x has Python's own arithmetic (and isn't a sequence, whose + and * do other things)."""  #83 (line in Coconut source)
    return (isinstance)(x, (_Number, _Decimal)) or (  #84 (line in Coconut source)
        hasattr(x, "__add__")  #85 (line in Coconut source)
        and hasattr(x, "__mul__")  #86 (line in Coconut source)
        and not hasattr(x, "__iter__")  #87 (line in Coconut source)
        and not hasattr(x, "__len__"))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_num)  #82 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def _repeated(op: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0], x: _coconut_typevar_A_0, n: int) -> _coconut_typevar_A_0:  #92 (line in Coconut source)
    """x combined with itself with op, n > 0 times in all, by squaring."""  #93 (line in Coconut source)
    if n == 1:  #94 (line in Coconut source)
        return x  #95 (line in Coconut source)
    half = _repeated(op, x, n // 2)  #96 (line in Coconut source)
    if n % 2:  #97 (line in Coconut source)
        return _coconut_tail_call_of(op)(op(half, half), x)  #97 (line in Coconut source)
    return _coconut_tail_call_of(op)(half, half)  #97 (line in Coconut source)


# (with the zeros and ones of everything given by fromNatural)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #92 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _natural_at(n: int, example: T.Any) -> T.Any:  #103 (line in Coconut source)
        """fromNatural(n) in the semiring that example is in."""  #103 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_x_0 = example  #106 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__fromNatural__"):  #106 (line in Coconut source)
            return method(_coconut_case_x_0, "__fromNatural__")(n)  #106 (line in Coconut source)
        if n == 0:  #107 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #107 (line in Coconut source)
            if (defines)(_coconut_case_x_1, "__zero__"):  #107 (line in Coconut source)
                return method(_coconut_case_x_1, "__zero__")()  #107 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #108 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__one__"):  #108 (line in Coconut source)
            return _repeated(plus, method(_coconut_case_x_2, "__one__")(), n)  #108 (line in Coconut source)
        if _coconut.isinstance(example, bool):  #109 (line in Coconut source)
            return bool(n)  #109 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  # type: ignore  #110 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, (_Number, _Decimal)):  # type: ignore  #110 (line in Coconut source)
            return type(_coconut_case_x_3)(n)  # type: ignore  #110 (line in Coconut source)
        _coconut_case_item_0 = example  #111 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if n == 0 and _coconut.bool():  #111 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #111 (line in Coconut source)
            return nothing  #111 (line in Coconut source)
        if _coconut.isinstance(example, Just):  #112 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #112 (line in Coconut source)
            return Just(_natural_at(n, _coconut_case_x_4))  #112 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_1):  #113 (line in Coconut source)
            return Just(fromNatural(n))  #113 (line in Coconut source)
        _coconut_case_item_1 = example  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #114 (line in Coconut source)
            return tuple((_natural_at(n, x) for x in _coconut_case_xs_0))  #114 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #115 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_2):  #115 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #115 (line in Coconut source)
            return frozenset(  #115 (line in Coconut source)
                [(asTypeOf)(mempty, next(iter(_coconut_case_xs_1), mempty)),] if n else [])  #116 (line in Coconut source)
        _coconut_case_item_2 = example  #118 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #118 (line in Coconut source)
        if n == 0 and _coconut.bool():  #118 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_3)  #118 (line in Coconut source)
            return _coconut_frozendict()  #118 (line in Coconut source)
        _coconut_case_item_3 = example  #119 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_m_0 = _coconut_sentinel  #119 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_4)  #119 (line in Coconut source)
            if not _coconut_case_m_0:  #119 (line in Coconut source)
                return _coconut_frozendict({mempty: fromNatural(n)})  #119 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_5):  #121 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #120 (line in Coconut source)
            _coconut_where_k_0, _coconut_where_v_0 = next(iter(_coconut_case_m_1.items()))  #123 (line in Coconut source)
            return _coconut_frozendict({(asTypeOf)(mempty, _coconut_where_k_0): (asTypeOf)(fromNatural(n), _coconut_where_v_0)})  #121 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_6):  #124 (line in Coconut source)
            return IO.__pure__(fromNatural(n))  #124 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #125 (line in Coconut source)
        if (_is_function)(_coconut_case_x_5):  #125 (line in Coconut source)
            return const(fromNatural(n))  #125 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #126 (line in Coconut source)
        if (_is_num)(_coconut_case_x_6):  #126 (line in Coconut source)
            return _coconut_case_x_6 * 0 + n  #126 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #127 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_7)  #127 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('2 n, example', {"n": 'int', "example": 'T.Any', "return": 'T.Any'})  #103 (line in Coconut source)
    def _natural_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """fromNatural(n) in the semiring that example is in."""  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #106 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                n = _coconut_match_set_name_n  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)
                if (defines)(x, "__fromNatural__"):  #106 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__fromNatural__"))(n)  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_0 = False  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #107 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)
                if (defines)(x, "__zero__"):  #107 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__zero__"))()  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_0 = False  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                n = _coconut_match_set_name_n  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                if (defines)(x, "__one__"):  #108 (line in Coconut source)

                    return _coconut_tail_call_of(_repeated)(plus, method(x, "__one__")(), n)  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_0 = False  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #109 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[1], bool):  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                n = _coconut_match_set_name_n  #109 (line in Coconut source)

                return bool(n)  #109 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  # type: ignore  #110 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore  #110 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  # type: ignore  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  # type: ignore  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #110 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #110 (line in Coconut source)
                n = _coconut_match_set_name_n  # type: ignore  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #110 (line in Coconut source)
                if (isinstance)(x, (_Number, _Decimal)):  # type: ignore  #110 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(n)  # type: ignore  #110 (line in Coconut source)
                else:  # type: ignore  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                if (_coconut_match_args[0] == 0) and ((isinstance)(_coconut_match_args[1], Maybe)):  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return nothing  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #112 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #112 (line in Coconut source)
                        _coconut_match_check_0 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                n = _coconut_match_set_name_n  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_natural_at(n, x))  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #113 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #113 (line in Coconut source)
                        _coconut_match_check_0 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                n = _coconut_match_set_name_n  #113 (line in Coconut source)

                return _coconut_tail_call_of(Just)(fromNatural(n))  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #114 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #114 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_11  #114 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_12):  #114 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_12  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                n = _coconut_match_set_name_n  #114 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #114 (line in Coconut source)

                return tuple((_natural_at(n, x) for x in xs))  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #115 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #115 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_13  #115 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Set):  #115 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_14  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                n = _coconut_match_set_name_n  #115 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #115 (line in Coconut source)

                return frozenset(  #115 (line in Coconut source)
                    [(asTypeOf)(mempty, next(iter(xs), mempty)),] if n else [])  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                if (_coconut_match_args[0] == 0) and ((isinstance)(_coconut_match_args[1], _Mapping)):  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)

                return _coconut_frozendict()  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #119 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #119 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_15  #119 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, _Mapping):  #119 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_16  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                n = _coconut_match_set_name_n  #119 (line in Coconut source)
                m = _coconut_match_set_name_m  #119 (line in Coconut source)
                if not m:  #119 (line in Coconut source)

                    return _coconut_frozendict({mempty: fromNatural(n)})  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #120 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #120 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_17  #120 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, _Mapping):  #120 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_18  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                n = _coconut_match_set_name_n  #120 (line in Coconut source)
                m = _coconut_match_set_name_m  #120 (line in Coconut source)

                _coconut_where_k_0, _coconut_where_v_0 = next(iter(m.items()))  #123 (line in Coconut source)
                return _coconut_frozendict({(asTypeOf)(mempty, _coconut_where_k_0): (asTypeOf)(fromNatural(n), _coconut_where_v_0)})  #121 (line in Coconut source)


        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                n = _coconut_match_set_name_n  #124 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(fromNatural(n))  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #125 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_19  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                n = _coconut_match_set_name_n  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                if (_is_function)(x):  #125 (line in Coconut source)

                    return const(fromNatural(n))  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_0 = False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #126 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_21  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                n = _coconut_match_set_name_n  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                if (_is_num)(x):  #126 (line in Coconut source)

                    return x * 0 + n  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_0 = False  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #127 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #127 (line in Coconut source)



        if not _coconut_match_check_0:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _natural_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #103 (line in Coconut source)




@_coconut_tco  #130 (line in Coconut source)
def fromNatural(n: int) -> T.Any:  #130 (line in Coconut source)
    """
    fromNatural :: Semiring a => Natural -> a
    -- one added to itself n times
    """  #134 (line in Coconut source)
    if n < 0:  #135 (line in Coconut source)
        raise ValueError("Data.Semiring.fromNatural: negative number (use fromInteger)")  #136 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(f"fromNatural({n})", _coconut_partial(_natural_at, n))  #137 (line in Coconut source)


#: zero :: Semiring a => a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNatural)  #130 (line in Coconut source)


zero: T.Any = ByType("zero", _coconut_partial(_natural_at, 0))  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)

#: one :: Semiring a => a
one: T.Any = ByType("one", _coconut_partial(_natural_at, 1))  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def plus(x: T.Any, y: T.Any) -> T.Any:  #147 (line in Coconut source)
        """
    plus :: Semiring a => a -> a -> a
    """  #147 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_item_4 = x  #152 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        _coconut_case_item_5 = y  #152 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        if _coconut.bool():  #152 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_7)  #152 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_8)  #152 (line in Coconut source)
            _coconut_case_x_8 = _coconut_case_item_4  #152 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_5  #152 (line in Coconut source)
            return ByType(  #152 (line in Coconut source)
                "plus", lambda example: plus((asTypeOf)(_coconut_case_x_8, example), (asTypeOf)(_coconut_case_y_0, example)))  #153 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #155 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #155 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_case_x_9 = x  #155 (line in Coconut source)
            return plus((asTypeOf)(_coconut_case_x_9, _coconut_case_y_1), _coconut_case_y_1)  #155 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_10):  #156 (line in Coconut source)
            _coconut_case_y_2 = y  #156 (line in Coconut source)
            return plus(x, (asTypeOf)(_coconut_case_y_2, x))  #156 (line in Coconut source)
        _coconut_case_x_10 = x  #157 (line in Coconut source)
        _coconut_case_y_3 = y  #157 (line in Coconut source)
        if (defines)(_coconut_case_x_10, "__plus__"):  #157 (line in Coconut source)
            return method(_coconut_case_x_10, "__plus__")(_coconut_case_y_3)  #157 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #158 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #158 (line in Coconut source)
            return _coconut_case_x_11 or y  #158 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(_Number, _coconut.typing.cast(_Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  # type: ignore  #159 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  # type: ignore  #159 (line in Coconut source)
            return _coconut_case_x_12 + y  # type: ignore  #159 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_12):  #160 (line in Coconut source)
            return y  #160 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_13):  #161 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #161 (line in Coconut source)
            return _coconut_case_x_13  #161 (line in Coconut source)
        _coconut_case_item_6 = x  #162 (line in Coconut source)
        _coconut_case_item_7 = y  #162 (line in Coconut source)
        if _coconut.bool():  #162 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #162 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Just)  #162 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Just)  #162 (line in Coconut source)
            _coconut_case_y_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_7))[0]  #162 (line in Coconut source)
            return Just(plus(_coconut_case_x_14, _coconut_case_y_4))  #162 (line in Coconut source)
        _coconut_case_item_8 = x  #163 (line in Coconut source)
        if _coconut.bool():  #163 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_ys_0 = _coconut_sentinel  #163 (line in Coconut source)
            return tuple(map(plus, _coconut_case_xs_2, _coconut_case_ys_0))  #163 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_14):  #164 (line in Coconut source)
            _coconut_case_xs_3 = _coconut_case_ys_1 = _coconut_sentinel  #164 (line in Coconut source)
            return frozenset(_coconut_case_xs_3 | _coconut_case_ys_1)  #164 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #165 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_15):  #165 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_case_ys_2 = _coconut_sentinel  #165 (line in Coconut source)
            return unionWith(plus, _coconut_case_xs_4, _coconut_case_ys_2)  #165 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_16):  #166 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_y_5 = _coconut_sentinel  #166 (line in Coconut source)
            return liftA2(plus, _coconut_case_x_15, _coconut_case_y_5)  #166 (line in Coconut source)
        f = g = _coconut_sentinel  #167 (line in Coconut source)
        if (_is_function)(f):  #167 (line in Coconut source)
            return lambda x: plus(f(x), g(x))  #167 (line in Coconut source)
        _coconut_case_x_16 = _coconut_case_y_6 = _coconut_sentinel  #168 (line in Coconut source)
        if (_is_num)(_coconut_case_x_16):  #168 (line in Coconut source)
            return _coconut_case_x_16 + _coconut_case_y_6  #168 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #169 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_17)  #169 (line in Coconut source)


else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #147 (line in Coconut source)
    def plus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """
    plus :: Semiring a => a -> a -> a
    """  #147 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #152 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #152 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Polymorphic):  #152 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #152 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, Polymorphic):  #152 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)
                y = _coconut_match_set_name_y  #152 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #152 (line in Coconut source)
                    "plus", lambda example: plus((asTypeOf)(x, example), (asTypeOf)(y, example)))  #153 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #155 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, Polymorphic):  #155 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #155 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_27  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)
                y = _coconut_match_set_name_y  #155 (line in Coconut source)

                return _coconut_tail_call_of(plus)((asTypeOf)(x, y), y)  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #156 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #156 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, Polymorphic):  #156 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_29  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)
                y = _coconut_match_set_name_y  #156 (line in Coconut source)

                return _coconut_tail_call_of(plus)(x, (asTypeOf)(y, x))  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #157 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_31  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  #157 (line in Coconut source)
                y = _coconut_match_set_name_y  #157 (line in Coconut source)
                if (defines)(x, "__plus__"):  #157 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__plus__"))(y)  #157 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    _coconut_match_check_1 = False  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #158 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_32, bool):  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #158 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_33  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
                y = _coconut_match_set_name_y  #158 (line in Coconut source)

                return x or y  #158 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #159 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #159 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #159 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _Number):  # type: ignore  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  # type: ignore  #159 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_35  # type: ignore  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #159 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #159 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #159 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #159 (line in Coconut source)

                return x + y  # type: ignore  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #160 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_37  #160 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #160 (line in Coconut source)
                        _coconut_match_check_1 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_36, Nothing, 'Nothing', 0, ())  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                y = _coconut_match_set_name_y  #160 (line in Coconut source)

                return y  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #161 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_1 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #161 (line in Coconut source)
                        _coconut_match_check_1 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_39, Nothing, 'Nothing', 0, ())  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return x  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2:  #162 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #162 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_41, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_42, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #162 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Just, 'Just', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #162 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_44[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_1 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #162 (line in Coconut source)
                        _coconut_match_check_1 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_41, Just, 'Just', 1, ())  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                x = _coconut_match_set_name_x  #162 (line in Coconut source)
                y = _coconut_match_set_name_y  #162 (line in Coconut source)

                return _coconut_tail_call_of(Just)(plus(x, y))  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #163 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #163 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_45):  #163 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_45  #163 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_46  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #163 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #163 (line in Coconut source)

                return tuple(map(plus, xs, ys))  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #164 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #164 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _Set):  #164 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_47  #164 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_48  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #164 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #164 (line in Coconut source)

                return frozenset(xs | ys)  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #165 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #165 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _Mapping):  #165 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #165 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_50  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #165 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #165 (line in Coconut source)

                return _coconut_tail_call_of(unionWith)(plus, xs, ys)  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #166 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #166 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, IO):  #166 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_51  #166 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                x = _coconut_match_set_name_x  #166 (line in Coconut source)
                y = _coconut_match_set_name_y  #166 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(plus, x, y)  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #167 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #167 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_53  #167 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_54  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                f = _coconut_match_set_name_f  #167 (line in Coconut source)
                g = _coconut_match_set_name_g  #167 (line in Coconut source)
                if (_is_function)(f):  #167 (line in Coconut source)

                    return lambda x: plus(f(x), g(x))  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_1 = False  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #168 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #168 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_56  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)
                y = _coconut_match_set_name_y  #168 (line in Coconut source)
                if (_is_num)(x):  #168 (line in Coconut source)

                    return x + y  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_1 = False  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #169 (line in Coconut source)



        if not _coconut_match_check_1:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def plus', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #147 (line in Coconut source)




if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def times(x: T.Any, y: T.Any) -> T.Any:  #172 (line in Coconut source)
        """
    times :: Semiring a => a -> a -> a
    """  #172 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_item_9 = x  #177 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #177 (line in Coconut source)
        _coconut_case_item_10 = y  #177 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #177 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_17)  #177 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_18)  #177 (line in Coconut source)
            _coconut_case_x_18 = _coconut_case_item_9  #177 (line in Coconut source)
            _coconut_case_y_7 = _coconut_case_item_10  #177 (line in Coconut source)
            return ByType(  #177 (line in Coconut source)
                "times", lambda example: times((asTypeOf)(_coconut_case_x_18, example), (asTypeOf)(_coconut_case_y_7, example)))  #178 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_19):  #180 (line in Coconut source)
            _coconut_case_y_8 = _coconut_sentinel  #180 (line in Coconut source)
            _coconut_case_x_19 = x  #180 (line in Coconut source)
            return times((asTypeOf)(_coconut_case_x_19, _coconut_case_y_8), _coconut_case_y_8)  #180 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #181 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_20):  #181 (line in Coconut source)
            _coconut_case_y_9 = y  #181 (line in Coconut source)
            return times(x, (asTypeOf)(_coconut_case_y_9, x))  #181 (line in Coconut source)
        _coconut_case_x_20 = x  #182 (line in Coconut source)
        _coconut_case_y_10 = y  #182 (line in Coconut source)
        if (defines)(_coconut_case_x_20, "__times__"):  #182 (line in Coconut source)
            return method(_coconut_case_x_20, "__times__")(_coconut_case_y_10)  #182 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #183 (line in Coconut source)
            _coconut_case_x_21 = _coconut_sentinel  #183 (line in Coconut source)
            return _coconut_case_x_21 and y  #183 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(_Number, _coconut.typing.cast(_Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #184 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_21):  # type: ignore  #184 (line in Coconut source)
            _coconut_case_x_22 = _coconut_sentinel  # type: ignore  #184 (line in Coconut source)
            return _coconut_case_x_22 * y  # type: ignore  #184 (line in Coconut source)
        _coconut_case_item_11 = x  #185 (line in Coconut source)
        _coconut_case_item_12 = y  #185 (line in Coconut source)
        if _coconut.bool():  #185 (line in Coconut source)
            _coconut_case_x_23 = _coconut_sentinel  #185 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Just)  #185 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Just)  #185 (line in Coconut source)
            _coconut_case_y_11 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_12))[0]  #185 (line in Coconut source)
            return Just(times(_coconut_case_x_23, _coconut_case_y_11))  #185 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_22):  #186 (line in Coconut source)
            _coconut_case_x_24 = _coconut_sentinel  #186 (line in Coconut source)
            return nothing  #186 (line in Coconut source)
        _coconut_case_item_13 = x  #187 (line in Coconut source)
        if _coconut.bool():  #187 (line in Coconut source)
            _coconut_case_xs_5 = _coconut_case_ys_3 = _coconut_sentinel  #187 (line in Coconut source)
            return tuple(map(times, _coconut_case_xs_5, _coconut_case_ys_3))  #187 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #188 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_23):  #188 (line in Coconut source)
            _coconut_case_xs_6 = _coconut_case_ys_4 = _coconut_sentinel  #188 (line in Coconut source)
            return frozenset((mappend(x, y) for x in _coconut_case_xs_6 for y in _coconut_case_ys_4))  #188 (line in Coconut source)
        _coconut_case_instance_24 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #189 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_24):  #189 (line in Coconut source)
            _coconut_case_xs_7 = _coconut_case_ys_5 = _coconut_sentinel  #189 (line in Coconut source)
            return fromListWith(  #189 (line in Coconut source)
                flip(plus), [  #190 (line in Coconut source)
                    (mappend(k1, k2), times(v1, v2))  #192 (line in Coconut source)
                    for k1, v1 in _coconut_case_xs_7.items()  #193 (line in Coconut source)
                    for k2, v2 in _coconut_case_ys_5.items()])  #194 (line in Coconut source)
        _coconut_case_instance_25 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #197 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_25):  #197 (line in Coconut source)
            _coconut_case_x_25 = _coconut_case_y_12 = _coconut_sentinel  #197 (line in Coconut source)
            return liftA2(times, _coconut_case_x_25, _coconut_case_y_12)  #197 (line in Coconut source)
        f = g = _coconut_sentinel  #198 (line in Coconut source)
        if (_is_function)(f):  #198 (line in Coconut source)
            return lambda x: times(f(x), g(x))  #198 (line in Coconut source)
        _coconut_case_x_26 = _coconut_case_y_13 = _coconut_sentinel  #199 (line in Coconut source)
        if (_is_num)(_coconut_case_x_26):  #199 (line in Coconut source)
            return _coconut_case_x_26 * _coconut_case_y_13  #199 (line in Coconut source)
        _coconut_case_x_27 = _coconut_sentinel  #200 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_27)  #200 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #172 (line in Coconut source)
    def times(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """
    times :: Semiring a => a -> a -> a
    """  #172 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #177 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Polymorphic):  #177 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #177 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_58, Polymorphic):  #177 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_58  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)
                y = _coconut_match_set_name_y  #177 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #177 (line in Coconut source)
                    "times", lambda example: times((asTypeOf)(x, example), (asTypeOf)(y, example)))  #178 (line in Coconut source)

        if not _coconut_match_check_2:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #180 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #180 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_59, Polymorphic):  #180 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59  #180 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_60  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)
                y = _coconut_match_set_name_y  #180 (line in Coconut source)

                return _coconut_tail_call_of(times)((asTypeOf)(x, y), y)  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #181 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #181 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, Polymorphic):  #181 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_62  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)
                y = _coconut_match_set_name_y  #181 (line in Coconut source)

                return _coconut_tail_call_of(times)(x, (asTypeOf)(y, x))  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #182 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #182 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #182 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_64  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  #182 (line in Coconut source)
                y = _coconut_match_set_name_y  #182 (line in Coconut source)
                if (defines)(x, "__times__"):  #182 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__times__"))(y)  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_2 = False  #182 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #183 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #183 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_65, bool):  #183 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_65  #183 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_66  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
                y = _coconut_match_set_name_y  #183 (line in Coconut source)

                return x and y  #183 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #184 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #184 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #184 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Number):  # type: ignore  #184 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_67  # type: ignore  #184 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_68  # type: ignore  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #184 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #184 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #184 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #184 (line in Coconut source)

                return x * y  # type: ignore  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 2:  #185 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #185 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_69, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_70, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #185 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_69, Just, 'Just', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Just, 'Just', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None):  #185 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_71[0]  #185 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_72[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_2 = True  #185 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #185 (line in Coconut source)
                        _coconut_match_check_2 = None  #185 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_69, Just, 'Just', 1, ())  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                x = _coconut_match_set_name_x  #185 (line in Coconut source)
                y = _coconut_match_set_name_y  #185 (line in Coconut source)

                return _coconut_tail_call_of(Just)(times(x, y))  #185 (line in Coconut source)

        if not _coconut_match_check_2:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Maybe):  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                x = _coconut_match_set_name_x  #186 (line in Coconut source)

                return nothing  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #187 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #187 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_73):  #187 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_73  #187 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_74  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #187 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #187 (line in Coconut source)

                return tuple(map(times, xs, ys))  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #188 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #188 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, _Set):  #188 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_75  #188 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_76  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_2 = True  #188 (line in Coconut source)
            if _coconut_match_check_2:  #188 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #188 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #188 (line in Coconut source)

                return frozenset((mappend(x, y) for x in xs for y in ys))  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #189 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #189 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, _Mapping):  #189 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_77  #189 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_78  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #189 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #189 (line in Coconut source)

                return _coconut_tail_call_of(fromListWith)(  #189 (line in Coconut source)
                    flip(plus), [  #190 (line in Coconut source)
                        (mappend(k1, k2), times(v1, v2))  #192 (line in Coconut source)
                        for k1, v1 in xs.items()  #193 (line in Coconut source)
                        for k2, v2 in ys.items()])  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #197 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #197 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, IO):  #197 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #197 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_2 = True  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)
                x = _coconut_match_set_name_x  #197 (line in Coconut source)
                y = _coconut_match_set_name_y  #197 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(times, x, y)  #197 (line in Coconut source)

        if not _coconut_match_check_2:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #198 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #198 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_81  #198 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_82  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                f = _coconut_match_set_name_f  #198 (line in Coconut source)
                g = _coconut_match_set_name_g  #198 (line in Coconut source)
                if (_is_function)(f):  #198 (line in Coconut source)

                    return lambda x: times(f(x), g(x))  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut_match_check_2 = False  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #199 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #199 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_83  #199 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_84  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)
                y = _coconut_match_set_name_y  #199 (line in Coconut source)
                if (_is_num)(x):  #199 (line in Coconut source)

                    return x * y  #199 (line in Coconut source)
                else:  #199 (line in Coconut source)
                    _coconut_match_check_2 = False  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                x = _coconut_match_set_name_x  #200 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #200 (line in Coconut source)



        if not _coconut_match_check_2:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def times', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #172 (line in Coconut source)




if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def negate(x: T.Any) -> T.Any:  #203 (line in Coconut source)
        """
    negate :: Ring a => a -> a
    """  #203 (line in Coconut source)

        _coconut_case_instance_26 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #208 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_26):  #208 (line in Coconut source)
            _coconut_case_x_28 = x  #208 (line in Coconut source)
            return Deferred(_coconut_case_x_28, negate)  #208 (line in Coconut source)
        _coconut_case_x_29 = x  #209 (line in Coconut source)
        if (defines)(_coconut_case_x_29, "__negate__"):  #209 (line in Coconut source)
            return method(_coconut_case_x_29, "__negate__")()  #209 (line in Coconut source)
        _coconut_case_item_14 = x  #210 (line in Coconut source)
        if _coconut.bool():  #210 (line in Coconut source)
            _coconut_case_x_30 = _coconut_sentinel  #210 (line in Coconut source)
            return noInstance("Ring", _coconut_case_x_30)  #210 (line in Coconut source)
        _coconut_case_item_15 = x  #211 (line in Coconut source)
        if _coconut.bool():  #211 (line in Coconut source)
            xs = _coconut_sentinel  #211 (line in Coconut source)
            return tuple(map(negate, xs))  #211 (line in Coconut source)
        _coconut_case_instance_27 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #212 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_27):  #212 (line in Coconut source)
            m = _coconut_sentinel  #212 (line in Coconut source)
            return fmap(negate, m)  #212 (line in Coconut source)
        _coconut_case_instance_28 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #213 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_28):  #213 (line in Coconut source)
            _coconut_case_x_31 = _coconut_sentinel  #213 (line in Coconut source)
            return fmap(negate, _coconut_case_x_31)  #213 (line in Coconut source)
        f = _coconut_sentinel  #214 (line in Coconut source)
        if (_is_function)(f):  #214 (line in Coconut source)
            return _coconut_base_compose(f, (negate, 0, False))  #214 (line in Coconut source)
        _coconut_case_x_32 = _coconut_sentinel  #215 (line in Coconut source)
        if (_is_num)(_coconut_case_x_32):  #215 (line in Coconut source)
            return -_coconut_case_x_32  #215 (line in Coconut source)
        _coconut_case_x_33 = _coconut_sentinel  #216 (line in Coconut source)
        return noInstance("Ring", _coconut_case_x_33)  #216 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #203 (line in Coconut source)
    def negate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """
    negate :: Ring a => a -> a
    """  #203 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
        if not _coconut_match_check_3:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #208 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_85, Polymorphic):  #208 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_3 = True  #208 (line in Coconut source)
            if _coconut_match_check_3:  #208 (line in Coconut source)
                x = _coconut_match_set_name_x  #208 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(x, negate)  #208 (line in Coconut source)

        if not _coconut_match_check_3:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #209 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_86  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_3 = True  #209 (line in Coconut source)
            if _coconut_match_check_3:  #209 (line in Coconut source)
                x = _coconut_match_set_name_x  #209 (line in Coconut source)
                if (defines)(x, "__negate__"):  #209 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__negate__"))()  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut_match_check_3 = False  #209 (line in Coconut source)

        if not _coconut_match_check_3:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #210 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_87, (bool, Maybe, _Set)):  #210 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_3 = True  #210 (line in Coconut source)
            if _coconut_match_check_3:  #210 (line in Coconut source)
                x = _coconut_match_set_name_x  #210 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Ring", x)  #210 (line in Coconut source)

        if not _coconut_match_check_3:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #211 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_88):  #211 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_88  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_match_check_3:  #211 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #211 (line in Coconut source)

                return tuple(map(negate, xs))  #211 (line in Coconut source)

        if not _coconut_match_check_3:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #212 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_89, _Mapping):  #212 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_89  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_3 = True  #212 (line in Coconut source)
            if _coconut_match_check_3:  #212 (line in Coconut source)
                m = _coconut_match_set_name_m  #212 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(negate, m)  #212 (line in Coconut source)

        if not _coconut_match_check_3:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #213 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_90, IO):  #213 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_90  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_3 = True  #213 (line in Coconut source)
            if _coconut_match_check_3:  #213 (line in Coconut source)
                x = _coconut_match_set_name_x  #213 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(negate, x)  #213 (line in Coconut source)

        if not _coconut_match_check_3:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #214 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_91  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                f = _coconut_match_set_name_f  #214 (line in Coconut source)
                if (_is_function)(f):  #214 (line in Coconut source)

                    return _coconut_base_compose(f, (negate, 0, False))  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_3 = False  #214 (line in Coconut source)

        if not _coconut_match_check_3:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_92  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_3 = True  #215 (line in Coconut source)
            if _coconut_match_check_3:  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)
                if (_is_num)(x):  #215 (line in Coconut source)

                    return -x  #215 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_3 = False  #215 (line in Coconut source)

        if not _coconut_match_check_3:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #216 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_93  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_3 = True  #216 (line in Coconut source)
            if _coconut_match_check_3:  #216 (line in Coconut source)
                x = _coconut_match_set_name_x  #216 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Ring", x)  #216 (line in Coconut source)



        if _coconut_match_check_3 is False:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def negate', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)




@_coconut_tco  #219 (line in Coconut source)
def minus(x: T.Any, y: T.Any) -> T.Any:  #219 (line in Coconut source)
    """
    minus :: Ring a => a -> a -> a
    minus = (-)
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of((plus))(x, negate(y))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def fromInteger(n: int) -> T.Any:  #227 (line in Coconut source)
    """
    fromInteger :: Ring a => Integer -> a
    """  #230 (line in Coconut source)
    if n >= 0:  #231 (line in Coconut source)
        return _coconut_tail_call_of(fromNatural)(n)  #231 (line in Coconut source)
    return _coconut_tail_call_of(negate)(fromNatural(-n))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #227 (line in Coconut source)


fromIntegral = fromInteger  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def power(x: T.Any, n: int) -> T.Any:  #237 (line in Coconut source)
    """
    power :: (Semiring a, Integral b) => a -> b -> a
    power = (^)
    -- by squaring, so in about log2(n) steps
    """  #242 (line in Coconut source)
    if n < 0:  #243 (line in Coconut source)
        raise ValueError("Data.Semiring.power: negative power")  #244 (line in Coconut source)
    if n:  #245 (line in Coconut source)
        return _coconut_tail_call_of(_repeated)(times, x, n)  #245 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(one, x)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #237 (line in Coconut source)


def sum(xs: T.Any) -> T.Any:  #248 (line in Coconut source)
    """
    sum :: (Foldable t, Semiring a) => t a -> a
    """  #251 (line in Coconut source)
    return reduce(plus, toList(xs), zero)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #248 (line in Coconut source)


def product(xs: T.Any) -> T.Any:  #255 (line in Coconut source)
    """
    product :: (Foldable t, Semiring a) => t a -> a
    """  #258 (line in Coconut source)
    return reduce(times, toList(xs), one)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #255 (line in Coconut source)


sum_ = sum  #262 (line in Coconut source)
product_ = product  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def foldMapP(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #266 (line in Coconut source)
    """
    foldMapP :: (Foldable t, Semiring s) => (a -> s) -> t a -> s
    -- the sum of func(x) for each x
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((sum))(  #271 (line in Coconut source)
        (map)(func,  #274 (line in Coconut source)
        (toList)(xs)))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapP)  #266 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def foldMapT(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    foldMapT :: (Foldable t, Semiring s) => (a -> s) -> t a -> s
    -- the product of func(x) for each x
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of((product))(  #284 (line in Coconut source)
        (map)(func,  #287 (line in Coconut source)
        (toList)(xs)))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapT)  #279 (line in Coconut source)


def isZero(x: T.Any) -> bool:  #292 (line in Coconut source)
    """
    isZero :: (Eq a, Semiring a) => a -> Bool
    """  #295 (line in Coconut source)
    return x == ((asTypeOf)(zero, x))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZero)  #292 (line in Coconut source)


def isOne(x: T.Any) -> bool:  #299 (line in Coconut source)
    """
    isOne :: (Eq a, Semiring a) => a -> Bool
    """  #302 (line in Coconut source)
    return x == ((asTypeOf)(one, x))  #303 (line in Coconut source)


# Wrappers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOne)  #299 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #309 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #315 (line in Coconut source)
if TYPE_CHECKING:  #309 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #309 (line in Coconut source)
        __match_args__ = ('getAdd',)  #309 (line in Coconut source)
        def __new__(cls, getAdd: '_coconut_typevar_A_1'):  #309 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #309 (line in Coconut source)
        @_coconut.property  #309 (line in Coconut source)
        def getAdd(self) -> '_coconut_typevar_A_1':  #309 (line in Coconut source)
            raise _coconut.NotImplementedError()  #309 (line in Coconut source)
else:  #309 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.NamedTuple("Add", [("getAdd", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #309 (line in Coconut source)
        __slots__ = ()  #309 (line in Coconut source)
class Add(_coconut_data_fields_Add[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #309 (line in Coconut source)
    """
    newtype Add a = Add {getAdd :: a}
    -- the Monoid under plus (as Sum is for numbers)
    """  #313 (line in Coconut source)

    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('getAdd',)  #309 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        getAdd: _coconut_typevar_A_1  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAdd,) = _coconut.data_field_getters(1)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #309 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #309 (line in Coconut source)
        __iter_getitem__ = None  #309 (line in Coconut source)

    def __mappend__(self, other: Add[_coconut_typevar_B_0]) -> Add[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #315 (line in Coconut source)
        return Add(  #315 (line in Coconut source)
            plus(self.getAdd, other.getAdd))  #316 (line in Coconut source)


    @staticmethod  #319 (line in Coconut source)
    def __mempty__() -> Add[T.Any]:  #320 (line in Coconut source)
        return Add(zero)  #320 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAdd',))  #320 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #329 (line in Coconut source)
if TYPE_CHECKING:  #323 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #323 (line in Coconut source)
        __match_args__ = ('getMul',)  #323 (line in Coconut source)
        def __new__(cls, getMul: '_coconut_typevar_A_2'):  #323 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #323 (line in Coconut source)
        @_coconut.property  #323 (line in Coconut source)
        def getMul(self) -> '_coconut_typevar_A_2':  #323 (line in Coconut source)
            raise _coconut.NotImplementedError()  #323 (line in Coconut source)
else:  #323 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.NamedTuple("Mul", [("getMul", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #323 (line in Coconut source)
        __slots__ = ()  #323 (line in Coconut source)
class Mul(_coconut_data_fields_Mul[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #323 (line in Coconut source)
    """
    newtype Mul a = Mul {getMul :: a}
    -- the Monoid under times (as Product is for numbers)
    """  #327 (line in Coconut source)

    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ('getMul',)  #323 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #323 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #323 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        getMul: _coconut_typevar_A_2  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMul,) = _coconut.data_field_getters(1)  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #323 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #323 (line in Coconut source)
        __iter_getitem__ = None  #323 (line in Coconut source)

    def __mappend__(self, other: Mul[_coconut_typevar_B_1]) -> Mul[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_1]]:  #329 (line in Coconut source)
        return Mul(  #329 (line in Coconut source)
            times(self.getMul, other.getMul))  #330 (line in Coconut source)


    @staticmethod  #333 (line in Coconut source)
    def __mempty__() -> Mul[T.Any]:  #334 (line in Coconut source)
        return Mul(one)  #334 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMul',))  #334 (line in Coconut source)

class Mod2(_coconut.NamedTuple("Mod2", [("getMod2", 'bool')]), Wrapper):  #337 (line in Coconut source)
    """
    newtype Mod2 = Mod2 {getMod2 :: Bool}
    -- the integers modulo 2, where plus is xor
    """  #341 (line in Coconut source)
    __slots__ = ()  #337 (line in Coconut source)
    _coconut_is_data = True  #337 (line in Coconut source)
    __match_args__ = ('getMod2',)  #337 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #337 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #337 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #337 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
    def __eq__(self, other):  #337 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
    def __hash__(self):  #337 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
    if not TYPE_CHECKING:  #337 (line in Coconut source)
        getMod2: bool  #337 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMod2,) = _coconut.data_field_getters(1)  #337 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #337 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #337 (line in Coconut source)
        __iter_getitem__ = None  #337 (line in Coconut source)

    def __plus__(self, other: Mod2) -> Mod2:  #342 (line in Coconut source)
        return Mod2(self.getMod2 != other.getMod2)  #342 (line in Coconut source)


    def __times__(self, other: Mod2) -> Mod2:  #344 (line in Coconut source)
        return Mod2(self.getMod2 and other.getMod2)  #344 (line in Coconut source)


    @staticmethod  #346 (line in Coconut source)
    def __fromNatural__(n: int) -> Mod2:  #347 (line in Coconut source)
        return Mod2(n % 2 == 1)  #347 (line in Coconut source)


    def __negate__(self) -> Mod2:  #349 (line in Coconut source)
        return self  #349 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMod2',))  #349 (line in Coconut source)

@instance(Identity, Down, Const)  #352 (line in Coconut source)
class _Wrapped(Wrapper):  #353 (line in Coconut source)
    """A wrapper is a semiring in the same way as what it wraps."""  #354 (line in Coconut source)
    @_coconut_tco  # type: ignore  #355 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Any:  # type: ignore  #355 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(plus(self.unwrap(), other.unwrap()))  # type: ignore  #355 (line in Coconut source)


    @_coconut_tco  # type: ignore  #357 (line in Coconut source)
    def __times__(self, other: T.Any) -> T.Any:  # type: ignore  #357 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(times(self.unwrap(), other.unwrap()))  # type: ignore  #357 (line in Coconut source)


    @_coconut_tco  # type: ignore  #359 (line in Coconut source)
    def __fromNatural__(self, n: int) -> T.Any:  # type: ignore  #359 (line in Coconut source)
        return _coconut_tail_call_of(type(self))((asTypeOf)(fromNatural(n), self.unwrap()))  # type: ignore  #359 (line in Coconut source)


    @_coconut_tco  # type: ignore  #361 (line in Coconut source)
    def __negate__(self) -> T.Any:  # type: ignore  #361 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(negate(self.unwrap()))  # type: ignore  #361 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore  #361 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #361 (line in Coconut source)

@instance(Dual)  #364 (line in Coconut source)
class _Dual(Dual):  #365 (line in Coconut source)
    """Dual swaps the arguments of plus and times."""  #366 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    def __plus__(self, other: Dual) -> Dual:  #367 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(plus(other.getDual, self.getDual))  #367 (line in Coconut source)


    @_coconut_tco  #369 (line in Coconut source)
    def __times__(self, other: Dual) -> Dual:  #369 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(times(other.getDual, self.getDual))  #369 (line in Coconut source)


    @_coconut_tco  #371 (line in Coconut source)
    def __fromNatural__(self, n: int) -> Dual:  #371 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(  #371 (line in Coconut source)
            (asTypeOf)  #372 (line in Coconut source)
            (  #371 (line in Coconut source)
            fromNatural(n), self.getDual))  #372 (line in Coconut source)


    @_coconut_tco  #375 (line in Coconut source)
    def __negate__(self) -> Dual:  #375 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(negate(self.getDual))  #375 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #375 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #375 (line in Coconut source)

@instance(Ap)  #378 (line in Coconut source)
class _Ap(Ap):  #379 (line in Coconut source)
    """Any Applicative is a semiring, elementwise."""  #380 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    def __plus__(self, other: Ap) -> Ap:  #381 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(liftA2(plus, self.getAp, other.getAp))  #381 (line in Coconut source)


    @_coconut_tco  #383 (line in Coconut source)
    def __times__(self, other: Ap) -> Ap:  #383 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(liftA2(times, self.getAp, other.getAp))  #383 (line in Coconut source)


    @_coconut_tco  #385 (line in Coconut source)
    def __fromNatural__(self, n: int) -> Ap:  #385 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(  #385 (line in Coconut source)
            (asTypeOf)  #386 (line in Coconut source)
            (  #385 (line in Coconut source)
            pure(fromNatural(n)), self.getAp))  #386 (line in Coconut source)


    @_coconut_tco  #389 (line in Coconut source)
    def __negate__(self) -> Ap:  #389 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(fmap(negate, self.getAp))  #389 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #389 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #389 (line in Coconut source)

__all__ = [  #392 (line in Coconut source)
    "Semiring",  #393 (line in Coconut source)
    "Ring",  #394 (line in Coconut source)
    "plus",  #395 (line in Coconut source)
    "times",  #396 (line in Coconut source)
    "zero",  #397 (line in Coconut source)
    "one",  #398 (line in Coconut source)
    "fromNatural",  #399 (line in Coconut source)
    "power",  #400 (line in Coconut source)
    "foldMapP",  #401 (line in Coconut source)
    "foldMapT",  #402 (line in Coconut source)
    "sum",  #403 (line in Coconut source)
    "product",  #404 (line in Coconut source)
    "sum_",  #405 (line in Coconut source)
    "product_",  #406 (line in Coconut source)
    "isZero",  #407 (line in Coconut source)
    "isOne",  #408 (line in Coconut source)
    "Add",  #409 (line in Coconut source)
    "Mul",  #410 (line in Coconut source)
    "Mod2",  #411 (line in Coconut source)
    "negate",  #412 (line in Coconut source)
    "fromInteger",  #413 (line in Coconut source)
    "fromIntegral",  #414 (line in Coconut source)
    "minus"]  #415 (line in Coconut source)
