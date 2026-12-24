#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9aac8d9a

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)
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
from prelude.base.foldable import toList  #38 (line in Coconut source)
from prelude.base.io import IO  #39 (line in Coconut source)
from prelude.base.newtype import Newtype  #40 (line in Coconut source)
from prelude.base.newtype import Wrapper  #40 (line in Coconut source)
from prelude.base.types import Maybe  #41 (line in Coconut source)
from prelude.base.types import Just  #41 (line in Coconut source)
from prelude.base.types import Nothing  #41 (line in Coconut source)
from prelude.base.types import nothing  #41 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #42 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #43 (line in Coconut source)
from prelude.Data.Map import unionWith  #44 (line in Coconut source)
from prelude.Data.Map import fromListWith  #44 (line in Coconut source)
from prelude.Data.Monoid import Ap  #45 (line in Coconut source)
from prelude.Data.Monoid import Dual  #45 (line in Coconut source)
from prelude.Data.Ord import Down  #46 (line in Coconut source)


class Semiring(T.Protocol):  #49 (line in Coconut source)
    """
    class Semiring a where
        plus        :: a -> a -> a
        zero        :: a
        times       :: a -> a -> a
        one         :: a
        fromNatural :: Natural -> a
    -- (define zero and one, or fromNatural)
    """  #58 (line in Coconut source)
    def __plus__(self, other: T.Any, /) -> T.Any:  #59 (line in Coconut source)
        ...  #59 (line in Coconut source)

    def __times__(self, other: T.Any, /) -> T.Any:  #60 (line in Coconut source)
        ...  #60 (line in Coconut source)

    def __fromNatural__(self, n: int, /) -> T.Any:  #61 (line in Coconut source)
        ...  #61 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #61 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #61 (line in Coconut source)

class Ring(Semiring, T.Protocol):  #64 (line in Coconut source)
    """
    class Semiring a => Ring a where
        negate :: a -> a
    """  #68 (line in Coconut source)
    def __negate__(self) -> T.Any:  #69 (line in Coconut source)
        ...  #69 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #69 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)

