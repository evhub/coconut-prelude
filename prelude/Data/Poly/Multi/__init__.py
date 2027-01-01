#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdbc4c524

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/Poly/Multi/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Poly.Multi (from the poly package): polynomials in any number of variables.

    p = (X + Y) ** 2                        # 1 * X^2 + 2 * X * Y + 1 * Y^2
    eval(p, [2, 3])                         # 25
    subst(p, [X, X * Z]), deriv(1, p)       # with respect to Y: 2 * X + 2 * Y
    gcd(p, X ** 2 - Y ** 2)                 # 1 * X + 1 * Y, by Data.Euclidean's gcd

A MultiPoly has a coefficient for each list of powers (of X, of Y, and so on) that it has, which
is its Haskell type's n long; here, a list stands for any longer one that ends in zeros, so there's
no need to say how many variables there are. variable(i) is the variable with a number, which is
shown as X3, X4, and so on after Z. See Data.Poly for what coefficients can be.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
from itertools import zip_longest as _zip_longest  #16 (line in Coconut source)

from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.Data.Poly.Internal import Arithmetic  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import Powers  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import Term  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import alike  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import common_divisor  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import divided  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import exactly  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import is_zero  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import over  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import plain  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import quot_rem  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import scaled  #20 (line in Coconut source)
from prelude.Data.Poly.Internal import shows_terms  #20 (line in Coconut source)
from prelude.Data.Semiring import one  #35 (line in Coconut source)
from prelude.Data.Semiring import plus  #35 (line in Coconut source)
from prelude.Data.Semiring import power as _power  #35 (line in Coconut source)
from prelude.Data.Semiring import times  #35 (line in Coconut source)
from prelude.Data.Semiring import zero  #35 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    _Terms = _coconut.TypeAliasType("_Terms", 'T.Mapping[T.Tuple[int, ...], T.Any]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _Terms = _coconut_type_alias('_Terms', 'T.Mapping[T.Tuple[int, ...], T.Any]', _coconut.globals())  #38 (line in Coconut source)



