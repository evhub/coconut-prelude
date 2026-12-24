#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23a966d4

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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

@_coconut_tco  #92 (line in Coconut source)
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
            _coconut_case_x_4 = _coconut.fields_of(Just)(example)[0]  #112 (line in Coconut source)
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
        if _coconut.is_instance(example, _coconut_case_instance_5):  #120 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #120 (line in Coconut source)
            _coconut_where_k_0, _coconut_where_v_0 = next(iter(_coconut_case_m_1.items()))  #121 (line in Coconut source)
            return _coconut_frozendict({(asTypeOf)(mempty, _coconut_where_k_0): (asTypeOf)(fromNatural(n), _coconut_where_v_0)})  #120 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_6):  #122 (line in Coconut source)
            return IO.__pure__(fromNatural(n))  #122 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #123 (line in Coconut source)
        if (_is_function)(_coconut_case_x_5):  #123 (line in Coconut source)
            return const(fromNatural(n))  #123 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #124 (line in Coconut source)
        if (_is_num)(_coconut_case_x_6):  #124 (line in Coconut source)
            return _coconut_case_x_6 * 0 + n  #124 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #125 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_7)  #125 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('2 n, example', {"n": 'int', "example": 'T.Any', "return": 'T.Any'})  #104 (line in Coconut source)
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
                if (isinstance)(_coconut_match_args[1], bool):  #109 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_7, Just):  #112 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                n = _coconut_match_set_name_n  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_natural_at(n, x))  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing):  #113 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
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

                _coconut_where_k_0, _coconut_where_v_0 = next(iter(m.items()))  #121 (line in Coconut source)
                return _coconut_frozendict({(asTypeOf)(mempty, _coconut_where_k_0): (asTypeOf)(fromNatural(n), _coconut_where_v_0)})  #120 (line in Coconut source)


        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #122 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                n = _coconut_match_set_name_n  #122 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(fromNatural(n))  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #123 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_19  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                n = _coconut_match_set_name_n  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                if (_is_function)(x):  #123 (line in Coconut source)

                    return const(fromNatural(n))  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #124 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_21  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                n = _coconut_match_set_name_n  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                if (_is_num)(x):  #124 (line in Coconut source)

                    return x * 0 + n  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_0 = False  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_23  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #125 (line in Coconut source)



        if _coconut_match_check_0 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _natural_at:', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




@_coconut_tco  #128 (line in Coconut source)
def fromNatural(n: int) -> T.Any:  #128 (line in Coconut source)
    """
    fromNatural :: Semiring a => Natural -> a
    -- one added to itself n times
    """  #132 (line in Coconut source)
    if n < 0:  #133 (line in Coconut source)
        raise ValueError("Data.Semiring.fromNatural: negative number (use fromInteger)")  #134 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(f"fromNatural({n})", _coconut_partial(_natural_at, n))  #135 (line in Coconut source)


#: zero :: Semiring a => a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNatural)  #128 (line in Coconut source)


zero: T.Any = ByType("zero", _coconut_partial(_natural_at, 0))  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)