def _is_num(x: T.Any) -> bool:  #72 (line in Coconut source)
    """Whether x has Python's own arithmetic (and isn't a sequence, whose + and * do other things)."""  #73 (line in Coconut source)
    return (isinstance)(x, (_Number, _Decimal)) or (  #74 (line in Coconut source)
        hasattr(x, "__add__") and hasattr(x, "__mul__") and not hasattr(x, "__iter__") and not hasattr(x, "__len__"))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_num)  #72 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def _repeated(op: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0], x: _coconut_typevar_A_0, n: int) -> _coconut_typevar_A_0:  #79 (line in Coconut source)
    """x combined with itself with op, n > 0 times in all, by squaring."""  #80 (line in Coconut source)
    if n == 1:  #81 (line in Coconut source)
        return x  #82 (line in Coconut source)
    half = _repeated(op, x, n // 2)  #83 (line in Coconut source)
    if n % 2:  #84 (line in Coconut source)
        return _coconut_tail_call_of(op)(op(half, half), x)  #84 (line in Coconut source)
    return _coconut_tail_call_of(op)(half, half)  #84 (line in Coconut source)


# (with the zeros and ones of everything given by fromNatural)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #79 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _natural_at(n: int, example: T.Any) -> T.Any:  #90 (line in Coconut source)
        """fromNatural(n) in the semiring that example is in."""  #90 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_x_0 = example  #93 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__fromNatural__"):  #93 (line in Coconut source)
            return method(_coconut_case_x_0, "__fromNatural__")(n)  #93 (line in Coconut source)
        if n == 0:  #94 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #94 (line in Coconut source)
            if (defines)(_coconut_case_x_1, "__zero__"):  #94 (line in Coconut source)
                return method(_coconut_case_x_1, "__zero__")()  #94 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #95 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__one__"):  #95 (line in Coconut source)
            return _repeated(plus, method(_coconut_case_x_2, "__one__")(), n)  #95 (line in Coconut source)
        if _coconut.isinstance(example, bool):  #96 (line in Coconut source)
            return bool(n)  #96 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  # type: ignore  #97 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, (_Number, _Decimal)):  # type: ignore  #97 (line in Coconut source)
            return type(_coconut_case_x_3)(n)  # type: ignore  #97 (line in Coconut source)
        _coconut_case_item_0 = example  #98 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if n == 0 and _coconut.bool():  #98 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #98 (line in Coconut source)
            return nothing  #98 (line in Coconut source)
        if _coconut.isinstance(example, Just):  #99 (line in Coconut source)
            _coconut_case_x_4 = _coconut.fields_of(Just)(example)[0]  #99 (line in Coconut source)
            return Just(_natural_at(n, _coconut_case_x_4))  #99 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_1):  #100 (line in Coconut source)
            return Just(fromNatural(n))  #100 (line in Coconut source)
        _coconut_case_item_1 = example  #101 (line in Coconut source)
        if _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #101 (line in Coconut source)
            return tuple((_natural_at(n, x) for x in _coconut_case_xs_0))  #101 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #102 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_2):  #102 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #102 (line in Coconut source)
            return frozenset([(asTypeOf)(mempty, next(iter(_coconut_case_xs_1), mempty)),] if n else [])  #102 (line in Coconut source)
        _coconut_case_item_2 = example  #103 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #103 (line in Coconut source)
        if n == 0 and _coconut.bool():  #103 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_3)  #103 (line in Coconut source)
            return _coconut_frozendict()  #103 (line in Coconut source)
        _coconut_case_item_3 = example  #104 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
        if _coconut.bool():  #104 (line in Coconut source)
            _coconut_case_m_0 = _coconut_sentinel  #104 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_4)  #104 (line in Coconut source)
            if not _coconut_case_m_0:  #104 (line in Coconut source)
                return _coconut_frozendict({mempty: fromNatural(n)})  #104 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_5):  #105 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #105 (line in Coconut source)
            _coconut_where_k_0, _coconut_where_v_0 = next(iter(_coconut_case_m_1.items()))  #106 (line in Coconut source)
            return _coconut_frozendict({(asTypeOf)(mempty, _coconut_where_k_0): (asTypeOf)(fromNatural(n), _coconut_where_v_0)})  #105 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_6):  #107 (line in Coconut source)
            return IO.__pure__(fromNatural(n))  #107 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #108 (line in Coconut source)
        if (_is_function)(_coconut_case_x_5):  #108 (line in Coconut source)
            return const(fromNatural(n))  #108 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #109 (line in Coconut source)
        if (_is_num)(_coconut_case_x_6):  #109 (line in Coconut source)
            return _coconut_case_x_6 * 0 + n  #109 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #110 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_7)  #110 (line in Coconut source)


else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('2 n, example', {"n": 'int', "example": 'T.Any', "return": 'T.Any'})  #91 (line in Coconut source)
    def _natural_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """fromNatural(n) in the semiring that example is in."""  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #93 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                n = _coconut_match_set_name_n  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                if (defines)(x, "__fromNatural__"):  #93 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__fromNatural__"))(n)  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_0 = False  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #94 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                if (defines)(x, "__zero__"):  #94 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__zero__"))()  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_0 = False  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #95 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                n = _coconut_match_set_name_n  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)
                if (defines)(x, "__one__"):  #95 (line in Coconut source)

                    return _coconut_tail_call_of(_repeated)(plus, method(x, "__one__")(), n)  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_0 = False  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #96 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], bool):  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                n = _coconut_match_set_name_n  #96 (line in Coconut source)

                return bool(n)  #96 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  # type: ignore  #97 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  # type: ignore  #97 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  # type: ignore  #97 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  # type: ignore  #97 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  # type: ignore  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #97 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #97 (line in Coconut source)
                n = _coconut_match_set_name_n  # type: ignore  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #97 (line in Coconut source)
                if (isinstance)(x, (_Number, _Decimal)):  # type: ignore  #97 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(n)  # type: ignore  #97 (line in Coconut source)
                else:  # type: ignore  #97 (line in Coconut source)
                    _coconut_match_check_0 = False  # type: ignore  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                if (_coconut_match_args[0] == 0) and ((isinstance)(_coconut_match_args[1], Maybe)):  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)

                return nothing  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just):  #99 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                n = _coconut_match_set_name_n  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_natural_at(n, x))  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing):  #100 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                n = _coconut_match_set_name_n  #100 (line in Coconut source)

                return _coconut_tail_call_of(Just)(fromNatural(n))  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #101 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #101 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_11  #101 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_12):  #101 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_12  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                n = _coconut_match_set_name_n  #101 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #101 (line in Coconut source)

                return tuple((_natural_at(n, x) for x in xs))  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #102 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #102 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_13  #102 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, _Set):  #102 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_14  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                n = _coconut_match_set_name_n  #102 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #102 (line in Coconut source)

                return frozenset([(asTypeOf)(mempty, next(iter(xs), mempty)),] if n else [])  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                if (_coconut_match_args[0] == 0) and ((isinstance)(_coconut_match_args[1], _Mapping)):  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)

                return _coconut_frozendict()  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #104 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #104 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_15  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_16, _Mapping):  #104 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_16  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                n = _coconut_match_set_name_n  #104 (line in Coconut source)
                m = _coconut_match_set_name_m  #104 (line in Coconut source)
                if not m:  #104 (line in Coconut source)

                    return _coconut_frozendict({mempty: fromNatural(n)})  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_0 = False  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #105 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #105 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_17  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, _Mapping):  #105 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_18  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                n = _coconut_match_set_name_n  #105 (line in Coconut source)
                m = _coconut_match_set_name_m  #105 (line in Coconut source)

                _coconut_where_k_0, _coconut_where_v_0 = next(iter(m.items()))  #106 (line in Coconut source)
                return _coconut_frozendict({(asTypeOf)(mempty, _coconut_where_k_0): (asTypeOf)(fromNatural(n), _coconut_where_v_0)})  #105 (line in Coconut source)


        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                n = _coconut_match_set_name_n  #107 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(fromNatural(n))  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #108 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_19  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                n = _coconut_match_set_name_n  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                if (_is_function)(x):  #108 (line in Coconut source)

                    return const(fromNatural(n))  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_0 = False  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #109 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_21  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                n = _coconut_match_set_name_n  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                if (_is_num)(x):  #109 (line in Coconut source)

                    return x * 0 + n  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #110 (line in Coconut source)



        if _coconut_match_check_0 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _natural_at:', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




@_coconut_tco  #113 (line in Coconut source)
def fromNatural(n: int) -> T.Any:  #113 (line in Coconut source)
    """
    fromNatural :: Semiring a => Natural -> a
    -- one added to itself n times
    """  #117 (line in Coconut source)
    if n < 0:  #118 (line in Coconut source)
        raise ValueError("Data.Semiring.fromNatural: negative number (use fromInteger)")  #119 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(f"fromNatural({n})", _coconut_partial(_natural_at, n))  #120 (line in Coconut source)


#: zero :: Semiring a => a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNatural)  #113 (line in Coconut source)


zero: T.Any = ByType("zero", _coconut_partial(_natural_at, 0))  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)

