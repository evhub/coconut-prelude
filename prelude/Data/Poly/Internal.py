#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1238d7a9

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Poly/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What the kinds of polynomials share: the coefficients' arithmetic, which can be any semiring's;
the operators, which come from __plus__, __times__, and the rest of Data.Semiring's methods; and
division and greatest common divisors in one variable, on dicts from powers to coefficients.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from fractions import Fraction as _Fraction  #8 (line in Coconut source)

from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.classes import Polymorphic  #10 (line in Coconut source)
from prelude.base.show import showParen  #11 (line in Coconut source)
from prelude.base.show import showsPrec  #11 (line in Coconut source)
from prelude.base.show import showString  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Euclidean import divide  #13 (line in Coconut source)
from prelude.Data.Euclidean import gcd  #13 (line in Coconut source)
from prelude.Data.Euclidean import lcm  #13 (line in Coconut source)
from prelude.Data.Semiring import fromInteger  #14 (line in Coconut source)
from prelude.Data.Semiring import isOne  #14 (line in Coconut source)
from prelude.Data.Semiring import isZero  #14 (line in Coconut source)
from prelude.Data.Semiring import minus  #14 (line in Coconut source)
from prelude.Data.Semiring import negate  #14 (line in Coconut source)
from prelude.Data.Semiring import plus  #14 (line in Coconut source)
from prelude.Data.Semiring import times  #14 (line in Coconut source)
from prelude.Data.Semiring import zero  #14 (line in Coconut source)

#: Python's own numbers, whose arithmetic is faster than the classes'
_NUMBERS = frozenset([int, float, complex, _Fraction])  #26 (line in Coconut source)


# Coefficients. An int beside something else stands for that semiring's number (as a literal does in Haskell), and so do zero
#  and one, which is what alike sees to:


def _literal(c: T.Any) -> bool:  #33 (line in Coconut source)
    return type(c) is int or (isinstance)(c, Polymorphic)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #33 (line in Coconut source)


def alike(cs: _coconut.typing.Sequence[T.Any], ds: _coconut.typing.Sequence[T.Any]=()) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[T.Any]]):  #36 (line in Coconut source)
    """Two lists of coefficients, with any literals as the others' type."""  #37 (line in Coconut source)
    known = next((c for c in [*cs, *ds] if not _literal(c)), 0)  #38 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def as_known(c: T.Any) -> T.Any:  #40 (line in Coconut source)
        if (isinstance)(c, Polymorphic):  #41 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(c, known)  #41 (line in Coconut source)
        if type(c) is int and type(known) is not int:  #42 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(fromInteger(c), known)  #42 (line in Coconut source)
        return c  #42 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_known, None, lambda: {"T": lambda: T})  #40 (line in Coconut source)


    return [as_known(c) for c in cs], [as_known(c) for c in ds]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alike)  #36 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def is_zero(c: T.Any) -> bool:  #49 (line in Coconut source)
    if type(c) in _NUMBERS:  #50 (line in Coconut source)
        return c == 0  #50 (line in Coconut source)
    if (_coconut.isinstance)(c, Arithmetic):  #50 (line in Coconut source)
        return not c  #50 (line in Coconut source)
    return _coconut_tail_call_of(isZero)(c)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_zero)  #49 (line in Coconut source)


def plain(*coefficients: _coconut.typing.Sequence[T.Any]) -> bool:  #53 (line in Coconut source)
    """Whether these are all Python's own numbers."""  #54 (line in Coconut source)
    return all((type(c) in _NUMBERS for cs in coefficients for c in cs))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #53 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def scaled(n: int, c: T.Any) -> T.Any:  #58 (line in Coconut source)
    """An int times a coefficient."""  #59 (line in Coconut source)
    if type(c) in _NUMBERS:  #60 (line in Coconut source)
        return n * c  #60 (line in Coconut source)
    return _coconut_tail_call_of((times))(((asTypeOf)(fromInteger(n), c)), c)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaled)  #58 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def over(c: T.Any, n: int) -> T.Any:  #63 (line in Coconut source)
        """A coefficient divided by an int, as a Fraction if it's an int itself."""  #63 (line in Coconut source)

        if _coconut.isinstance(c, int):  #66 (line in Coconut source)
            _coconut_case_c_0 = c  #66 (line in Coconut source)
            return _Fraction(_coconut_case_c_0, n)  #66 (line in Coconut source)
        return exactly(c, (asTypeOf)(fromInteger(n), c))  #67 (line in Coconut source)