#: one :: Semiring a => a
one: T.Any = ByType("one", _coconut_partial(_natural_at, 1))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def plus(x: T.Any, y: T.Any) -> T.Any:  #145 (line in Coconut source)
        """
    plus :: Semiring a => a -> a -> a
    """  #145 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_item_4 = x  #150 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #150 (line in Coconut source)
        _coconut_case_item_5 = y  #150 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #150 (line in Coconut source)
        if _coconut.bool():  #150 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_7)  #150 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_8)  #150 (line in Coconut source)
            _coconut_case_x_8 = _coconut_case_item_4  #150 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_5  #150 (line in Coconut source)
            return ByType(  #150 (line in Coconut source)
                "plus", lambda example: plus((asTypeOf)(_coconut_case_x_8, example), (asTypeOf)(_coconut_case_y_0, example)))  #151 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #153 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #153 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #153 (line in Coconut source)
            _coconut_case_x_9 = x  #153 (line in Coconut source)
            return plus((asTypeOf)(_coconut_case_x_9, _coconut_case_y_1), _coconut_case_y_1)  #153 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_10):  #154 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #154 (line in Coconut source)
            _coconut_case_y_2 = y  #154 (line in Coconut source)
            return plus(_coconut_case_x_10, (asTypeOf)(_coconut_case_y_2, _coconut_case_x_10))  #154 (line in Coconut source)
        _coconut_case_y_3 = _coconut_sentinel  #155 (line in Coconut source)
        _coconut_case_x_11 = x  #155 (line in Coconut source)
        if (defines)(_coconut_case_x_11, "__plus__"):  #155 (line in Coconut source)
            return method(_coconut_case_x_11, "__plus__")(_coconut_case_y_3)  #155 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #156 (line in Coconut source)
            _coconut_case_x_12 = _coconut_case_y_4 = _coconut_sentinel  #156 (line in Coconut source)
            return _coconut_case_x_12 or _coconut_case_y_4  #156 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(_Number, _coconut.typing.cast(_Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #157 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  # type: ignore  #157 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_y_5 = _coconut_sentinel  # type: ignore  #157 (line in Coconut source)
            return _coconut_case_x_13 + _coconut_case_y_5  # type: ignore  #157 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #158 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_12):  #158 (line in Coconut source)
            _coconut_case_y_6 = _coconut_sentinel  #158 (line in Coconut source)
            return _coconut_case_y_6  #158 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_13):  #159 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #159 (line in Coconut source)
            return _coconut_case_x_14  #159 (line in Coconut source)
        _coconut_case_item_6 = x  #160 (line in Coconut source)
        _coconut_case_item_7 = y  #160 (line in Coconut source)
        if _coconut.bool():  #160 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Just)  #160 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Just)  #160 (line in Coconut source)
            _coconut_case_x_15 = _coconut.fields_of(Just)(_coconut_case_item_6)[0]  #160 (line in Coconut source)
            _coconut_case_y_7 = _coconut.fields_of(Just)(_coconut_case_item_7)[0]  #160 (line in Coconut source)
            return Just(plus(_coconut_case_x_15, _coconut_case_y_7))  #160 (line in Coconut source)
        _coconut_case_item_8 = x  #161 (line in Coconut source)
        if _coconut.bool():  #161 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_ys_0 = _coconut_sentinel  #161 (line in Coconut source)
            return tuple(map(plus, _coconut_case_xs_2, _coconut_case_ys_0))  #161 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #162 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_14):  #162 (line in Coconut source)
            _coconut_case_xs_3 = _coconut_case_ys_1 = _coconut_sentinel  #162 (line in Coconut source)
            return frozenset(_coconut_case_xs_3 | _coconut_case_ys_1)  #162 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_15):  #163 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_case_ys_2 = _coconut_sentinel  #163 (line in Coconut source)
            return unionWith(plus, _coconut_case_xs_4, _coconut_case_ys_2)  #163 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #164 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_16):  #164 (line in Coconut source)
            _coconut_case_x_16 = _coconut_case_y_8 = _coconut_sentinel  #164 (line in Coconut source)
            return liftA2(plus, _coconut_case_x_16, _coconut_case_y_8)  #164 (line in Coconut source)
        f = g = _coconut_sentinel  #165 (line in Coconut source)
        if (_is_function)(f):  #165 (line in Coconut source)
            return lambda x: plus(f(x), g(x))  #165 (line in Coconut source)
        _coconut_case_x_17 = _coconut_case_y_9 = _coconut_sentinel  #166 (line in Coconut source)
        if (_is_num)(_coconut_case_x_17):  #166 (line in Coconut source)
            return _coconut_case_x_17 + _coconut_case_y_9  #166 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #167 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_18)  #167 (line in Coconut source)