#: one :: Semiring a => a
one: T.Any = ByType("one", _coconut_partial(_natural_at, 1))  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def plus(x: T.Any, y: T.Any) -> T.Any:  #130 (line in Coconut source)
        """
    plus :: Semiring a => a -> a -> a
    """  #130 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_item_4 = x  #135 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #135 (line in Coconut source)
        _coconut_case_item_5 = y  #135 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #135 (line in Coconut source)
        if _coconut.bool():  #135 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_7)  #135 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_8)  #135 (line in Coconut source)
            _coconut_case_x_8 = _coconut_case_item_4  #135 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_5  #135 (line in Coconut source)
            return ByType(  #135 (line in Coconut source)
                "plus", lambda example: plus((asTypeOf)(_coconut_case_x_8, example), (asTypeOf)(_coconut_case_y_0, example)))  #136 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #138 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #138 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #138 (line in Coconut source)
            _coconut_case_x_9 = x  #138 (line in Coconut source)
            return plus((asTypeOf)(_coconut_case_x_9, _coconut_case_y_1), _coconut_case_y_1)  #138 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_10):  #139 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #139 (line in Coconut source)
            _coconut_case_y_2 = y  #139 (line in Coconut source)
            return plus(_coconut_case_x_10, (asTypeOf)(_coconut_case_y_2, _coconut_case_x_10))  #139 (line in Coconut source)
        _coconut_case_y_3 = _coconut_sentinel  #140 (line in Coconut source)
        _coconut_case_x_11 = x  #140 (line in Coconut source)
        if (defines)(_coconut_case_x_11, "__plus__"):  #140 (line in Coconut source)
            return method(_coconut_case_x_11, "__plus__")(_coconut_case_y_3)  #140 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #141 (line in Coconut source)
            _coconut_case_x_12 = _coconut_case_y_4 = _coconut_sentinel  #141 (line in Coconut source)
            return _coconut_case_x_12 or _coconut_case_y_4  #141 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(_Number, _coconut.typing.cast(_Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #142 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  # type: ignore  #142 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_y_5 = _coconut_sentinel  # type: ignore  #142 (line in Coconut source)
            return _coconut_case_x_13 + _coconut_case_y_5  # type: ignore  #142 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #143 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_12):  #143 (line in Coconut source)
            _coconut_case_y_6 = _coconut_sentinel  #143 (line in Coconut source)
            return _coconut_case_y_6  #143 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #144 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_13):  #144 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #144 (line in Coconut source)
            return _coconut_case_x_14  #144 (line in Coconut source)
        _coconut_case_item_6 = x  #145 (line in Coconut source)
        _coconut_case_item_7 = y  #145 (line in Coconut source)
        if _coconut.bool():  #145 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Just)  #145 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Just)  #145 (line in Coconut source)
            _coconut_case_x_15 = _coconut.fields_of(Just)(_coconut_case_item_6)[0]  #145 (line in Coconut source)
            _coconut_case_y_7 = _coconut.fields_of(Just)(_coconut_case_item_7)[0]  #145 (line in Coconut source)
            return Just(plus(_coconut_case_x_15, _coconut_case_y_7))  #145 (line in Coconut source)
        _coconut_case_item_8 = x  #146 (line in Coconut source)
        if _coconut.bool():  #146 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_ys_0 = _coconut_sentinel  #146 (line in Coconut source)
            return tuple(map(plus, _coconut_case_xs_2, _coconut_case_ys_0))  #146 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #147 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_14):  #147 (line in Coconut source)
            _coconut_case_xs_3 = _coconut_case_ys_1 = _coconut_sentinel  #147 (line in Coconut source)
            return frozenset(_coconut_case_xs_3 | _coconut_case_ys_1)  #147 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_15):  #148 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_case_ys_2 = _coconut_sentinel  #148 (line in Coconut source)
            return unionWith(plus, _coconut_case_xs_4, _coconut_case_ys_2)  #148 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #149 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_16):  #149 (line in Coconut source)
            _coconut_case_x_16 = _coconut_case_y_8 = _coconut_sentinel  #149 (line in Coconut source)
            return liftA2(plus, _coconut_case_x_16, _coconut_case_y_8)  #149 (line in Coconut source)
        f = g = _coconut_sentinel  #150 (line in Coconut source)
        if (_is_function)(f):  #150 (line in Coconut source)
            return lambda x: plus(f(x), g(x))  #150 (line in Coconut source)
        _coconut_case_x_17 = _coconut_case_y_9 = _coconut_sentinel  #151 (line in Coconut source)
        if (_is_num)(_coconut_case_x_17):  #151 (line in Coconut source)
            return _coconut_case_x_17 + _coconut_case_y_9  #151 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #152 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_18)  #152 (line in Coconut source)