else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('0 c, n', {"c": 'T.Any', "n": 'int', "return": 'T.Any'})  #63 (line in Coconut source)
    def over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """A coefficient divided by an int, as a Fraction if it's an int itself."""  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #66 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, int):  #66 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_0  #66 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                c = _coconut_match_set_name_c  #66 (line in Coconut source)
                n = _coconut_match_set_name_n  #66 (line in Coconut source)

                return _coconut_tail_call_of(_Fraction)(c, n)  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #67 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #67 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_2  #67 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                c = _coconut_match_set_name_c  #67 (line in Coconut source)
                n = _coconut_match_set_name_n  #67 (line in Coconut source)

                return _coconut_tail_call_of(exactly)(c, (asTypeOf)(fromInteger(n), c))  #67 (line in Coconut source)



        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def over', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




@_coconut_tco  #70 (line in Coconut source)
def exactly(x: T.Any, y: T.Any) -> T.Any:  #70 (line in Coconut source)
    """x / y, in a Field, or where nothing is left over."""  #71 (line in Coconut source)
    _coconut_case_match_to_0 = _ratio(x, y)  #72 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #73 (line in Coconut source)
        _coconut_match_set_name_q = _coconut.unmatched  #73 (line in Coconut source)
        q = _coconut.unmatched  #73 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #73 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #73 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_match_temp_4[0]  #73 (line in Coconut source)
            _coconut_case_match_check_0 = True  #73 (line in Coconut source)
    if _coconut_case_match_check_0:  #73 (line in Coconut source)
        q = _coconut_match_set_name_q  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
        return q  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #74 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return _coconut_tail_call_of(error)(  #74 (line in Coconut source)
                f"{x!r} can't be divided by {y!r} (dividing polynomials takes coefficients from a Field, such as Fractions)")  #75 (line in Coconut source)


    # Showing:


    if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #72 (line in Coconut source)
                _coconut.match_already_handled()  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #72 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #72 (line in Coconut source)

    raise _coconut_MatchError('match _ratio(x, y):', _coconut_case_match_to_0)  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exactly)  #70 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    Term = _coconut.TypeAliasType("Term", '(_coconut.typing.Tuple[_coconut.typing.Sequence[int], T.Any])')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    Term = _coconut_type_alias('Term', '(_coconut.typing.Tuple[_coconut.typing.Sequence[int], T.Any])', _coconut.globals())  #82 (line in Coconut source)



def _factor(i: int, power: int) -> str:  #85 (line in Coconut source)
    return " * " + ("XYZ"[i] if i < 3 else f"X{i}") + ("" if power == 1 else f"^{power}")  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_factor)  #85 (line in Coconut source)