def _trimmed(powers: _coconut.typing.Iterable[int]) -> T.Tuple[int, ...]:  #41 (line in Coconut source)
    """Powers without the zeros at the end."""  #42 (line in Coconut source)
    all_powers = tuple(powers)  #43 (line in Coconut source)
    last = max((i for i, power in enumerate(all_powers) if power), default=-1)  #44 (line in Coconut source)
    return all_powers[:last + 1]  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trimmed)  #41 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _summed(xs: _coconut.typing.Sequence[int], ys: _coconut.typing.Sequence[int]) -> T.Tuple[int, ...]:  #48 (line in Coconut source)
    return _coconut_tail_call_of(_trimmed)((x + y for x, y in _zip_longest(xs, ys, fillvalue=0)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summed)  #48 (line in Coconut source)


def _width(*polys: Terms) -> int:  #52 (line in Coconut source)
    """How many variables there are."""  #53 (line in Coconut source)
    return max((len(powers) for p in polys for powers in p.terms), default=0)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #52 (line in Coconut source)


def _padded(width: int, powers: _coconut.typing.Sequence[int]) -> T.Tuple[int, ...]:  #57 (line in Coconut source)
    return (*powers, *([0,] * (width - len(powers))))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #57 (line in Coconut source)


class Terms(Arithmetic):  #61 (line in Coconut source)
    """The base class of MultiPoly and MultiLaurent, whose field, terms, is a frozendict."""  #62 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)

    terms: T.Any  #65 (line in Coconut source)

    @classmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def _made(cls, terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut.typing.Iterable[int], T.Any])]) -> T.Self:  #68 (line in Coconut source)
        """From terms, adding those with the same powers, and dropping zeros."""  #69 (line in Coconut source)
        entries = [*terms,]  #70 (line in Coconut source)
        known, _ = alike([c for _, c in entries])  #71 (line in Coconut source)
        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_trimmed(powers), c)) for [powers, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #73 (line in Coconut source)
        else:  #72 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_match_set_name_powers = _coconut_sentinel  #72 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #72 (line in Coconut source)
                    powers = _coconut_sentinel  #72 (line in Coconut source)
                    c = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #72 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #72 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #72 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((powers, c))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #72 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #72 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((powers, c))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                _coconut_match_set_name_powers = _coconut_match_temp_0[0]  #72 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0[1]  #72 (line in Coconut source)
                if _coconut_match_kwargs:  #72 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((powers, c))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
                powers = _coconut_match_set_name_powers  #72 (line in Coconut source)
                c = _coconut_match_set_name_c  #72 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #72 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((powers, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
                return (_trimmed(powers), c)  #73 (line in Coconut source)

        summed: _Terms = mapreduce(  #72 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((_trimmed(powers), c)) for [powers, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #73 (line in Coconut source)
            zip([powers for powers, _ in entries], known),  #74 (line in Coconut source)
            reduce_func=plus)  #75 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_coconut_frozendict({powers: c for powers, c in summed.items() if not is_zero(c)}))  # type: ignore  #77 (line in Coconut source)


    @classmethod  #79 (line in Coconut source)
    @_coconut_tco  # type: ignore  #80 (line in Coconut source)
    def _constant(cls, c: T.Any) -> T.Self:  # type: ignore  #80 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_coconut_frozendict() if is_zero(c) else _coconut_frozendict({(): c}))  # type: ignore  #80 (line in Coconut source)


    def _coefficients(self) -> _coconut.typing.Sequence[T.Any]:  #82 (line in Coconut source)
        return [*self.terms.values(),]  #82 (line in Coconut source)


    def _key(self) -> T.Any:  #84 (line in Coconut source)
        return self.terms[()] if [*self.terms,] == [(),] else self.terms if self.terms else 0  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def _each(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Self:  #87 (line in Coconut source)
        return _coconut_tail_call_of(self._made)(  #87 (line in Coconut source)
            ((powers, func(c)) for powers, c in self.terms.items()))  #88 (line in Coconut source)


    def _sorted(self) -> _coconut.typing.Sequence[Term]:  #91 (line in Coconut source)
        """The terms from the lowest powers of X, and so on, with a power for each variable."""  #92 (line in Coconut source)
        width = _width(self)  #93 (line in Coconut source)
        return sorted(  #94 (line in Coconut source)
            [(_padded(width, powers), c) for powers, c in self.terms.items()], key=_coconut.operator.itemgetter((0)))  #95 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def _shows(self, d: int) -> _coconut.typing.Callable[[str], str]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(shows_terms)(self._sorted(), d)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Self:  #100 (line in Coconut source)
        return _coconut_tail_call_of(self._made)(  #100 (line in Coconut source)
            [*self.terms.items(), *other.terms.items()])  #101 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __times__(self, other: T.Any) -> T.Self:  #104 (line in Coconut source)
        xs, ys = alike(self._coefficients(), other._coefficients())  #105 (line in Coconut source)
        return _coconut_tail_call_of(self._made)(  #106 (line in Coconut source)
            ((_summed(p, q), (times)(x, y))  #107 (line in Coconut source)
            for p, x in zip(self.terms, xs)  #108 (line in Coconut source)
            for q, y in zip(other.terms, ys)))  #109 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def _at(self, values: _coconut.typing.Sequence[T.Any]) -> T.Any:  #112 (line in Coconut source)
        """What it comes to when each variable has a value from the coefficients' semiring."""  #113 (line in Coconut source)
        cs, xs = alike(self._coefficients(), values)  #114 (line in Coconut source)
        if plain(cs, xs):  #115 (line in Coconut source)
            return _coconut_tail_call_of(self._total)(cs, xs, 0, (_coconut.operator.add), (_coconut.operator.mul), _raised)  #116 (line in Coconut source)
        return _coconut_tail_call_of(self._total)(cs, xs, (asTypeOf)(zero, xs[0]), plus, times, _raised)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def _with_each(self, values: _coconut.typing.Sequence[T.Any]) -> T.Any:  #119 (line in Coconut source)
        """Itself with a polynomial in the place of each variable."""  #120 (line in Coconut source)
        return _coconut_tail_call_of(self._total)(self._coefficients(), values, values[0] * 0, (_coconut.operator.add), (_coconut.operator.mul), (_coconut.operator.pow))  #121 (line in Coconut source)


    def _total(  #123 (line in Coconut source)
        self,  #124 (line in Coconut source)
        cs: _coconut.typing.Sequence[T.Any],  #125 (line in Coconut source)
        values: _coconut.typing.Sequence[T.Any],  #126 (line in Coconut source)
        start: T.Any,  #127 (line in Coconut source)
        add: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #128 (line in Coconut source)
        mul: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #129 (line in Coconut source)
        raised: _coconut.typing.Callable[[T.Any, int], T.Any]  #130 (line in Coconut source)
        ) -> T.Any:  #131 (line in Coconut source)
        if len(values) < _width(self):  #132 (line in Coconut source)
            raise ValueError(f"{_width(self)} variables, but only {len(values)} values")  #133 (line in Coconut source)
        return reduce(  #134 (line in Coconut source)
            add, (  #135 (line in Coconut source)
                reduce(mul, (raised(x, n) for x, n in zip(values, powers) if n), c)  #137 (line in Coconut source)
                for powers, c in zip(self.terms, cs)),  #138 (line in Coconut source)
            start)  #140 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def _derived(self, i: int) -> T.Self:  #143 (line in Coconut source)
        return _coconut_tail_call_of(self._made)(  #143 (line in Coconut source)
            ((_summed(powers, _one_at(i, -1)), scaled(_power_of(i, powers), c))  #144 (line in Coconut source)
            for powers, c in self.terms.items()  #145 (line in Coconut source)
            if _power_of(i, powers)))  #146 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #143 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

def _one_at(i: int, n: int=1) -> _coconut.typing.Sequence[int]:  #150 (line in Coconut source)
    return [0,] * i + [n,]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_at)  #150 (line in Coconut source)


def _power_of(i: int, powers: _coconut.typing.Sequence[int]) -> int:  #153 (line in Coconut source)
    return powers[i] if i < len(powers) else 0  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power_of)  #153 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _raised(x: T.Any, n: int) -> T.Any:  #156 (line in Coconut source)
        """A number to a power, exactly, or anything else in a semiring to one."""  #156 (line in Coconut source)

        _coconut_case_x_0 = x  #159 (line in Coconut source)
        if n < 0:  #159 (line in Coconut source)
            return _raised(  #159 (line in Coconut source)
                over(1, _coconut_case_x_0) if (_coconut.isinstance)(_coconut_case_x_0, int) else exactly((asTypeOf)(one, _coconut_case_x_0), _coconut_case_x_0),  #160 (line in Coconut source)
                -n)  #159 (line in Coconut source)
        return x**n if plain([x,]) else _power(x, n)  #162 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 x, n', {"x": 'T.Any', "n": 'int', "return": 'T.Any'})  #156 (line in Coconut source)
    def _raised(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """A number to a power, exactly, or anything else in a semiring to one."""  #156 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #156 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #156 (line in Coconut source)
        while True:  #156 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
            if not _coconut_match_check_0:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #159 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_0 = True  #159 (line in Coconut source)
                if _coconut_match_check_0:  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  #159 (line in Coconut source)
                    n = _coconut_match_set_name_n  #159 (line in Coconut source)
                    if n < 0:  #159 (line in Coconut source)

                        try:  #159 (line in Coconut source)
                            _coconut_tre_check_0 = _raised is _coconut_recursive_func_0  #159 (line in Coconut source)
                        except _coconut.NameError:  #159 (line in Coconut source)
                            _coconut_tre_check_0 = False  #159 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #159 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #159 (line in Coconut source)
                                over(1, x) if (_coconut.isinstance)(x, int) else exactly((asTypeOf)(one, x), x), -n)  #160 (line in Coconut source)
                            continue  #159 (line in Coconut source)
                        else:  #159 (line in Coconut source)
                            return _coconut_tail_call_of(_raised)(  #159 (line in Coconut source)
                                over(1, x) if (_coconut.isinstance)(x, int) else exactly((asTypeOf)(one, x), x), -n)  #160 (line in Coconut source)

                    else:  #159 (line in Coconut source)
                        _coconut_match_check_0 = False  #159 (line in Coconut source)

            if not _coconut_match_check_0:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #162 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #162 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #162 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_4  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_0 = True  #162 (line in Coconut source)
                if _coconut_match_check_0:  #162 (line in Coconut source)
                    x = _coconut_match_set_name_x  #162 (line in Coconut source)
                    n = _coconut_match_set_name_n  #162 (line in Coconut source)

                    if plain([x,]):  #162 (line in Coconut source)
                        return x**n  #162 (line in Coconut source)
                    return _coconut_tail_call_of(_power)(x, n)  #162 (line in Coconut source)



            if _coconut_match_check_0 is False:  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _raised', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)
            return None  #156 (line in Coconut source)

    _coconut_recursive_func_0 = _raised  #156 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #166 (line in Coconut source)