else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #133 (line in Coconut source)
    def plus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    plus :: Semiring a => a -> a -> a
    """  #130 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_1:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #135 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #135 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Polymorphic):  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #135 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, Polymorphic):  #135 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)
                y = _coconut_match_set_name_y  #135 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #135 (line in Coconut source)
                    "plus", lambda example: plus((asTypeOf)(x, example), (asTypeOf)(y, example)))  #136 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #138 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, Polymorphic):  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #138 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_27  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_1 = True  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                x = _coconut_match_set_name_x  #138 (line in Coconut source)
                y = _coconut_match_set_name_y  #138 (line in Coconut source)

                return _coconut_tail_call_of(plus)((asTypeOf)(x, y), y)  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #139 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #139 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #139 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, Polymorphic):  #139 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_29  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)
                y = _coconut_match_set_name_y  #139 (line in Coconut source)

                return _coconut_tail_call_of(plus)(x, (asTypeOf)(y, x))  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #140 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #140 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #140 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_31  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)
                y = _coconut_match_set_name_y  #140 (line in Coconut source)
                if (defines)(x, "__plus__"):  #140 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__plus__"))(y)  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_1 = False  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #141 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #141 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, bool):  #141 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #141 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_33  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)
                y = _coconut_match_set_name_y  #141 (line in Coconut source)

                return x or y  #141 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #142 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #142 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #142 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _Number):  # type: ignore  #142 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  # type: ignore  #142 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_35  # type: ignore  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #142 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #142 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #142 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #142 (line in Coconut source)

                return x + y  # type: ignore  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #143 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Nothing):  #143 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_37  #143 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                y = _coconut_match_set_name_y  #143 (line in Coconut source)

                return y  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Nothing):  #144 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                x = _coconut_match_set_name_x  #144 (line in Coconut source)

                return x  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 2:  #145 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #145 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_41, Just)) and (_coconut.isinstance(_coconut_match_temp_42, Just)):  #145 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_44[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)
                y = _coconut_match_set_name_y  #145 (line in Coconut source)

                return _coconut_tail_call_of(Just)(plus(x, y))  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #146 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #146 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_45):  #146 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_45  #146 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_46  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #146 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #146 (line in Coconut source)

                return tuple(map(plus, xs, ys))  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #147 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #147 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _Set):  #147 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_47  #147 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_48  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #147 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #147 (line in Coconut source)

                return frozenset(xs | ys)  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #148 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #148 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _Mapping):  #148 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #148 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_50  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #148 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #148 (line in Coconut source)

                return _coconut_tail_call_of(unionWith)(plus, xs, ys)  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #149 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, IO):  #149 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_51  #149 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)
                y = _coconut_match_set_name_y  #149 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(plus, x, y)  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #150 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #150 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_53  #150 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_54  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                f = _coconut_match_set_name_f  #150 (line in Coconut source)
                g = _coconut_match_set_name_g  #150 (line in Coconut source)
                if (_is_function)(f):  #150 (line in Coconut source)

                    return lambda x: plus(f(x), g(x))  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_1 = False  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #151 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #151 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_56  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                x = _coconut_match_set_name_x  #151 (line in Coconut source)
                y = _coconut_match_set_name_y  #151 (line in Coconut source)
                if (_is_num)(x):  #151 (line in Coconut source)

                    return x + y  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_1 = False  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                x = _coconut_match_set_name_x  #152 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #152 (line in Coconut source)



        if _coconut_match_check_1 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def plus:', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




if TYPE_CHECKING:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def times(x: T.Any, y: T.Any) -> T.Any:  #155 (line in Coconut source)
        """
    times :: Semiring a => a -> a -> a
    """  #155 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_item_9 = x  #160 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        _coconut_case_item_10 = y  #160 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.bool():  #160 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_17)  #160 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_18)  #160 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_item_9  #160 (line in Coconut source)
            _coconut_case_y_10 = _coconut_case_item_10  #160 (line in Coconut source)
            return ByType(  #160 (line in Coconut source)
                "times", lambda example: times((asTypeOf)(_coconut_case_x_19, example), (asTypeOf)(_coconut_case_y_10, example)))  #161 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_19):  #163 (line in Coconut source)
            _coconut_case_y_11 = _coconut_sentinel  #163 (line in Coconut source)
            _coconut_case_x_20 = x  #163 (line in Coconut source)
            return times((asTypeOf)(_coconut_case_x_20, _coconut_case_y_11), _coconut_case_y_11)  #163 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_20):  #164 (line in Coconut source)
            _coconut_case_x_21 = _coconut_sentinel  #164 (line in Coconut source)
            _coconut_case_y_12 = y  #164 (line in Coconut source)
            return times(_coconut_case_x_21, (asTypeOf)(_coconut_case_y_12, _coconut_case_x_21))  #164 (line in Coconut source)
        _coconut_case_y_13 = _coconut_sentinel  #165 (line in Coconut source)
        _coconut_case_x_22 = x  #165 (line in Coconut source)
        if (defines)(_coconut_case_x_22, "__times__"):  #165 (line in Coconut source)
            return method(_coconut_case_x_22, "__times__")(_coconut_case_y_13)  #165 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #166 (line in Coconut source)
            _coconut_case_x_23 = _coconut_case_y_14 = _coconut_sentinel  #166 (line in Coconut source)
            return _coconut_case_x_23 and _coconut_case_y_14  #166 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(_Number, _coconut.typing.cast(_Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_21):  # type: ignore  #167 (line in Coconut source)
            _coconut_case_x_24 = _coconut_case_y_15 = _coconut_sentinel  # type: ignore  #167 (line in Coconut source)
            return _coconut_case_x_24 * _coconut_case_y_15  # type: ignore  #167 (line in Coconut source)
        _coconut_case_item_11 = x  #168 (line in Coconut source)
        _coconut_case_item_12 = y  #168 (line in Coconut source)
        if _coconut.bool():  #168 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Just)  #168 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Just)  #168 (line in Coconut source)
            _coconut_case_x_25 = _coconut.fields_of(Just)(_coconut_case_item_11)[0]  #168 (line in Coconut source)
            _coconut_case_y_16 = _coconut.fields_of(Just)(_coconut_case_item_12)[0]  #168 (line in Coconut source)
            return Just(times(_coconut_case_x_25, _coconut_case_y_16))  #168 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #169 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_22):  #169 (line in Coconut source)
            _coconut_case_x_26 = _coconut_sentinel  #169 (line in Coconut source)
            return nothing  #169 (line in Coconut source)
        _coconut_case_item_13 = x  #170 (line in Coconut source)
        if _coconut.bool():  #170 (line in Coconut source)
            _coconut_case_xs_5 = _coconut_case_ys_3 = _coconut_sentinel  #170 (line in Coconut source)
            return tuple(map(times, _coconut_case_xs_5, _coconut_case_ys_3))  #170 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_23):  #171 (line in Coconut source)
            _coconut_case_xs_6 = _coconut_case_ys_4 = _coconut_sentinel  #171 (line in Coconut source)
            return frozenset((mappend(x, y) for x in _coconut_case_xs_6 for y in _coconut_case_ys_4))  #171 (line in Coconut source)
        _coconut_case_instance_24 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #172 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_24):  #172 (line in Coconut source)
            _coconut_case_xs_7 = _coconut_case_ys_5 = _coconut_sentinel  #172 (line in Coconut source)
            return fromListWith(  #172 (line in Coconut source)
                flip(plus), [(mappend(k1, k2), times(v1, v2)) for k1, v1 in _coconut_case_xs_7.items() for k2, v2 in _coconut_case_ys_5.items()])  #173 (line in Coconut source)
        _coconut_case_instance_25 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #175 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_25):  #175 (line in Coconut source)
            _coconut_case_x_27 = _coconut_case_y_17 = _coconut_sentinel  #175 (line in Coconut source)
            return liftA2(times, _coconut_case_x_27, _coconut_case_y_17)  #175 (line in Coconut source)
        f = g = _coconut_sentinel  #176 (line in Coconut source)
        if (_is_function)(f):  #176 (line in Coconut source)
            return lambda x: times(f(x), g(x))  #176 (line in Coconut source)
        _coconut_case_x_28 = _coconut_case_y_18 = _coconut_sentinel  #177 (line in Coconut source)
        if (_is_num)(_coconut_case_x_28):  #177 (line in Coconut source)
            return _coconut_case_x_28 * _coconut_case_y_18  #177 (line in Coconut source)
        _coconut_case_x_29 = _coconut_sentinel  #178 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_29)  #178 (line in Coconut source)


else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #158 (line in Coconut source)
    def times(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    times :: Semiring a => a -> a -> a
    """  #155 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #160 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Polymorphic):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #160 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_58, Polymorphic):  #160 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_58  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                y = _coconut_match_set_name_y  #160 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #160 (line in Coconut source)
                    "times", lambda example: times((asTypeOf)(x, example), (asTypeOf)(y, example)))  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #163 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_59, Polymorphic):  #163 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59  #163 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_60  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_2 = True  #163 (line in Coconut source)
            if _coconut_match_check_2:  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  #163 (line in Coconut source)
                y = _coconut_match_set_name_y  #163 (line in Coconut source)

                return _coconut_tail_call_of(times)((asTypeOf)(x, y), y)  #163 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #164 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, Polymorphic):  #164 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_62  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)
                y = _coconut_match_set_name_y  #164 (line in Coconut source)

                return _coconut_tail_call_of(times)(x, (asTypeOf)(y, x))  #164 (line in Coconut source)

        if not _coconut_match_check_2:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #165 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_64  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_2 = True  #165 (line in Coconut source)
            if _coconut_match_check_2:  #165 (line in Coconut source)
                x = _coconut_match_set_name_x  #165 (line in Coconut source)
                y = _coconut_match_set_name_y  #165 (line in Coconut source)
                if (defines)(x, "__times__"):  #165 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__times__"))(y)  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut_match_check_2 = False  #165 (line in Coconut source)

        if not _coconut_match_check_2:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #166 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #166 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_65, bool):  #166 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_65  #166 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_66  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_2 = True  #166 (line in Coconut source)
            if _coconut_match_check_2:  #166 (line in Coconut source)
                x = _coconut_match_set_name_x  #166 (line in Coconut source)
                y = _coconut_match_set_name_y  #166 (line in Coconut source)

                return x and y  #166 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #167 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #167 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #167 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Number):  # type: ignore  #167 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_67  # type: ignore  #167 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_68  # type: ignore  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #167 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #167 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #167 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #167 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #167 (line in Coconut source)

                return x * y  # type: ignore  #167 (line in Coconut source)

        if not _coconut_match_check_2:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2:  #168 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #168 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_69, Just)) and (_coconut.isinstance(_coconut_match_temp_70, Just)):  #168 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_69, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None):  #168 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_71[0]  #168 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_72[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_2 = True  #168 (line in Coconut source)
            if _coconut_match_check_2:  #168 (line in Coconut source)
                x = _coconut_match_set_name_x  #168 (line in Coconut source)
                y = _coconut_match_set_name_y  #168 (line in Coconut source)

                return _coconut_tail_call_of(Just)(times(x, y))  #168 (line in Coconut source)

        if not _coconut_match_check_2:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Maybe):  #169 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_2 = True  #169 (line in Coconut source)
            if _coconut_match_check_2:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)

                return nothing  #169 (line in Coconut source)

        if not _coconut_match_check_2:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #170 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #170 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_73):  #170 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_73  #170 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_74  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_match_check_2:  #170 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #170 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #170 (line in Coconut source)

                return tuple(map(times, xs, ys))  #170 (line in Coconut source)

        if not _coconut_match_check_2:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #171 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #171 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, _Set):  #171 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_75  #171 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_76  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #171 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #171 (line in Coconut source)

                return frozenset((mappend(x, y) for x in xs for y in ys))  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #172 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #172 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, _Mapping):  #172 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_77  #172 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_78  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #172 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #172 (line in Coconut source)

                return _coconut_tail_call_of(fromListWith)(  #172 (line in Coconut source)
                    flip(plus), [(mappend(k1, k2), times(v1, v2)) for k1, v1 in xs.items() for k2, v2 in ys.items()])  #173 (line in Coconut source)

        if not _coconut_match_check_2:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #175 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, IO):  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #175 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_2 = True  #175 (line in Coconut source)
            if _coconut_match_check_2:  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)
                y = _coconut_match_set_name_y  #175 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(times, x, y)  #175 (line in Coconut source)

        if not _coconut_match_check_2:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #176 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #176 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_81  #176 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_82  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_2 = True  #176 (line in Coconut source)
            if _coconut_match_check_2:  #176 (line in Coconut source)
                f = _coconut_match_set_name_f  #176 (line in Coconut source)
                g = _coconut_match_set_name_g  #176 (line in Coconut source)
                if (_is_function)(f):  #176 (line in Coconut source)

                    return lambda x: times(f(x), g(x))  #176 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_2 = False  #176 (line in Coconut source)

        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_83  #177 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_84  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)
                y = _coconut_match_set_name_y  #177 (line in Coconut source)
                if (_is_num)(x):  #177 (line in Coconut source)

                    return x * y  #177 (line in Coconut source)
                else:  #177 (line in Coconut source)
                    _coconut_match_check_2 = False  #177 (line in Coconut source)

        if not _coconut_match_check_2:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_2 = True  #178 (line in Coconut source)
            if _coconut_match_check_2:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #178 (line in Coconut source)



        if _coconut_match_check_2 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def times:', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def negate(x: T.Any) -> T.Any:  #181 (line in Coconut source)
        """
    negate :: Ring a => a -> a
    """  #181 (line in Coconut source)

        _coconut_case_instance_26 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_26):  #186 (line in Coconut source)
            _coconut_case_x_30 = x  #186 (line in Coconut source)
            return Deferred(_coconut_case_x_30, negate)  #186 (line in Coconut source)
        _coconut_case_x_31 = x  #187 (line in Coconut source)
        if (defines)(_coconut_case_x_31, "__negate__"):  #187 (line in Coconut source)
            return method(_coconut_case_x_31, "__negate__")()  #187 (line in Coconut source)
        _coconut_case_item_14 = x  #188 (line in Coconut source)
        if _coconut.bool():  #188 (line in Coconut source)
            _coconut_case_x_32 = _coconut_sentinel  #188 (line in Coconut source)
            return noInstance("Ring", _coconut_case_x_32)  #188 (line in Coconut source)
        _coconut_case_item_15 = x  #189 (line in Coconut source)
        if _coconut.bool():  #189 (line in Coconut source)
            xs = _coconut_sentinel  #189 (line in Coconut source)
            return tuple(map(negate, xs))  #189 (line in Coconut source)
        _coconut_case_instance_27 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_27):  #190 (line in Coconut source)
            m = _coconut_sentinel  #190 (line in Coconut source)
            return fmap(negate, m)  #190 (line in Coconut source)
        _coconut_case_instance_28 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_28):  #191 (line in Coconut source)
            _coconut_case_x_33 = _coconut_sentinel  #191 (line in Coconut source)
            return fmap(negate, _coconut_case_x_33)  #191 (line in Coconut source)
        f = _coconut_sentinel  #192 (line in Coconut source)
        if (_is_function)(f):  #192 (line in Coconut source)
            return _coconut_base_compose(f, (negate, 0, False))  #192 (line in Coconut source)
        _coconut_case_x_34 = _coconut_sentinel  #193 (line in Coconut source)
        if (_is_num)(_coconut_case_x_34):  #193 (line in Coconut source)
            return -_coconut_case_x_34  #193 (line in Coconut source)
        _coconut_case_x_35 = _coconut_sentinel  #194 (line in Coconut source)
        return noInstance("Ring", _coconut_case_x_35)  #194 (line in Coconut source)