def _shows_term(powers: _coconut.typing.Sequence[int], c: T.Any) -> _coconut.typing.Callable[[str], str]:  #89 (line in Coconut source)
    factors = "".join([_factor(i, power) for i, power in enumerate(powers) if power])  #90 (line in Coconut source)
    return _coconut_base_compose((_coconut_left_section(_coconut.operator.add, factors)), (showsPrec(7, c), 0, False))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shows_term)  #89 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def shows_terms(terms: _coconut.typing.Sequence[Term], d: int) -> _coconut.typing.Callable[[str], str]:  #94 (line in Coconut source)
    """Shows terms, of which each has its power of X, of Y, and so on, from the last."""  #95 (line in Coconut source)
    _coconut_case_match_to_1 = terms  #96 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #97 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #97 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #97 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #97 (line in Coconut source)
            _coconut_case_match_check_1 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #97 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #97 (line in Coconut source)
        return _coconut_tail_call_of(showString)("0")  #97 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #98 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #98 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #98 (line in Coconut source)
                _coconut_match_set_name_powers = _coconut.unmatched  #98 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #98 (line in Coconut source)
                powers = _coconut.unmatched  #98 (line in Coconut source)
                c = _coconut.unmatched  #98 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #98 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_1[0]  #98 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #98 (line in Coconut source)
                    _coconut_match_set_name_powers = _coconut_match_temp_6[0]  #98 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_6[1]  #98 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_case_match_check_1:  #98 (line in Coconut source)
                powers = _coconut_match_set_name_powers  #98 (line in Coconut source)
                c = _coconut_match_set_name_c  #98 (line in Coconut source)
            if _coconut_case_match_check_1 and not (not any(powers)):  #98 (line in Coconut source)
                _coconut_case_match_check_1 = False  #98 (line in Coconut source)

            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #98 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(powers, c)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                assert not any(powers)  #98 (line in Coconut source)
            return _coconut_tail_call_of(showsPrec)(d, c)  #98 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(  #99 (line in Coconut source)
        d > 0,  #100 (line in Coconut source)
        (reduce)(lambda left, right: _coconut_base_compose(right, (showString(" + "), 0, False), (left, 0, False)),  #102 (line in Coconut source)
        [_shows_term(powers, c) for powers, c in reversed(terms)]))  #101 (line in Coconut source)


# Operators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shows_terms)  #94 (line in Coconut source)