if TYPE_CHECKING:  #166 (line in Coconut source)
    class _coconut_data_items_MultiPoly(_coconut.typing.Tuple['T.Any', ...]):  #166 (line in Coconut source)
        pass  #166 (line in Coconut source)
    class _coconut_data_fields_MultiPoly(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut_data_items_MultiPoly, _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0]):  #166 (line in Coconut source)
        __match_args__ = ('terms',)  #166 (line in Coconut source)
        def __new__(cls, terms: 'T.Any') -> 'MultiPoly[_coconut.typing.Any]':  #166 (line in Coconut source)
            raise _coconut.NotImplementedError()  #166 (line in Coconut source)
        @_coconut.property  #166 (line in Coconut source)
        def terms(self) -> 'T.Any':  #166 (line in Coconut source)
            raise _coconut.NotImplementedError()  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    class _coconut_data_fields_MultiPoly(_coconut.NamedTuple("MultiPoly", [("terms", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #166 (line in Coconut source)
        __slots__ = ()  #166 (line in Coconut source)
@derive_data_methods  #165 (line in Coconut source)
class MultiPoly(_coconut_data_fields_MultiPoly[_coconut_typevar_A_0], Terms, _coconut.typing.Generic[_coconut_typevar_A_0]):  #166 (line in Coconut source)
    """
    data MultiPoly v n a
    -- made by toMultiPoly, the variables, and arithmetic; its field is a mapping from powers,
    --  without the zeros at the end, to coefficients
    """  #171 (line in Coconut source)

    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('terms',)  #166 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #166 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #166 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        terms: T.Any  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (terms,) = _coconut.data_field_getters(1)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #166 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #166 (line in Coconut source)
        __iter_getitem__ = None  #166 (line in Coconut source)

    def __iter__(self) -> T.Iterator[T.Any]:  #173 (line in Coconut source)
        return iter(unMultiPoly(self))  #173 (line in Coconut source)


    def __len__(self) -> int:  #175 (line in Coconut source)
        return len(self.terms)  #175 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #177 (line in Coconut source)
        return unMultiPoly(self)[i]  #177 (line in Coconut source)


    def __contains__(self, term: T.Any) -> bool:  #179 (line in Coconut source)
        return term in unMultiPoly(self)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #181 (line in Coconut source)
        return _coconut_tail_call_of(self._equals)(other)  #181 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #183 (line in Coconut source)
        return not self == other  #183 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def __hash__(self) -> int:  #185 (line in Coconut source)
        return _coconut_tail_call_of(self._hash)()  #185 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #187 (line in Coconut source)
        return [*self,] < [*other,]  #187 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #189 (line in Coconut source)
        return [*self,] <= [*other,]  #189 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #191 (line in Coconut source)
        return [*self,] > [*other,]  #191 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #193 (line in Coconut source)
        return [*self,] >= [*other,]  #193 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def __repr__(self) -> str:  #195 (line in Coconut source)
        return _coconut_tail_call_of(self._shows(0))("")  #195 (line in Coconut source)


    @_coconut_tco  #197 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #197 (line in Coconut source)
        return _coconut_tail_call_of(self._shows)(d)  #197 (line in Coconut source)


    @staticmethod  #199 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> MultiPoly[T.Any]:  #200 (line in Coconut source)
        return _coconut_tail_call_of(toMultiPoly)(xs)  #200 (line in Coconut source)


    def __rnf__(self) -> Unit:  #202 (line in Coconut source)
        return ()  #202 (line in Coconut source)

    # GcdDomain, and, in one variable, Euclidean:


    def __quotRem__(self, other: T.Any) -> T.Any:  #206 (line in Coconut source)
        q, r = quot_rem(*_in_one(self, self._of(other)))  #207 (line in Coconut source)
        return (_from_one(q), _from_one(r))  #208 (line in Coconut source)


    def __degree__(self) -> int:  #210 (line in Coconut source)
        return max(  #210 (line in Coconut source)
            (powers[0] if powers else 0 for powers in self.terms), default=0)  #211 (line in Coconut source)


    @_coconut_tco  #214 (line in Coconut source)
    def __divide__(self, other: T.Any) -> T.Any:  #214 (line in Coconut source)
        return _coconut_tail_call_of(_divided)(self, self._of(other))  #214 (line in Coconut source)


    @_coconut_tco  #216 (line in Coconut source)
    def __gcd__(self, other: T.Any) -> T.Any:  #216 (line in Coconut source)
        common = _common_divisor(self, self._of(other))  #217 (line in Coconut source)
        if common:  #218 (line in Coconut source)
            return _coconut_tail_call_of(common._signed)(common._sorted()[-1][1])  #218 (line in Coconut source)
        return common  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('terms',))  #218 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #221 (line in Coconut source)
if TYPE_CHECKING:  #221 (line in Coconut source)
    VMultiPoly = _coconut.TypeAliasType("VMultiPoly", 'MultiPoly[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    VMultiPoly = _coconut_type_alias('VMultiPoly', 'MultiPoly[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #221 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #222 (line in Coconut source)
if TYPE_CHECKING:  #222 (line in Coconut source)
    UMultiPoly = _coconut.TypeAliasType("UMultiPoly", 'MultiPoly[_coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    UMultiPoly = _coconut_type_alias('UMultiPoly', 'MultiPoly[_coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #222 (line in Coconut source)



# In one variable, or, for more, in the first one, with polynomials in the others as coefficients:


def _in_one(*polys: MultiPoly[T.Any]) -> _coconut.typing.Sequence[Powers]:  #228 (line in Coconut source)
    if _width(*polys) > 1:  #229 (line in Coconut source)
        raise TypeError(  #230 (line in Coconut source)
            "only polynomials in one variable have a quotient and a remainder")  #231 (line in Coconut source)
    xs, ys = alike(*[p._coefficients() for p in polys])  #233 (line in Coconut source)
    return [  #234 (line in Coconut source)
        {powers[0] if powers else 0: c for powers, c in zip(p.terms, cs)}  #235 (line in Coconut source)
        for p, cs in zip(polys, (xs, ys))]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_one)  #228 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _from_one(powers: Powers) -> MultiPoly[T.Any]:  #240 (line in Coconut source)
    return _coconut_tail_call_of(toMultiPoly)(  #240 (line in Coconut source)
        (((p,), c) for p, c in powers.items()))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_one)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _divided(xs: MultiPoly[T.Any], ys: MultiPoly[T.Any]) -> Maybe[MultiPoly[T.Any]]:  #245 (line in Coconut source)
    if _width(xs, ys) > 1:  #246 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_joined, divided(_split(xs), _split(ys)))  #247 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_from_one, divided(*_in_one(xs, ys)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #245 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _common_divisor(xs: MultiPoly[T.Any], ys: MultiPoly[T.Any]) -> MultiPoly[T.Any]:  #251 (line in Coconut source)
    if _width(xs, ys) > 1:  #252 (line in Coconut source)
        return _coconut_tail_call_of(_joined)(common_divisor(_split(xs), _split(ys)))  #253 (line in Coconut source)
    return _coconut_tail_call_of(_from_one)(common_divisor(*_in_one(xs, ys)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common_divisor)  #251 (line in Coconut source)


def _split(p: Terms) -> Powers:  #257 (line in Coconut source)
    """By the power of X, what it's multiplied by, whose X is p's Y."""  #258 (line in Coconut source)
    if TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_lambda_1 = (  #265 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #264 (line in Coconut source)
                    first, p._made(((powers[1:], c) for powers, c in terms)))) for  #265 (line in Coconut source)
                [first, terms] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #264 (line in Coconut source)
    else:  #259 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #259 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #259 (line in Coconut source)
                _coconut_match_set_name_terms = _coconut_sentinel  #259 (line in Coconut source)
                first = _coconut_sentinel  #259 (line in Coconut source)
                terms = _coconut_sentinel  #259 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((first, terms))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #259 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((first, terms))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_match_temp_5[0]  #259 (line in Coconut source)
            _coconut_match_set_name_terms = _coconut_match_temp_5[1]  #259 (line in Coconut source)
            if _coconut_match_kwargs:  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((first, terms))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            first = _coconut_match_set_name_first  #259 (line in Coconut source)
            terms = _coconut_match_set_name_terms  #259 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #259 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((first, terms))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)
            return (first, p._made(((powers[1:], c) for powers, c in terms)))  #265 (line in Coconut source)

    if TYPE_CHECKING:  #259 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(powers[0] if powers else 0) for  #261 (line in Coconut source)
                    [powers, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #265 (line in Coconut source)
    else:  #259 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #259 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_set_name_powers = _coconut_sentinel  #259 (line in Coconut source)
                powers = _coconut_sentinel  #259 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((powers, _))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #259 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((powers, _))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            _coconut_match_set_name_powers = _coconut_match_temp_6[0]  #259 (line in Coconut source)
            if _coconut_match_kwargs:  #259 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((powers, _))', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)
            powers = _coconut_match_set_name_powers  #259 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #259 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((powers, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)
            return powers[0] if powers else 0  #261 (line in Coconut source)

    return ((dict)(  #268 (line in Coconut source)
        (_coconut.map)(  #263 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((  #264 (line in Coconut source)
                first, p._made(((powers[1:], c) for powers, c in terms)))) for  #265 (line in Coconut source)
            [first, terms] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1),  #264 (line in Coconut source)
        ((collectby)(((lambda _coconut_lambda_arg_0: ([(powers[0] if powers else 0) for [powers, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2),  #261 (line in Coconut source)
        p.terms.items()))  #260 (line in Coconut source)
        .items())))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #257 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _joined(parts: Powers) -> MultiPoly[T.Any]:  #272 (line in Coconut source)
    return _coconut_tail_call_of(MultiPoly._made)(  #273 (line in Coconut source)
        (((first, *powers), c)  #274 (line in Coconut source)
        for first, part in parts.items()  #275 (line in Coconut source)
        for powers, c in part.terms.items()))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #272 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def segregate(p: MultiPoly[T.Any]) -> T.Mapping[int, MultiPoly[T.Any]]:  #280 (line in Coconut source)
    """
    segregate :: MultiPoly v (1 + m) a -> VPoly (MultiPoly v m a)
    -- as a polynomial in X alone: a mapping from the powers of X to polynomials in the other
    --  variables, whose X is p's Y, and so on
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(_split(p))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(segregate)  #280 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def unsegregate(parts: T.Mapping[int, MultiPoly[T.Any]]) -> MultiPoly[T.Any]:  #289 (line in Coconut source)
    """
    unsegregate :: VPoly (MultiPoly v m a) -> MultiPoly v (1 + m) a
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(parts)  #293 (line in Coconut source)


# Making polynomials:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsegregate)  #289 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def toMultiPoly(terms: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut.typing.Iterable[int], _coconut_typevar_A_3])]) -> MultiPoly[_coconut_typevar_A_3]:  #299 (line in Coconut source)
    """
    toMultiPoly :: (Eq a, Num a) => v (Vector n Word, a) -> MultiPoly v n a
    -- from lists of powers and their coefficients, which are added if a list is there twice
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(MultiPoly._made)(terms)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMultiPoly)  #299 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #307 (line in Coconut source)

def unMultiPoly(p: MultiPoly[_coconut_typevar_A_4]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[int, ...], _coconut_typevar_A_4])]:  #307 (line in Coconut source)
    """
    unMultiPoly :: MultiPoly v n a -> v (Vector n Word, a)
    -- in the order of the powers
    """  #311 (line in Coconut source)
    return T.cast(T.Any, p)._sorted()  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unMultiPoly)  #307 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def variable(i: int) -> MultiPoly[T.Any]:  #315 (line in Coconut source)
    """
    -- the variable with this number, from 0 for X (which Haskell only has names for up to Z)
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(MultiPoly)(_coconut_frozendict({tuple(_one_at(i)): 1}))  #319 (line in Coconut source)


#: X, Y, Z :: (Eq a, Num a) => MultiPoly v n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(variable)  #315 (line in Coconut source)


X: MultiPoly[T.Any] = variable(0)  #323 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #323 (line in Coconut source)
Y: MultiPoly[T.Any] = variable(1)  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)
Z: MultiPoly[T.Any] = variable(2)  #325 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #325 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def monomial(powers: _coconut.typing.Sequence[int], c: _coconut_typevar_A_5) -> MultiPoly[_coconut_typevar_A_5]:  #328 (line in Coconut source)
    """
    monomial :: (Eq a, Num a) => Vector n Word -> a -> MultiPoly v n a
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(toMultiPoly)([(powers, c),])  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monomial)  #328 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #335 (line in Coconut source)

def scale(powers: _coconut.typing.Sequence[int], c: _coconut_typevar_A_6, p: MultiPoly[_coconut_typevar_A_6]) -> MultiPoly[_coconut_typevar_A_6]:  #335 (line in Coconut source)
    """
    scale :: (Eq a, Num a) => Vector n Word -> a -> MultiPoly v n a -> MultiPoly v n a
    -- p * monomial(powers, c)
    """  #339 (line in Coconut source)
    return p * monomial(powers, c)  #340 (line in Coconut source)


# Using them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #335 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def eval(p: MultiPoly[_coconut_typevar_A_7], values: _coconut.typing.Sequence[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #346 (line in Coconut source)
    """
    eval :: Num a => MultiPoly v n a -> Vector n a -> a
    -- with a value for each variable
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(p._at)(values)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #346 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def subst(p: MultiPoly[T.Any], values: _coconut.typing.Sequence[T.Any]) -> T.Any:  #354 (line in Coconut source)
    """
    subst :: (Eq a, Num a) => MultiPoly v n a -> Vector n (MultiPoly w m a) -> MultiPoly w m a
    -- p with other polynomials (of any kind) in the place of its variables
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(p._with_each)(values)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #354 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def deriv(i: int, p: MultiPoly[_coconut_typevar_A_8]) -> MultiPoly[_coconut_typevar_A_8]:  #362 (line in Coconut source)
    """
    deriv :: (Eq a, Num a) => Finite n -> MultiPoly v n a -> MultiPoly v n a
    -- with respect to the variable with this number
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(p._derived)(i)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriv)  #362 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def integral(i: int, p: MultiPoly[T.Any]) -> MultiPoly[T.Any]:  #370 (line in Coconut source)
    """
    integral :: (Fractional a) => Finite n -> MultiPoly v n a -> MultiPoly v n a
    -- with respect to the variable with this number. (Of ints, it has Fractions.)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(toMultiPoly)(  #375 (line in Coconut source)
        ((_summed(powers, _one_at(i)), over(c, _power_of(i, powers) + 1))  #376 (line in Coconut source)
        for powers, c in p.terms.items()))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(integral)  #370 (line in Coconut source)


__all__ = [  #381 (line in Coconut source)
    "X",  #382 (line in Coconut source)
    "Y",  #383 (line in Coconut source)
    "Z",  #384 (line in Coconut source)
    "VMultiPoly",  #385 (line in Coconut source)
    "UMultiPoly",  #386 (line in Coconut source)
    "MultiPoly",  #387 (line in Coconut source)
    "segregate",  #388 (line in Coconut source)
    "unsegregate",  #389 (line in Coconut source)
    "toMultiPoly",  #390 (line in Coconut source)
    "unMultiPoly",  #391 (line in Coconut source)
    "variable",  #392 (line in Coconut source)
    "monomial",  #393 (line in Coconut source)
    "scale",  #394 (line in Coconut source)
    "eval",  #395 (line in Coconut source)
    "subst",  #396 (line in Coconut source)
    "deriv",  #397 (line in Coconut source)
    "integral"]  #398 (line in Coconut source)