else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #184 (line in Coconut source)
    def negate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
        """
    negate :: Ring a => a -> a
    """  #181 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #181 (line in Coconut source)
        if not _coconut_match_check_3:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #186 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_85, Polymorphic):  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_3 = True  #186 (line in Coconut source)
            if _coconut_match_check_3:  #186 (line in Coconut source)
                x = _coconut_match_set_name_x  #186 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(x, negate)  #186 (line in Coconut source)

        if not _coconut_match_check_3:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #187 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_86  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_3 = True  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  #187 (line in Coconut source)
                if (defines)(x, "__negate__"):  #187 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__negate__"))()  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_3 = False  #187 (line in Coconut source)

        if not _coconut_match_check_3:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #188 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_87, (bool, Maybe, _Set)):  #188 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_3 = True  #188 (line in Coconut source)
            if _coconut_match_check_3:  #188 (line in Coconut source)
                x = _coconut_match_set_name_x  #188 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Ring", x)  #188 (line in Coconut source)

        if not _coconut_match_check_3:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #189 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_88):  #189 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_88  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_3 = True  #189 (line in Coconut source)
            if _coconut_match_check_3:  #189 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #189 (line in Coconut source)

                return tuple(map(negate, xs))  #189 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #190 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_89, _Mapping):  #190 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_89  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_3 = True  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                m = _coconut_match_set_name_m  #190 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(negate, m)  #190 (line in Coconut source)

        if not _coconut_match_check_3:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_90, IO):  #191 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_90  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_3 = True  #191 (line in Coconut source)
            if _coconut_match_check_3:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(negate, x)  #191 (line in Coconut source)

        if not _coconut_match_check_3:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #192 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_91  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_3 = True  #192 (line in Coconut source)
            if _coconut_match_check_3:  #192 (line in Coconut source)
                f = _coconut_match_set_name_f  #192 (line in Coconut source)
                if (_is_function)(f):  #192 (line in Coconut source)

                    return _coconut_base_compose(f, (negate, 0, False))  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_3 = False  #192 (line in Coconut source)

        if not _coconut_match_check_3:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #193 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_92  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_3 = True  #193 (line in Coconut source)
            if _coconut_match_check_3:  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)
                if (_is_num)(x):  #193 (line in Coconut source)

                    return -x  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_3 = False  #193 (line in Coconut source)

        if not _coconut_match_check_3:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #194 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_93  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_3 = True  #194 (line in Coconut source)
            if _coconut_match_check_3:  #194 (line in Coconut source)
                x = _coconut_match_set_name_x  #194 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Ring", x)  #194 (line in Coconut source)



        if _coconut_match_check_3 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def negate:', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def minus(x: T.Any, y: T.Any) -> T.Any:  #197 (line in Coconut source)
    """
    minus :: Ring a => a -> a -> a
    minus = (-)
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of((plus))(x, negate(y))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def fromInteger(n: int) -> T.Any:  #205 (line in Coconut source)
    """
    fromInteger :: Ring a => Integer -> a
    """  #208 (line in Coconut source)
    if n >= 0:  #209 (line in Coconut source)
        return _coconut_tail_call_of(fromNatural)(n)  #209 (line in Coconut source)
    return _coconut_tail_call_of(negate)(fromNatural(-n))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #205 (line in Coconut source)


fromIntegral = fromInteger  #212 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def power(x: T.Any, n: int) -> T.Any:  #215 (line in Coconut source)
    """
    power :: (Semiring a, Integral b) => a -> b -> a
    power = (^)
    -- by squaring, so in about log2(n) steps
    """  #220 (line in Coconut source)
    if n < 0:  #221 (line in Coconut source)
        raise ValueError("Data.Semiring.power: negative power")  #222 (line in Coconut source)
    if n:  #223 (line in Coconut source)
        return _coconut_tail_call_of(_repeated)(times, x, n)  #223 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(one, x)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #215 (line in Coconut source)


def sum(xs: T.Any) -> T.Any:  #226 (line in Coconut source)
    """
    sum :: (Foldable t, Semiring a) => t a -> a
    """  #229 (line in Coconut source)
    return reduce(plus, toList(xs), zero)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #226 (line in Coconut source)


def product(xs: T.Any) -> T.Any:  #233 (line in Coconut source)
    """
    product :: (Foldable t, Semiring a) => t a -> a
    """  #236 (line in Coconut source)
    return reduce(times, toList(xs), one)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #233 (line in Coconut source)


sum_ = sum  #240 (line in Coconut source)
product_ = product  #241 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def foldMapP(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #244 (line in Coconut source)
    """
    foldMapP :: (Foldable t, Semiring s) => (a -> s) -> t a -> s
    -- the sum of func(x) for each x
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(sum)(map(func, toList(xs)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapP)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def foldMapT(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    foldMapT :: (Foldable t, Semiring s) => (a -> s) -> t a -> s
    -- the product of func(x) for each x
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(product)(map(func, toList(xs)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapT)  #252 (line in Coconut source)


def isZero(x: T.Any) -> bool:  #260 (line in Coconut source)
    """
    isZero :: (Eq a, Semiring a) => a -> Bool
    """  #263 (line in Coconut source)
    return x == ((asTypeOf)(zero, x))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZero)  #260 (line in Coconut source)


def isOne(x: T.Any) -> bool:  #267 (line in Coconut source)
    """
    isOne :: (Eq a, Semiring a) => a -> Bool
    """  #270 (line in Coconut source)
    return x == ((asTypeOf)(one, x))  #271 (line in Coconut source)


# Wrappers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOne)  #267 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #277 (line in Coconut source)
if TYPE_CHECKING:  #277 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #277 (line in Coconut source)
        __match_args__ = ('getAdd',)  #277 (line in Coconut source)
        def __new__(cls, getAdd: '_coconut_typevar_A_1'):  #277 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #277 (line in Coconut source)
        @_coconut.property  #277 (line in Coconut source)
        def getAdd(self) -> '_coconut_typevar_A_1':  #277 (line in Coconut source)
            raise _coconut.NotImplementedError()  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.NamedTuple("Add", [("getAdd", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #277 (line in Coconut source)
        __slots__ = ()  #277 (line in Coconut source)
class Add(_coconut_data_fields_Add[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #277 (line in Coconut source)
    """
    newtype Add a = Add {getAdd :: a}
    -- the Monoid under plus (as Sum is for numbers)
    """  #281 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('getAdd',)  #277 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #277 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #277 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        getAdd: _coconut_typevar_A_1  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAdd,) = _coconut.data_field_getters(1)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)

    def __mappend__(self, other: Add[_coconut_typevar_A_1]) -> Add[_coconut_typevar_A_1]:  #282 (line in Coconut source)
        return Add(plus(self.getAdd, other.getAdd))  #282 (line in Coconut source)


    @staticmethod  #284 (line in Coconut source)
    def __mempty__() -> Add[T.Any]:  #285 (line in Coconut source)
        return Add(zero)  #285 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAdd',))  #285 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #288 (line in Coconut source)
if TYPE_CHECKING:  #288 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #288 (line in Coconut source)
        __match_args__ = ('getMul',)  #288 (line in Coconut source)
        def __new__(cls, getMul: '_coconut_typevar_A_2'):  #288 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #288 (line in Coconut source)
        @_coconut.property  #288 (line in Coconut source)
        def getMul(self) -> '_coconut_typevar_A_2':  #288 (line in Coconut source)
            raise _coconut.NotImplementedError()  #288 (line in Coconut source)
else:  #288 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.NamedTuple("Mul", [("getMul", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #288 (line in Coconut source)
        __slots__ = ()  #288 (line in Coconut source)
class Mul(_coconut_data_fields_Mul[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #288 (line in Coconut source)
    """
    newtype Mul a = Mul {getMul :: a}
    -- the Monoid under times (as Product is for numbers)
    """  #292 (line in Coconut source)
    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ('getMul',)  #288 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #288 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #288 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        getMul: _coconut_typevar_A_2  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #288 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #288 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMul,) = _coconut.data_field_getters(1)  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)

    def __mappend__(self, other: Mul[_coconut_typevar_A_2]) -> Mul[_coconut_typevar_A_2]:  #293 (line in Coconut source)
        return Mul(times(self.getMul, other.getMul))  #293 (line in Coconut source)


    @staticmethod  #295 (line in Coconut source)
    def __mempty__() -> Mul[T.Any]:  #296 (line in Coconut source)
        return Mul(one)  #296 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMul',))  #296 (line in Coconut source)

class Mod2(_coconut.typing.NamedTuple("Mod2", [("getMod2", 'bool')]), Wrapper):  #299 (line in Coconut source)
    """
    newtype Mod2 = Mod2 {getMod2 :: Bool}
    -- the integers modulo 2, where plus is xor
    """  #303 (line in Coconut source)
    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ('getMod2',)  #299 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        getMod2: bool  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMod2,) = _coconut.data_field_getters(1)  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)

    def __plus__(self, other: Mod2) -> Mod2:  #304 (line in Coconut source)
        return Mod2(self.getMod2 != other.getMod2)  #304 (line in Coconut source)


    def __times__(self, other: Mod2) -> Mod2:  #306 (line in Coconut source)
        return Mod2(self.getMod2 and other.getMod2)  #306 (line in Coconut source)


    @staticmethod  #308 (line in Coconut source)
    def __fromNatural__(n: int) -> Mod2:  #309 (line in Coconut source)
        return Mod2(n % 2 == 1)  #309 (line in Coconut source)


    def __negate__(self) -> Mod2:  #311 (line in Coconut source)
        return self  #311 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMod2',))  #311 (line in Coconut source)

@instance(Identity, Down, Const)  #314 (line in Coconut source)
class _Wrapped(Wrapper):  #315 (line in Coconut source)
    """A wrapper is a semiring in the same way as what it wraps."""  #316 (line in Coconut source)
    @_coconut_tco  # type: ignore  #317 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Any:  # type: ignore  #317 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(plus(self.unwrap(), other.unwrap()))  # type: ignore  #317 (line in Coconut source)


    @_coconut_tco  # type: ignore  #319 (line in Coconut source)
    def __times__(self, other: T.Any) -> T.Any:  # type: ignore  #319 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(times(self.unwrap(), other.unwrap()))  # type: ignore  #319 (line in Coconut source)


    @_coconut_tco  # type: ignore  #321 (line in Coconut source)
    def __fromNatural__(self, n: int) -> T.Any:  # type: ignore  #321 (line in Coconut source)
        return _coconut_tail_call_of(type(self))((asTypeOf)(fromNatural(n), self.unwrap()))  # type: ignore  #321 (line in Coconut source)


    @_coconut_tco  # type: ignore  #323 (line in Coconut source)
    def __negate__(self) -> T.Any:  # type: ignore  #323 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(negate(self.unwrap()))  # type: ignore  #323 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore  #323 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #323 (line in Coconut source)

@instance(Dual)  #326 (line in Coconut source)
class _Dual(Dual):  #327 (line in Coconut source)
    """Dual swaps the arguments of plus and times."""  #328 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    def __plus__(self, other: Dual) -> Dual:  #329 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(plus(other.getDual, self.getDual))  #329 (line in Coconut source)


    @_coconut_tco  #331 (line in Coconut source)
    def __times__(self, other: Dual) -> Dual:  #331 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(times(other.getDual, self.getDual))  #331 (line in Coconut source)


    @_coconut_tco  #333 (line in Coconut source)
    def __fromNatural__(self, n: int) -> Dual:  #333 (line in Coconut source)
        return _coconut_tail_call_of(Dual)((asTypeOf)(fromNatural(n), self.getDual))  #333 (line in Coconut source)


    @_coconut_tco  #335 (line in Coconut source)
    def __negate__(self) -> Dual:  #335 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(negate(self.getDual))  #335 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #335 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #335 (line in Coconut source)

@instance(Ap)  #338 (line in Coconut source)
class _Ap(Ap):  #339 (line in Coconut source)
    """Any Applicative is a semiring, elementwise."""  #340 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def __plus__(self, other: Ap) -> Ap:  #341 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(liftA2(plus, self.getAp, other.getAp))  #341 (line in Coconut source)


    @_coconut_tco  #343 (line in Coconut source)
    def __times__(self, other: Ap) -> Ap:  #343 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(liftA2(times, self.getAp, other.getAp))  #343 (line in Coconut source)


    @_coconut_tco  #345 (line in Coconut source)
    def __fromNatural__(self, n: int) -> Ap:  #345 (line in Coconut source)
        return _coconut_tail_call_of(Ap)((asTypeOf)(pure(fromNatural(n)), self.getAp))  #345 (line in Coconut source)


    @_coconut_tco  #347 (line in Coconut source)
    def __negate__(self) -> Ap:  #347 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(fmap(negate, self.getAp))  #347 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #347 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #347 (line in Coconut source)

__all__ = [  #350 (line in Coconut source)
    "Semiring",  #351 (line in Coconut source)
    "Ring",  #352 (line in Coconut source)
    "plus",  #353 (line in Coconut source)
    "times",  #354 (line in Coconut source)
    "zero",  #355 (line in Coconut source)
    "one",  #356 (line in Coconut source)
    "fromNatural",  #357 (line in Coconut source)
    "power",  #358 (line in Coconut source)
    "foldMapP",  #359 (line in Coconut source)
    "foldMapT",  #360 (line in Coconut source)
    "sum",  #361 (line in Coconut source)
    "product",  #362 (line in Coconut source)
    "sum_",  #363 (line in Coconut source)
    "product_",  #364 (line in Coconut source)
    "isZero",  #365 (line in Coconut source)
    "isOne",  #366 (line in Coconut source)
    "Add",  #367 (line in Coconut source)
    "Mul",  #368 (line in Coconut source)
    "Mod2",  #369 (line in Coconut source)
    "negate",  #370 (line in Coconut source)
    "fromInteger",  #371 (line in Coconut source)
    "fromIntegral",  #372 (line in Coconut source)
    "minus"]  #373 (line in Coconut source)