class Arithmetic():  #109 (line in Coconut source)
    """
    The base class of a kind of polynomial, which defines _constant, _coefficients, __plus__,
    __times__, and _each (which changes all of the coefficients).
    """  #113 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)

    @staticmethod  #116 (line in Coconut source)
    def _constant(c: T.Any) -> T.Any:  #117 (line in Coconut source)
        """The polynomial that's always c."""  #118 (line in Coconut source)
        return NotImplemented  #119 (line in Coconut source)


    def _coefficients(self) -> _coconut.typing.Sequence[T.Any]:  #121 (line in Coconut source)
        return NotImplemented  #121 (line in Coconut source)


    def _key(self) -> T.Any:  #123 (line in Coconut source)
        """What's the same for polynomials that are equal, and hashes the same."""  #124 (line in Coconut source)
        return NotImplemented  #125 (line in Coconut source)


    def _each(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Self:  #127 (line in Coconut source)
        return NotImplemented  #127 (line in Coconut source)


    def _signed(self, leading: T.Any) -> T.Self:  #129 (line in Coconut source)
        """Itself, or its negation if its leading coefficient is a number below zero."""  #130 (line in Coconut source)
        return -self if type(leading) in _NUMBERS and leading < 0 else self  #131 (line in Coconut source)


    def __plus__(self, other: T.Any) -> T.Self:  #133 (line in Coconut source)
        return NotImplemented  #133 (line in Coconut source)


    def __times__(self, other: T.Any) -> T.Self:  #135 (line in Coconut source)
        return NotImplemented  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def __negate__(self) -> T.Self:  #137 (line in Coconut source)
        return _coconut_tail_call_of(self._each)(negated)  #137 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __fromNatural__(self, n: int) -> T.Self:  #139 (line in Coconut source)
        cs = self._coefficients()  #140 (line in Coconut source)
        return _coconut_tail_call_of(self._constant)(alike([n,], cs)[0][0])  #141 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def _of(self, other: T.Any) -> T.Any:  #143 (line in Coconut source)
        """Another polynomial of this kind, or a coefficient as one."""  #144 (line in Coconut source)
        if type(other) is type(self):  #146 (line in Coconut source)
            return other  #146 (line in Coconut source)
        if (_coconut.isinstance)(other, Arithmetic):  #147 (line in Coconut source)
            return NotImplemented  #147 (line in Coconut source)
        return _coconut_tail_call_of(self._constant)(other)  #148 (line in Coconut source)


    @_coconut_tco  #151 (line in Coconut source)
    def _with(self, func: _coconut.typing.Callable[[T.Any], T.Any], other: T.Any) -> T.Any:  #151 (line in Coconut source)
        _coconut_where_y_0 = self._of(other)  #153 (line in Coconut source)

        if _coconut_where_y_0 is NotImplemented:  #152 (line in Coconut source)
            return NotImplemented  #152 (line in Coconut source)
        return _coconut_tail_call_of(func)(_coconut_where_y_0)  #152 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def _equals(self, other: T.Any) -> bool:  #155 (line in Coconut source)
        if (_coconut.isinstance)(other, Arithmetic) or type(other) in _NUMBERS:  #158 (line in Coconut source)
            return _coconut_tail_call_of(self._with)(  #156 (line in Coconut source)
                lambda y: self._key() == y._key(), other)  #157 (line in Coconut source)
        return False  #158 (line in Coconut source)


    def _hash(self) -> int:  #160 (line in Coconut source)
        return hash(self._key())  #160 (line in Coconut source)


    def __bool__(self) -> bool:  #162 (line in Coconut source)
        return bool(self._coefficients())  #162 (line in Coconut source)


    @_coconut_tco  #164 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  #164 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(self.__plus__, other)  #164 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Self:  #166 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(_coconut.operator.methodcaller("__plus__", self), other)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Self:  #168 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(  #168 (line in Coconut source)
            lambda y: self.__plus__(-y), other)  #169 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Self:  #172 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(_coconut.operator.methodcaller("__plus__", -self), other)  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  #174 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(self.__times__, other)  #174 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Self:  #176 (line in Coconut source)
        return _coconut_tail_call_of(self._with)(_coconut.operator.methodcaller("__times__", self), other)  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def __neg__(self) -> T.Self:  #178 (line in Coconut source)
        return _coconut_tail_call_of(self.__negate__)()  #178 (line in Coconut source)


    def __pos__(self) -> T.Self:  #180 (line in Coconut source)
        return self  #180 (line in Coconut source)


    def __abs__(self) -> T.Self:  #182 (line in Coconut source)
        return self  #182 (line in Coconut source)


    @_coconut_tco  #184 (line in Coconut source)
    def __signum__(self) -> T.Self:  #184 (line in Coconut source)
        return _coconut_tail_call_of(self.__fromNatural__)(1)  #184 (line in Coconut source)


    def __floordiv__(self, other: T.Any) -> T.Self:  #186 (line in Coconut source)
        return self.__quotRem__(other)[0]  #186 (line in Coconut source)


    def __mod__(self, other: T.Any) -> T.Self:  #188 (line in Coconut source)
        return self.__quotRem__(other)[1]  #188 (line in Coconut source)


    def __quotRem__(self, other: T.Any) -> (_coconut.typing.Tuple[T.Self, T.Self]):  #190 (line in Coconut source)
        return NotImplemented  #190 (line in Coconut source)


    @_coconut_tco  #192 (line in Coconut source)
    def __pow__(self, n: int) -> T.Self:  #192 (line in Coconut source)
        if n < 0:  #193 (line in Coconut source)
            return self._reciprocal()**-n  #194 (line in Coconut source)
        if n == 0:  #195 (line in Coconut source)
            return _coconut_tail_call_of(self.__fromNatural__)(1)  #196 (line in Coconut source)
        half = self**(n // 2)  #197 (line in Coconut source)
        return half * half * self if n % 2 else half * half  #198 (line in Coconut source)


    @_coconut_tco  #200 (line in Coconut source)
    def _reciprocal(self) -> T.Self:  #200 (line in Coconut source)
        return _coconut_tail_call_of(error)("Negative exponent")  #200 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #200 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def negated(c: T.Any) -> T.Any:  #203 (line in Coconut source)
    if type(c) in _NUMBERS:  #203 (line in Coconut source)
        return -c  #203 (line in Coconut source)
    return _coconut_tail_call_of(negate)(c)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negated)  #203 (line in Coconut source)