else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #148 (line in Coconut source)
    def plus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """
    plus :: Semiring a => a -> a -> a
    """  #145 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #150 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Polymorphic):  #150 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #150 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, Polymorphic):  #150 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_25  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                x = _coconut_match_set_name_x  #150 (line in Coconut source)
                y = _coconut_match_set_name_y  #150 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #150 (line in Coconut source)
                    "plus", lambda example: plus((asTypeOf)(x, example), (asTypeOf)(y, example)))  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #153 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, Polymorphic):  #153 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #153 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_27  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                x = _coconut_match_set_name_x  #153 (line in Coconut source)
                y = _coconut_match_set_name_y  #153 (line in Coconut source)

                return _coconut_tail_call_of(plus)((asTypeOf)(x, y), y)  #153 (line in Coconut source)

        if not _coconut_match_check_1:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #154 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #154 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, Polymorphic):  #154 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_29  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_match_check_1:  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)
                y = _coconut_match_set_name_y  #154 (line in Coconut source)

                return _coconut_tail_call_of(plus)(x, (asTypeOf)(y, x))  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #155 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_30  #155 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_31  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                x = _coconut_match_set_name_x  #155 (line in Coconut source)
                y = _coconut_match_set_name_y  #155 (line in Coconut source)
                if (defines)(x, "__plus__"):  #155 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__plus__"))(y)  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_1 = False  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #156 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, bool):  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #156 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_33  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)
                y = _coconut_match_set_name_y  #156 (line in Coconut source)

                return x or y  #156 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #157 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #157 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #157 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, _Number):  # type: ignore  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  # type: ignore  #157 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_35  # type: ignore  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #157 (line in Coconut source)
                        _coconut_match_check_1 = True  # type: ignore  #157 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #157 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #157 (line in Coconut source)

                return x + y  # type: ignore  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Nothing):  #158 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_37  #158 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                y = _coconut_match_set_name_y  #158 (line in Coconut source)

                return y  #158 (line in Coconut source)

        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Nothing):  #159 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                x = _coconut_match_set_name_x  #159 (line in Coconut source)

                return x  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2:  #160 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #160 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_41, Just)) and (_coconut.isinstance(_coconut_match_temp_42, Just)):  #160 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #160 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_44[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)
                y = _coconut_match_set_name_y  #160 (line in Coconut source)

                return _coconut_tail_call_of(Just)(plus(x, y))  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #161 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #161 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_45):  #161 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_45  #161 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_46  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #161 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #161 (line in Coconut source)

                return tuple(map(plus, xs, ys))  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #162 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #162 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_47, _Set):  #162 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_47  #162 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_48  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #162 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #162 (line in Coconut source)

                return frozenset(xs | ys)  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #163 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #163 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, _Mapping):  #163 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #163 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_50  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #163 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #163 (line in Coconut source)

                return _coconut_tail_call_of(unionWith)(plus, xs, ys)  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #164 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_51, IO):  #164 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_51  #164 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)
                y = _coconut_match_set_name_y  #164 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(plus, x, y)  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #165 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #165 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_53  #165 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_54  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                f = _coconut_match_set_name_f  #165 (line in Coconut source)
                g = _coconut_match_set_name_g  #165 (line in Coconut source)
                if (_is_function)(f):  #165 (line in Coconut source)

                    return lambda x: plus(f(x), g(x))  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut_match_check_1 = False  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #166 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #166 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #166 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_56  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                x = _coconut_match_set_name_x  #166 (line in Coconut source)
                y = _coconut_match_set_name_y  #166 (line in Coconut source)
                if (_is_num)(x):  #166 (line in Coconut source)

                    return x + y  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut_match_check_1 = False  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                x = _coconut_match_set_name_x  #167 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #167 (line in Coconut source)



        if _coconut_match_check_1 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def plus:', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def times(x: T.Any, y: T.Any) -> T.Any:  #170 (line in Coconut source)
        """
    times :: Semiring a => a -> a -> a
    """  #170 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_item_9 = x  #175 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #175 (line in Coconut source)
        _coconut_case_item_10 = y  #175 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #175 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_17)  #175 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_18)  #175 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_item_9  #175 (line in Coconut source)
            _coconut_case_y_10 = _coconut_case_item_10  #175 (line in Coconut source)
            return ByType(  #175 (line in Coconut source)
                "times", lambda example: times((asTypeOf)(_coconut_case_x_19, example), (asTypeOf)(_coconut_case_y_10, example)))  #176 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_19):  #178 (line in Coconut source)
            _coconut_case_y_11 = _coconut_sentinel  #178 (line in Coconut source)
            _coconut_case_x_20 = x  #178 (line in Coconut source)
            return times((asTypeOf)(_coconut_case_x_20, _coconut_case_y_11), _coconut_case_y_11)  #178 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #179 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_20):  #179 (line in Coconut source)
            _coconut_case_x_21 = _coconut_sentinel  #179 (line in Coconut source)
            _coconut_case_y_12 = y  #179 (line in Coconut source)
            return times(_coconut_case_x_21, (asTypeOf)(_coconut_case_y_12, _coconut_case_x_21))  #179 (line in Coconut source)
        _coconut_case_y_13 = _coconut_sentinel  #180 (line in Coconut source)
        _coconut_case_x_22 = x  #180 (line in Coconut source)
        if (defines)(_coconut_case_x_22, "__times__"):  #180 (line in Coconut source)
            return method(_coconut_case_x_22, "__times__")(_coconut_case_y_13)  #180 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #181 (line in Coconut source)
            _coconut_case_x_23 = _coconut_case_y_14 = _coconut_sentinel  #181 (line in Coconut source)
            return _coconut_case_x_23 and _coconut_case_y_14  #181 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(_Number, _coconut.typing.cast(_Number, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #182 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_21):  # type: ignore  #182 (line in Coconut source)
            _coconut_case_x_24 = _coconut_case_y_15 = _coconut_sentinel  # type: ignore  #182 (line in Coconut source)
            return _coconut_case_x_24 * _coconut_case_y_15  # type: ignore  #182 (line in Coconut source)
        _coconut_case_item_11 = x  #183 (line in Coconut source)
        _coconut_case_item_12 = y  #183 (line in Coconut source)
        if _coconut.bool():  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Just)  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, Just)  #183 (line in Coconut source)
            _coconut_case_x_25 = _coconut.fields_of(Just)(_coconut_case_item_11)[0]  #183 (line in Coconut source)
            _coconut_case_y_16 = _coconut.fields_of(Just)(_coconut_case_item_12)[0]  #183 (line in Coconut source)
            return Just(times(_coconut_case_x_25, _coconut_case_y_16))  #183 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #184 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_22):  #184 (line in Coconut source)
            _coconut_case_x_26 = _coconut_sentinel  #184 (line in Coconut source)
            return nothing  #184 (line in Coconut source)
        _coconut_case_item_13 = x  #185 (line in Coconut source)
        if _coconut.bool():  #185 (line in Coconut source)
            _coconut_case_xs_5 = _coconut_case_ys_3 = _coconut_sentinel  #185 (line in Coconut source)
            return tuple(map(times, _coconut_case_xs_5, _coconut_case_ys_3))  #185 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(_Set, _coconut.typing.cast(_Set, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_23):  #186 (line in Coconut source)
            _coconut_case_xs_6 = _coconut_case_ys_4 = _coconut_sentinel  #186 (line in Coconut source)
            return frozenset((mappend(x, y) for x in _coconut_case_xs_6 for y in _coconut_case_ys_4))  #186 (line in Coconut source)
        _coconut_case_instance_24 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_24):  #187 (line in Coconut source)
            _coconut_case_xs_7 = _coconut_case_ys_5 = _coconut_sentinel  #187 (line in Coconut source)
            return fromListWith(  #187 (line in Coconut source)
                flip(plus), [  #188 (line in Coconut source)
                    (mappend(k1, k2), times(v1, v2))  #190 (line in Coconut source)
                    for k1, v1 in _coconut_case_xs_7.items()  #191 (line in Coconut source)
                    for k2, v2 in _coconut_case_ys_5.items()])  #192 (line in Coconut source)
        _coconut_case_instance_25 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #195 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_25):  #195 (line in Coconut source)
            _coconut_case_x_27 = _coconut_case_y_17 = _coconut_sentinel  #195 (line in Coconut source)
            return liftA2(times, _coconut_case_x_27, _coconut_case_y_17)  #195 (line in Coconut source)
        f = g = _coconut_sentinel  #196 (line in Coconut source)
        if (_is_function)(f):  #196 (line in Coconut source)
            return lambda x: times(f(x), g(x))  #196 (line in Coconut source)
        _coconut_case_x_28 = _coconut_case_y_18 = _coconut_sentinel  #197 (line in Coconut source)
        if (_is_num)(_coconut_case_x_28):  #197 (line in Coconut source)
            return _coconut_case_x_28 * _coconut_case_y_18  #197 (line in Coconut source)
        _coconut_case_x_29 = _coconut_sentinel  #198 (line in Coconut source)
        return noInstance("Semiring", _coconut_case_x_29)  #198 (line in Coconut source)