def horner(cs: _coconut.typing.Sequence[T.Any], x: T.Any) -> T.Any:  #206 (line in Coconut source)
    """What a polynomial, with these coefficients from the lowest, is at x."""  #207 (line in Coconut source)
    known, (at,) = alike(cs, [x,])  #208 (line in Coconut source)
    if plain(known, [at,]):  #209 (line in Coconut source)
        return reduce(lambda so_far, c: so_far * at + c, reversed(known), 0)  #210 (line in Coconut source)
    return reduce(  #211 (line in Coconut source)
        lambda so_far, c: (plus)(((times)(so_far, at)), c), reversed(known), (asTypeOf)(zero, at))  #212 (line in Coconut source)


# Polynomials in one variable, as dicts from powers to coefficients (that aren't zero, and are alike):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(horner)  #206 (line in Coconut source)


if TYPE_CHECKING:  #219 (line in Coconut source)
    Powers = _coconut.TypeAliasType("Powers", 'T.Mapping[int, T.Any]')  # type: _coconut.typing.TypeAlias  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    Powers = _coconut_type_alias('Powers', 'T.Mapping[int, T.Any]', _coconut.globals())  #219 (line in Coconut source)



def _arithmetic(c: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any, T.Any], T.Any], _coconut.typing.Callable[[T.Any, T.Any], T.Any]]):  #222 (line in Coconut source)
    """Subtraction and multiplication for coefficients like c, with Python's own for its numbers."""  #223 (line in Coconut source)
    return ((_coconut_minus), (_coconut.operator.mul)) if type(c) in _NUMBERS else (minus, times)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic)  #222 (line in Coconut source)


def _less_multiple(xs: Powers, ys: Powers, shift: int, c: T.Any) -> Powers:  #227 (line in Coconut source)
    """xs - ys * c * X^shift"""  #228 (line in Coconut source)
    less, by = _arithmetic(c)  #229 (line in Coconut source)
    changed = {  #230 (line in Coconut source)
        p + shift: less(xs[p + shift], by(y, c)) if p + shift in xs else negated(  #231 (line in Coconut source)
            by(y, c))  #232 (line in Coconut source)
        for p, y in ys.items()}  #234 (line in Coconut source)
    return {p: x for p, x in {**xs, **changed}.items() if p not in changed or not is_zero(x)}  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_less_multiple)  #227 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _ratio(x: T.Any, y: T.Any) -> Maybe[T.Any]:  #239 (line in Coconut source)
    """x / y, if it's exact."""  #240 (line in Coconut source)
    if type(x) is not int or type(y) is not int:  #242 (line in Coconut source)
        return _coconut_tail_call_of(divide)(x, y)  #242 (line in Coconut source)
    if x % y:  #243 (line in Coconut source)
        return nothing  #243 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x // y)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #239 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _divided(xs: Powers, ys: Powers, quotient: Powers=_coconut_frozendict()) -> (_coconut.typing.Tuple[Maybe[Powers], Powers]):  #248 (line in Coconut source)
    """
    By long division: the quotient and what's left, which starts lower than ys does. There's no
    quotient if some coefficient can't be divided.
    """  #252 (line in Coconut source)
    while True:  #248 (line in Coconut source)
        if not ys:  #253 (line in Coconut source)
            raise ZeroDivisionError("divide by zero")  #254 (line in Coconut source)
        top = max(ys)  #255 (line in Coconut source)
        if not xs or max(xs) < top:  #256 (line in Coconut source)
            return Just(quotient), xs  #257 (line in Coconut source)
        _coconut_case_match_to_2 = _ratio(xs[max(xs)], ys[top])  #258 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #259 (line in Coconut source)
        if TYPE_CHECKING:  #259 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #259 (line in Coconut source)
            _coconut_match_set_name_q = _coconut.unmatched  #259 (line in Coconut source)
            q = _coconut.unmatched  #259 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #259 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #259 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_7[0]  #259 (line in Coconut source)
                _coconut_case_match_check_2 = True  #259 (line in Coconut source)
        if _coconut_case_match_check_2:  #259 (line in Coconut source)
            q = _coconut_match_set_name_q  #259 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #259 (line in Coconut source)
            shift = max(xs) - top  #260 (line in Coconut source)
            try:  #261 (line in Coconut source)
                _coconut_tre_check_0 = _divided is _coconut_recursive_func_0  #261 (line in Coconut source)
            except _coconut.NameError:  #261 (line in Coconut source)
                _coconut_tre_check_0 = False  #261 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #261 (line in Coconut source)
                (xs, ys, quotient,) = (_less_multiple(xs, ys, shift, q), ys, {**quotient, shift: q},)  #261 (line in Coconut source)
                continue  #261 (line in Coconut source)
            else:  #261 (line in Coconut source)
                return _coconut_tail_call_of(_divided)(_less_multiple(xs, ys, shift, q), ys, {**quotient, shift: q})  #261 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #262 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #262 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #262 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #262 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #262 (line in Coconut source)
                return nothing, xs  #263 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #258 (line in Coconut source)
                    _coconut.match_already_handled()  #258 (line in Coconut source)
                else:  #258 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #258 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #258 (line in Coconut source)
        return None  #248 (line in Coconut source)
_coconut_recursive_func_0 = _divided  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #248 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def quot_rem(xs: Powers, ys: Powers) -> (_coconut.typing.Tuple[Powers, Powers]):  #266 (line in Coconut source)
    _coconut_case_match_to_3 = _divided(xs, ys)  #267 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0)) else -1  #268 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #268 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #268 (line in Coconut source)
            _coconut_match_set_name_q = _coconut.unmatched  #268 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #268 (line in Coconut source)
            q = _coconut.unmatched  #268 (line in Coconut source)
            r = _coconut.unmatched  #268 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #268 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_3[0]  #268 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_case_match_to_3[1]  #268 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #268 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #268 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_10[0]  #268 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_3:  #268 (line in Coconut source)
            q = _coconut_match_set_name_q  #268 (line in Coconut source)
            r = _coconut_match_set_name_r  #268 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #268 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(q), r)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #268 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #268 (line in Coconut source)
        return (q, r)  #268 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #269 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #269 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #269 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #269 (line in Coconut source)
                r = _coconut.unmatched  #269 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #269 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_3[0]  #269 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_case_match_to_3[1]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #269 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #269 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #269 (line in Coconut source)
            if _coconut_case_match_check_3:  #269 (line in Coconut source)
                r = _coconut_match_set_name_r  #269 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #269 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), r)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #269 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #269 (line in Coconut source)
            return _coconut_tail_call_of(exactly)(r[max(r)], ys[max(ys)])  #269 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #267 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) and _coconut.len(_coconut_case_match_to_3) == 2:  #267 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_3[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #267 (line in Coconut source)
                    _coconut.match_already_handled()  #267 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #267 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #267 (line in Coconut source)
            else:  #267 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_3, _coconut_case_match_to_3 if not _coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #267 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #267 (line in Coconut source)

    raise _coconut_MatchError('match _divided(xs, ys):', _coconut_case_match_to_3)  #267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quot_rem)  #266 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def divided(xs: Powers, ys: Powers) -> Maybe[Powers]:  #272 (line in Coconut source)
    """xs / ys, if nothing is left over."""  #273 (line in Coconut source)
    _coconut_case_match_to_4 = _divided(xs, ys)  #274 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #275 (line in Coconut source)
    if TYPE_CHECKING:  #275 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #275 (line in Coconut source)
        _coconut_match_set_name_q = _coconut.unmatched  #275 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #275 (line in Coconut source)
        q = _coconut.unmatched  #275 (line in Coconut source)
        r = _coconut.unmatched  #275 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #275 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_case_match_to_4[0]  #275 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_case_match_to_4[1]  #275 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #275 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #275 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_14[0]  #275 (line in Coconut source)
                _coconut_case_match_check_4 = True  #275 (line in Coconut source)
    if _coconut_case_match_check_4:  #275 (line in Coconut source)
        q = _coconut_match_set_name_q  #275 (line in Coconut source)
        r = _coconut_match_set_name_r  #275 (line in Coconut source)
    if _coconut_case_match_check_4 and not (not r):  #275 (line in Coconut source)
        _coconut_case_match_check_4 = False  #275 (line in Coconut source)

    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #275 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(q), r)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            assert not r  #275 (line in Coconut source)
        return _coconut_tail_call_of(Just)(q)  #275 (line in Coconut source)
    return nothing  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divided)  #272 (line in Coconut source)