else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #173 (line in Coconut source)
    def times(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """
    times :: Semiring a => a -> a -> a
    """  #170 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_2:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #175 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, Polymorphic):  #175 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #175 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_58, Polymorphic):  #175 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_58  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_2 = True  #175 (line in Coconut source)
            if _coconut_match_check_2:  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  #175 (line in Coconut source)
                y = _coconut_match_set_name_y  #175 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #175 (line in Coconut source)
                    "times", lambda example: times((asTypeOf)(x, example), (asTypeOf)(y, example)))  #176 (line in Coconut source)

        if not _coconut_match_check_2:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #178 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #178 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_59, Polymorphic):  #178 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59  #178 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_60  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_2 = True  #178 (line in Coconut source)
            if _coconut_match_check_2:  #178 (line in Coconut source)
                x = _coconut_match_set_name_x  #178 (line in Coconut source)
                y = _coconut_match_set_name_y  #178 (line in Coconut source)

                return _coconut_tail_call_of(times)((asTypeOf)(x, y), y)  #178 (line in Coconut source)

        if not _coconut_match_check_2:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #179 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #179 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #179 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_62, Polymorphic):  #179 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_62  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_2 = True  #179 (line in Coconut source)
            if _coconut_match_check_2:  #179 (line in Coconut source)
                x = _coconut_match_set_name_x  #179 (line in Coconut source)
                y = _coconut_match_set_name_y  #179 (line in Coconut source)

                return _coconut_tail_call_of(times)(x, (asTypeOf)(y, x))  #179 (line in Coconut source)

        if not _coconut_match_check_2:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #180 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #180 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_63  #180 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_64  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)
                y = _coconut_match_set_name_y  #180 (line in Coconut source)
                if (defines)(x, "__times__"):  #180 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__times__"))(y)  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_2 = False  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #181 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_65, bool):  #181 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_65  #181 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_66  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)
                y = _coconut_match_set_name_y  #181 (line in Coconut source)

                return x and y  #181 (line in Coconut source)

        if not _coconut_match_check_2:  # type: ignore  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #182 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #182 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #182 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_67, _Number):  # type: ignore  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_67  # type: ignore  #182 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_68  # type: ignore  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #182 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #182 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #182 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #182 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #182 (line in Coconut source)

                return x * y  # type: ignore  #182 (line in Coconut source)

        if not _coconut_match_check_2:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2:  #183 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #183 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #183 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_69, Just)) and (_coconut.isinstance(_coconut_match_temp_70, Just)):  #183 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_69, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Just, 'Just', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None):  #183 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_71[0]  #183 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_72[0]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                x = _coconut_match_set_name_x  #183 (line in Coconut source)
                y = _coconut_match_set_name_y  #183 (line in Coconut source)

                return _coconut_tail_call_of(Just)(times(x, y))  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Maybe):  #184 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return nothing  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #185 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #185 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_73):  #185 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_73  #185 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_74  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_2 = True  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #185 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #185 (line in Coconut source)

                return tuple(map(times, xs, ys))  #185 (line in Coconut source)

        if not _coconut_match_check_2:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #186 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #186 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_75, _Set):  #186 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_75  #186 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_76  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #186 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #186 (line in Coconut source)

                return frozenset((mappend(x, y) for x in xs for y in ys))  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #187 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #187 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, _Mapping):  #187 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_77  #187 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_78  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #187 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #187 (line in Coconut source)

                return _coconut_tail_call_of(fromListWith)(  #187 (line in Coconut source)
                    flip(plus), [  #188 (line in Coconut source)
                        (mappend(k1, k2), times(v1, v2))  #190 (line in Coconut source)
                        for k1, v1 in xs.items()  #191 (line in Coconut source)
                        for k2, v2 in ys.items()])  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #195 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #195 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_79, IO):  #195 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #195 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_2 = True  #195 (line in Coconut source)
            if _coconut_match_check_2:  #195 (line in Coconut source)
                x = _coconut_match_set_name_x  #195 (line in Coconut source)
                y = _coconut_match_set_name_y  #195 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(times, x, y)  #195 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #196 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #196 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_81  #196 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_82  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)
                f = _coconut_match_set_name_f  #196 (line in Coconut source)
                g = _coconut_match_set_name_g  #196 (line in Coconut source)
                if (_is_function)(f):  #196 (line in Coconut source)

                    return lambda x: times(f(x), g(x))  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_2 = False  #196 (line in Coconut source)

        if not _coconut_match_check_2:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #197 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #197 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_83  #197 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_84  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_2 = True  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)
                x = _coconut_match_set_name_x  #197 (line in Coconut source)
                y = _coconut_match_set_name_y  #197 (line in Coconut source)
                if (_is_num)(x):  #197 (line in Coconut source)

                    return x * y  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_2 = False  #197 (line in Coconut source)

        if not _coconut_match_check_2:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semiring", x)  #198 (line in Coconut source)



        if _coconut_match_check_2 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def times:', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def negate(x: T.Any) -> T.Any:  #201 (line in Coconut source)
        """
    negate :: Ring a => a -> a
    """  #201 (line in Coconut source)

        _coconut_case_instance_26 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_26):  #206 (line in Coconut source)
            _coconut_case_x_30 = x  #206 (line in Coconut source)
            return Deferred(_coconut_case_x_30, negate)  #206 (line in Coconut source)
        _coconut_case_x_31 = x  #207 (line in Coconut source)
        if (defines)(_coconut_case_x_31, "__negate__"):  #207 (line in Coconut source)
            return method(_coconut_case_x_31, "__negate__")()  #207 (line in Coconut source)
        _coconut_case_item_14 = x  #208 (line in Coconut source)
        if _coconut.bool():  #208 (line in Coconut source)
            _coconut_case_x_32 = _coconut_sentinel  #208 (line in Coconut source)
            return noInstance("Ring", _coconut_case_x_32)  #208 (line in Coconut source)
        _coconut_case_item_15 = x  #209 (line in Coconut source)
        if _coconut.bool():  #209 (line in Coconut source)
            xs = _coconut_sentinel  #209 (line in Coconut source)
            return tuple(map(negate, xs))  #209 (line in Coconut source)
        _coconut_case_instance_27 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_27):  #210 (line in Coconut source)
            m = _coconut_sentinel  #210 (line in Coconut source)
            return fmap(negate, m)  #210 (line in Coconut source)
        _coconut_case_instance_28 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #211 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_28):  #211 (line in Coconut source)
            _coconut_case_x_33 = _coconut_sentinel  #211 (line in Coconut source)
            return fmap(negate, _coconut_case_x_33)  #211 (line in Coconut source)
        f = _coconut_sentinel  #212 (line in Coconut source)
        if (_is_function)(f):  #212 (line in Coconut source)
            return _coconut_base_compose(f, (negate, 0, False))  #212 (line in Coconut source)
        _coconut_case_x_34 = _coconut_sentinel  #213 (line in Coconut source)
        if (_is_num)(_coconut_case_x_34):  #213 (line in Coconut source)
            return -_coconut_case_x_34  #213 (line in Coconut source)
        _coconut_case_x_35 = _coconut_sentinel  #214 (line in Coconut source)
        return noInstance("Ring", _coconut_case_x_35)  #214 (line in Coconut source)


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #204 (line in Coconut source)
    def negate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """
    negate :: Ring a => a -> a
    """  #201 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_3:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #206 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_85, Polymorphic):  #206 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_3 = True  #206 (line in Coconut source)
            if _coconut_match_check_3:  #206 (line in Coconut source)
                x = _coconut_match_set_name_x  #206 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(x, negate)  #206 (line in Coconut source)

        if not _coconut_match_check_3:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #207 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_86  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                x = _coconut_match_set_name_x  #207 (line in Coconut source)
                if (defines)(x, "__negate__"):  #207 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__negate__"))()  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_3 = False  #207 (line in Coconut source)

        if not _coconut_match_check_3:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #208 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_87, (bool, Maybe, _Set)):  #208 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_3 = True  #208 (line in Coconut source)
            if _coconut_match_check_3:  #208 (line in Coconut source)
                x = _coconut_match_set_name_x  #208 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Ring", x)  #208 (line in Coconut source)

        if not _coconut_match_check_3:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #209 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_88):  #209 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_88  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_3 = True  #209 (line in Coconut source)
            if _coconut_match_check_3:  #209 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #209 (line in Coconut source)

                return tuple(map(negate, xs))  #209 (line in Coconut source)

        if not _coconut_match_check_3:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #210 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_89, _Mapping):  #210 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_89  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_3 = True  #210 (line in Coconut source)
            if _coconut_match_check_3:  #210 (line in Coconut source)
                m = _coconut_match_set_name_m  #210 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(negate, m)  #210 (line in Coconut source)

        if not _coconut_match_check_3:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #211 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_90, IO):  #211 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_90  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_match_check_3:  #211 (line in Coconut source)
                x = _coconut_match_set_name_x  #211 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(negate, x)  #211 (line in Coconut source)

        if not _coconut_match_check_3:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #212 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_91  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_3 = True  #212 (line in Coconut source)
            if _coconut_match_check_3:  #212 (line in Coconut source)
                f = _coconut_match_set_name_f  #212 (line in Coconut source)
                if (_is_function)(f):  #212 (line in Coconut source)

                    return _coconut_base_compose(f, (negate, 0, False))  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_3 = False  #212 (line in Coconut source)

        if not _coconut_match_check_3:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #213 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_92  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_3 = True  #213 (line in Coconut source)
            if _coconut_match_check_3:  #213 (line in Coconut source)
                x = _coconut_match_set_name_x  #213 (line in Coconut source)
                if (_is_num)(x):  #213 (line in Coconut source)

                    return -x  #213 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    _coconut_match_check_3 = False  #213 (line in Coconut source)

        if not _coconut_match_check_3:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #214 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_93  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                x = _coconut_match_set_name_x  #214 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Ring", x)  #214 (line in Coconut source)



        if _coconut_match_check_3 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def negate:', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