def _content(xs: Powers) -> T.Any:  #279 (line in Coconut source)
    """What divides every coefficient."""  #280 (line in Coconut source)
    return reduce(gcd, xs.values())  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #279 (line in Coconut source)


def _times_all(xs: Powers, c: T.Any) -> Powers:  #284 (line in Coconut source)
    _, by = _arithmetic(c)  #285 (line in Coconut source)
    return {p: by(x, c) for p, x in xs.items()}  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_all)  #284 (line in Coconut source)


def _primitive(xs: Powers) -> Powers:  #289 (line in Coconut source)
    """xs over what divides every coefficient, so that they stay small."""  #290 (line in Coconut source)
    _coconut_where_content_0 = _content(xs)  #292 (line in Coconut source)


    return xs if isOne(_coconut_where_content_0) else {p: exactly(x, _coconut_where_content_0) for p, x in xs.items()}  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primitive)  #289 (line in Coconut source)


def _whole(xs: Powers) -> Powers:  #295 (line in Coconut source)
    """A multiple of a polynomial of Fractions that has ints, which are faster, and stay smaller."""  #296 (line in Coconut source)
    _coconut_where_common_0 = reduce(lcm, [_Fraction(x).denominator for x in xs.values()])  #298 (line in Coconut source)


    return {p: int(x * _coconut_where_common_0) for p, x in xs.items()}  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #295 (line in Coconut source)


def _monic(xs: Powers) -> Powers:  #301 (line in Coconut source)
    """xs over its highest power's coefficient."""  #302 (line in Coconut source)
    return {p: _Fraction(x, xs[max(xs)]) for p, x in xs.items()}  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_monic)  #301 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def common_divisor(xs: Powers, ys: Powers) -> Powers:  #306 (line in Coconut source)
    """The greatest common divisor."""  #307 (line in Coconut source)
    if not xs or not ys:  #308 (line in Coconut source)
        return xs or ys  #309 (line in Coconut source)
    if any((type(c) is _Fraction for c in [*xs.values(), *ys.values()])):  #310 (line in Coconut source)
        return _coconut_tail_call_of(_monic)(common_divisor(_whole(xs), _whole(ys)))  #311 (line in Coconut source)
    common = gcd(_content(xs), _content(ys))  #312 (line in Coconut source)
    if len(xs) == 1 or len(ys) == 1:  #313 (line in Coconut source)
        return {min(*xs, *ys): common}  #314 (line in Coconut source)
    lower, higher = sorted((_primitive(xs), _primitive(ys)), key=max)  #315 (line in Coconut source)
    return _coconut_tail_call_of(_times_all)(_euclid(higher, lower), common)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(common_divisor)  #306 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _euclid(xs: Powers, ys: Powers) -> Powers:  #319 (line in Coconut source)
    """Euclid's algorithm, on polynomials that nothing divides every coefficient of."""  #320 (line in Coconut source)
    while True:  #319 (line in Coconut source)
        if not ys:  #321 (line in Coconut source)
            return xs  #322 (line in Coconut source)
        if max(ys) == 0:  #323 (line in Coconut source)
            return _coconut_tail_call_of(_primitive)(ys)  #324 (line in Coconut source)
        rest = _remainder(xs, ys)  #325 (line in Coconut source)
        try:  #326 (line in Coconut source)
            _coconut_tre_check_0 = _euclid is _coconut_recursive_func_1  #326 (line in Coconut source)
        except _coconut.NameError:  #326 (line in Coconut source)
            _coconut_tre_check_0 = False  #326 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #326 (line in Coconut source)
            (xs, ys,) = (ys, _primitive(rest) if rest else rest,)  #326 (line in Coconut source)
            continue  #326 (line in Coconut source)
        else:  #326 (line in Coconut source)
            return _coconut_tail_call_of(_euclid)(ys, _primitive(rest) if rest else rest)  #326 (line in Coconut source)
        return None  #319 (line in Coconut source)


_coconut_recursive_func_1 = _euclid  #319 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_euclid)  #319 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def _remainder(xs: Powers, ys: Powers) -> Powers:  #329 (line in Coconut source)
    """What's left of xs, or, where a coefficient of ys doesn't divide its own, of some multiple."""  #330 (line in Coconut source)
    while True:  #329 (line in Coconut source)
        if not xs or max(xs) < max(ys):  #331 (line in Coconut source)
            return xs  #332 (line in Coconut source)
        x = xs[max(xs)]  #333 (line in Coconut source)
        y = ys[max(ys)]  #334 (line in Coconut source)
        shift = max(xs) - max(ys)  #335 (line in Coconut source)
        _coconut_case_match_to_5 = _ratio(x, y)  #336 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #337 (line in Coconut source)
        if TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #337 (line in Coconut source)
            _coconut_match_set_name_q = _coconut.unmatched  #337 (line in Coconut source)
            q = _coconut.unmatched  #337 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #337 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #337 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_15[0]  #337 (line in Coconut source)
                _coconut_case_match_check_5 = True  #337 (line in Coconut source)
        if _coconut_case_match_check_5:  #337 (line in Coconut source)
            q = _coconut_match_set_name_q  #337 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #337 (line in Coconut source)
            try:  #338 (line in Coconut source)
                _coconut_tre_check_0 = _remainder is _coconut_recursive_func_2  #338 (line in Coconut source)
            except _coconut.NameError:  #338 (line in Coconut source)
                _coconut_tre_check_0 = False  #338 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #338 (line in Coconut source)
                (xs, ys,) = (_less_multiple(xs, ys, shift, q), ys,)  #338 (line in Coconut source)
                continue  #338 (line in Coconut source)
            else:  #338 (line in Coconut source)
                return _coconut_tail_call_of(_remainder)(_less_multiple(xs, ys, shift, q), ys)  #338 (line in Coconut source)

        if _coconut_case_match_check_5 is False:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #339 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #339 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #339 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #339 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #339 (line in Coconut source)
                both = lcm(x, y)  #340 (line in Coconut source)
                try:  #341 (line in Coconut source)
                    _coconut_tre_check_0 = _remainder is _coconut_recursive_func_2  #341 (line in Coconut source)
                except _coconut.NameError:  #341 (line in Coconut source)
                    _coconut_tre_check_0 = False  #341 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #341 (line in Coconut source)
                    (xs, ys,) = (  #341 (line in Coconut source)
                        _less_multiple(  #342 (line in Coconut source)
                            _times_all(xs, exactly(both, x)), ys, shift, exactly(both, y)),  #343 (line in Coconut source)
                        ys,)  #345 (line in Coconut source)
                    continue  #341 (line in Coconut source)
                else:  #341 (line in Coconut source)
                    return _coconut_tail_call_of(_remainder)(  #341 (line in Coconut source)
                        _less_multiple(  #342 (line in Coconut source)
                            _times_all(xs, exactly(both, x)), ys, shift, exactly(both, y)),  #343 (line in Coconut source)
                        ys)  #345 (line in Coconut source)


        if _coconut_case_match_check_5 is False:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #336 (line in Coconut source)
                    _coconut.match_already_handled()  #336 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_5)  #336 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_5)  #336 (line in Coconut source)
        return None  #329 (line in Coconut source)
_coconut_recursive_func_2 = _remainder  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remainder)  #329 (line in Coconut source)