@_coconut_tco  #217 (line in Coconut source)
def minus(x: T.Any, y: T.Any) -> T.Any:  #217 (line in Coconut source)
    """
    minus :: Ring a => a -> a -> a
    minus = (-)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of((plus))(x, negate(y))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minus)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def fromInteger(n: int) -> T.Any:  #225 (line in Coconut source)
    """
    fromInteger :: Ring a => Integer -> a
    """  #228 (line in Coconut source)
    if n >= 0:  #229 (line in Coconut source)
        return _coconut_tail_call_of(fromNatural)(n)  #229 (line in Coconut source)
    return _coconut_tail_call_of(negate)(fromNatural(-n))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInteger)  #225 (line in Coconut source)


fromIntegral = fromInteger  #232 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def power(x: T.Any, n: int) -> T.Any:  #235 (line in Coconut source)
    """
    power :: (Semiring a, Integral b) => a -> b -> a
    power = (^)
    -- by squaring, so in about log2(n) steps
    """  #240 (line in Coconut source)
    if n < 0:  #241 (line in Coconut source)
        raise ValueError("Data.Semiring.power: negative power")  #242 (line in Coconut source)
    if n:  #243 (line in Coconut source)
        return _coconut_tail_call_of(_repeated)(times, x, n)  #243 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(one, x)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(power)  #235 (line in Coconut source)


def sum(xs: T.Any) -> T.Any:  #246 (line in Coconut source)
    """
    sum :: (Foldable t, Semiring a) => t a -> a
    """  #249 (line in Coconut source)
    return reduce(plus, toList(xs), zero)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #246 (line in Coconut source)


def product(xs: T.Any) -> T.Any:  #253 (line in Coconut source)
    """
    product :: (Foldable t, Semiring a) => t a -> a
    """  #256 (line in Coconut source)
    return reduce(times, toList(xs), one)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #253 (line in Coconut source)


sum_ = sum  #260 (line in Coconut source)
product_ = product  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def foldMapP(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #264 (line in Coconut source)
    """
    foldMapP :: (Foldable t, Semiring s) => (a -> s) -> t a -> s
    -- the sum of func(x) for each x
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(sum)(map(func, toList(xs)))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapP)  #264 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def foldMapT(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #272 (line in Coconut source)
    """
    foldMapT :: (Foldable t, Semiring s) => (a -> s) -> t a -> s
    -- the product of func(x) for each x
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(product)(map(func, toList(xs)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapT)  #272 (line in Coconut source)


def isZero(x: T.Any) -> bool:  #280 (line in Coconut source)
    """
    isZero :: (Eq a, Semiring a) => a -> Bool
    """  #283 (line in Coconut source)
    return x == ((asTypeOf)(zero, x))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZero)  #280 (line in Coconut source)


def isOne(x: T.Any) -> bool:  #287 (line in Coconut source)
    """
    isOne :: (Eq a, Semiring a) => a -> Bool
    """  #290 (line in Coconut source)
    return x == ((asTypeOf)(one, x))  #291 (line in Coconut source)


# Wrappers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOne)  #287 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #297 (line in Coconut source)
if TYPE_CHECKING:  #297 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #297 (line in Coconut source)
        __match_args__ = ('getAdd',)  #297 (line in Coconut source)
        def __new__(cls, getAdd: '_coconut_typevar_A_1'):  #297 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #297 (line in Coconut source)
        @_coconut.property  #297 (line in Coconut source)
        def getAdd(self) -> '_coconut_typevar_A_1':  #297 (line in Coconut source)
            raise _coconut.NotImplementedError()  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.NamedTuple("Add", [("getAdd", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #297 (line in Coconut source)
        __slots__ = ()  #297 (line in Coconut source)
class Add(_coconut_data_fields_Add[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #297 (line in Coconut source)
    """
    newtype Add a = Add {getAdd :: a}
    -- the Monoid under plus (as Sum is for numbers)
    """  #301 (line in Coconut source)
    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ('getAdd',)  #297 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        getAdd: _coconut_typevar_A_1  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getAdd,) = _coconut.data_field_getters(1)  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)

    def __mappend__(self, other: Add[_coconut_typevar_A_1]) -> Add[_coconut_typevar_A_1]:  #302 (line in Coconut source)
        return Add(plus(self.getAdd, other.getAdd))  #302 (line in Coconut source)


    @staticmethod  #304 (line in Coconut source)
    def __mempty__() -> Add[T.Any]:  #305 (line in Coconut source)
        return Add(zero)  #305 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getAdd',))  #305 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #308 (line in Coconut source)
if TYPE_CHECKING:  #308 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #308 (line in Coconut source)
        __match_args__ = ('getMul',)  #308 (line in Coconut source)
        def __new__(cls, getMul: '_coconut_typevar_A_2'):  #308 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #308 (line in Coconut source)
        @_coconut.property  #308 (line in Coconut source)
        def getMul(self) -> '_coconut_typevar_A_2':  #308 (line in Coconut source)
            raise _coconut.NotImplementedError()  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.NamedTuple("Mul", [("getMul", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #308 (line in Coconut source)
        __slots__ = ()  #308 (line in Coconut source)
class Mul(_coconut_data_fields_Mul[_coconut_typevar_A_2], Newtype, _coconut.typing.Generic[_coconut_typevar_A_2]):  #308 (line in Coconut source)
    """
    newtype Mul a = Mul {getMul :: a}
    -- the Monoid under times (as Product is for numbers)
    """  #312 (line in Coconut source)
    __slots__ = ()  #308 (line in Coconut source)
    _coconut_is_data = True  #308 (line in Coconut source)
    __match_args__ = ('getMul',)  #308 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #308 (line in Coconut source)
    def __eq__(self, other):  #308 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #308 (line in Coconut source)
    def __hash__(self):  #308 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #308 (line in Coconut source)
    if not TYPE_CHECKING:  #308 (line in Coconut source)
        getMul: _coconut_typevar_A_2  #308 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #308 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #308 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #308 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #308 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #308 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMul,) = _coconut.data_field_getters(1)  #308 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #308 (line in Coconut source)

    def __mappend__(self, other: Mul[_coconut_typevar_A_2]) -> Mul[_coconut_typevar_A_2]:  #313 (line in Coconut source)
        return Mul(  #313 (line in Coconut source)
            times(self.getMul, other.getMul))  #314 (line in Coconut source)


    @staticmethod  #317 (line in Coconut source)
    def __mempty__() -> Mul[T.Any]:  #318 (line in Coconut source)
        return Mul(one)  #318 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMul',))  #318 (line in Coconut source)

class Mod2(_coconut.typing.NamedTuple("Mod2", [("getMod2", 'bool')]), Wrapper):  #321 (line in Coconut source)
    """
    newtype Mod2 = Mod2 {getMod2 :: Bool}
    -- the integers modulo 2, where plus is xor
    """  #325 (line in Coconut source)
    __slots__ = ()  #321 (line in Coconut source)
    _coconut_is_data = True  #321 (line in Coconut source)
    __match_args__ = ('getMod2',)  #321 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #321 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #321 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #321 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #321 (line in Coconut source)
    def __eq__(self, other):  #321 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #321 (line in Coconut source)
    def __hash__(self):  #321 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #321 (line in Coconut source)
    if not TYPE_CHECKING:  #321 (line in Coconut source)
        getMod2: bool  #321 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #321 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #321 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #321 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #321 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #321 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMod2,) = _coconut.data_field_getters(1)  #321 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #321 (line in Coconut source)

    def __plus__(self, other: Mod2) -> Mod2:  #326 (line in Coconut source)
        return Mod2(self.getMod2 != other.getMod2)  #326 (line in Coconut source)


    def __times__(self, other: Mod2) -> Mod2:  #328 (line in Coconut source)
        return Mod2(self.getMod2 and other.getMod2)  #328 (line in Coconut source)


    @staticmethod  #330 (line in Coconut source)
    def __fromNatural__(n: int) -> Mod2:  #331 (line in Coconut source)
        return Mod2(n % 2 == 1)  #331 (line in Coconut source)


    def __negate__(self) -> Mod2:  #333 (line in Coconut source)
        return self  #333 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMod2',))  #333 (line in Coconut source)

@instance(Identity, Down, Const)  #336 (line in Coconut source)
class _Wrapped(Wrapper):  #337 (line in Coconut source)
    """A wrapper is a semiring in the same way as what it wraps."""  #338 (line in Coconut source)
    @_coconut_tco  # type: ignore  #339 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Any:  # type: ignore  #339 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(plus(self.unwrap(), other.unwrap()))  # type: ignore  #339 (line in Coconut source)


    @_coconut_tco  # type: ignore  #341 (line in Coconut source)
    def __times__(self, other: T.Any) -> T.Any:  # type: ignore  #341 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(times(self.unwrap(), other.unwrap()))  # type: ignore  #341 (line in Coconut source)


    @_coconut_tco  # type: ignore  #343 (line in Coconut source)
    def __fromNatural__(self, n: int) -> T.Any:  # type: ignore  #343 (line in Coconut source)
        return _coconut_tail_call_of(type(self))((asTypeOf)(fromNatural(n), self.unwrap()))  # type: ignore  #343 (line in Coconut source)


    @_coconut_tco  # type: ignore  #345 (line in Coconut source)
    def __negate__(self) -> T.Any:  # type: ignore  #345 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(negate(self.unwrap()))  # type: ignore  #345 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore  #345 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #345 (line in Coconut source)

@instance(Dual)  #348 (line in Coconut source)
class _Dual(Dual):  #349 (line in Coconut source)
    """Dual swaps the arguments of plus and times."""  #350 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    def __plus__(self, other: Dual) -> Dual:  #351 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(plus(other.getDual, self.getDual))  #351 (line in Coconut source)


    @_coconut_tco  #353 (line in Coconut source)
    def __times__(self, other: Dual) -> Dual:  #353 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(times(other.getDual, self.getDual))  #353 (line in Coconut source)


    @_coconut_tco  #355 (line in Coconut source)
    def __fromNatural__(self, n: int) -> Dual:  #355 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(  #355 (line in Coconut source)
            (asTypeOf)  #356 (line in Coconut source)
            (  #355 (line in Coconut source)
            fromNatural(n), self.getDual))  #356 (line in Coconut source)


    @_coconut_tco  #359 (line in Coconut source)
    def __negate__(self) -> Dual:  #359 (line in Coconut source)
        return _coconut_tail_call_of(Dual)(negate(self.getDual))  #359 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #359 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #359 (line in Coconut source)

@instance(Ap)  #362 (line in Coconut source)
class _Ap(Ap):  #363 (line in Coconut source)
    """Any Applicative is a semiring, elementwise."""  #364 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    def __plus__(self, other: Ap) -> Ap:  #365 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(liftA2(plus, self.getAp, other.getAp))  #365 (line in Coconut source)


    @_coconut_tco  #367 (line in Coconut source)
    def __times__(self, other: Ap) -> Ap:  #367 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(liftA2(times, self.getAp, other.getAp))  #367 (line in Coconut source)


    @_coconut_tco  #369 (line in Coconut source)
    def __fromNatural__(self, n: int) -> Ap:  #369 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(  #369 (line in Coconut source)
            (asTypeOf)  #370 (line in Coconut source)
            (  #369 (line in Coconut source)
            pure(fromNatural(n)), self.getAp))  #370 (line in Coconut source)


    @_coconut_tco  #373 (line in Coconut source)
    def __negate__(self) -> Ap:  #373 (line in Coconut source)
        return _coconut_tail_call_of(Ap)(fmap(negate, self.getAp))  #373 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #373 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #373 (line in Coconut source)

__all__ = [  #376 (line in Coconut source)
    "Semiring",  #377 (line in Coconut source)
    "Ring",  #378 (line in Coconut source)
    "plus",  #379 (line in Coconut source)
    "times",  #380 (line in Coconut source)
    "zero",  #381 (line in Coconut source)
    "one",  #382 (line in Coconut source)
    "fromNatural",  #383 (line in Coconut source)
    "power",  #384 (line in Coconut source)
    "foldMapP",  #385 (line in Coconut source)
    "foldMapT",  #386 (line in Coconut source)
    "sum",  #387 (line in Coconut source)
    "product",  #388 (line in Coconut source)
    "sum_",  #389 (line in Coconut source)
    "product_",  #390 (line in Coconut source)
    "isZero",  #391 (line in Coconut source)
    "isOne",  #392 (line in Coconut source)
    "Add",  #393 (line in Coconut source)
    "Mul",  #394 (line in Coconut source)
    "Mod2",  #395 (line in Coconut source)
    "negate",  #396 (line in Coconut source)
    "fromInteger",  #397 (line in Coconut source)
    "fromIntegral",  #398 (line in Coconut source)
    "minus"]  #399 (line in Coconut source)
