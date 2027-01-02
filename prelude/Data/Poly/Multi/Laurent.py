#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfdbc307a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Poly/Multi/Laurent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Poly.Multi.Laurent (from the poly package): polynomials in any number of variables that can
have negative powers (see Data.Poly.Multi).

    (X ** -1 + Y) * (X + Y ** -1)           # 1 * X * Y + 2 + 1 * X^-1 * Y^-1

A variable, or a product of them, can have a negative power, or be written with Haskell's operator
for that: X ^- 1 is X ** -1.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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


if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Data.Euclidean import divide as _divide  #15 (line in Coconut source)
from prelude.Data.Euclidean import gcd as _gcd  #15 (line in Coconut source)
from prelude.Data.Euclidean import lcm as _lcm  #15 (line in Coconut source)
from prelude.Data.Poly.Multi import MultiPoly  #16 (line in Coconut source)
from prelude.Data.Poly.Multi import Terms  #16 (line in Coconut source)
from prelude.Data.Poly.Multi import toMultiPoly  #16 (line in Coconut source)
from prelude.Data.Poly.Multi import _padded  #16 (line in Coconut source)
from prelude.Data.Poly.Multi import _split  #16 (line in Coconut source)
from prelude.Data.Poly.Multi import _summed  #16 (line in Coconut source)
from prelude.Data.Poly.Multi import _width  #16 (line in Coconut source)
from prelude.Data.Semiring import isOne  #25 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_items_MultiLaurent(_coconut.typing.Tuple['T.Any', ...]):  #31 (line in Coconut source)
        pass  #31 (line in Coconut source)
    class _coconut_data_fields_MultiLaurent(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut_data_items_MultiLaurent, _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('terms',)  #31 (line in Coconut source)
        def __new__(cls, terms: 'T.Any') -> 'MultiLaurent[_coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def terms(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_MultiLaurent(_coconut.NamedTuple("MultiLaurent", [("terms", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
@derive_data_methods  #30 (line in Coconut source)
class MultiLaurent(_coconut_data_fields_MultiLaurent[_coconut_typevar_A_0], Terms, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data MultiLaurent v n a
    -- made by toMultiLaurent, the variables, and arithmetic; its field is a mapping from powers,
    --  without the zeros at the end, to coefficients
    """  #36 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('terms',)  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        terms: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (terms,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)

    def __iter__(self) -> T.Iterator[T.Any]:  #38 (line in Coconut source)
        return iter(self._sorted())  #38 (line in Coconut source)


    def __len__(self) -> int:  #40 (line in Coconut source)
        return len(self.terms)  #40 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #42 (line in Coconut source)
        return self._sorted()[i]  #42 (line in Coconut source)


    def __contains__(self, term: T.Any) -> bool:  #44 (line in Coconut source)
        return term in self._sorted()  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def _of(self, other: T.Any) -> T.Any:  #46 (line in Coconut source)
        # (a MultiPoly is a MultiLaurent too)
        if (isinstance)(other, MultiPoly):  #48 (line in Coconut source)
            return _coconut_tail_call_of(MultiLaurent)(other.terms)  #48 (line in Coconut source)
        return super()._of(other)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self._equals)(other)  #50 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #52 (line in Coconut source)
        return not self == other  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __hash__(self) -> int:  #54 (line in Coconut source)
        return _coconut_tail_call_of(self._hash)()  #54 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #56 (line in Coconut source)
        return [*self,] < [*other,]  #56 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #58 (line in Coconut source)
        return [*self,] <= [*other,]  #58 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #60 (line in Coconut source)
        return [*self,] > [*other,]  #60 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #62 (line in Coconut source)
        return [*self,] >= [*other,]  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __repr__(self) -> str:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self._shows(0))("")  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(self._shows)(d)  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> MultiLaurent[T.Any]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(MultiLaurent._made)(xs)  #69 (line in Coconut source)


    def __rnf__(self) -> Unit:  #71 (line in Coconut source)
        return ()  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def _reciprocal(self) -> T.Any:  #73 (line in Coconut source)
        _coconut_case_match_to_0 = [*self.terms.items(),]  #73 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #74 (line in Coconut source)
            _coconut_match_set_name_powers = _coconut.unmatched  #74 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #74 (line in Coconut source)
            powers = _coconut.unmatched  #74 (line in Coconut source)
            c = _coconut.unmatched  #74 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #74 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #74 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #74 (line in Coconut source)
                _coconut_match_set_name_powers = _coconut_match_temp_0[0]  #74 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0[1]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            powers = _coconut_match_set_name_powers  #74 (line in Coconut source)
            c = _coconut_match_set_name_c  #74 (line in Coconut source)
        if _coconut_case_match_check_0 and not (isOne(c)):  #74 (line in Coconut source)
            _coconut_case_match_check_0 = False  #74 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #74 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(powers, c)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                assert isOne(c)  #74 (line in Coconut source)
            return _coconut_tail_call_of(MultiLaurent)(_coconut_frozendict({tuple((-n for n in powers)): c}))  #75 (line in Coconut source)
        return _coconut_tail_call_of(error)("(^-) can be applied only to a monom with unit coefficient")  #77 (line in Coconut source)

    # GcdDomain, where every monomial with a unit for its coefficient is a unit:


    @_coconut_tco  #81 (line in Coconut source)
    def __divide__(self, other: T.Any) -> T.Any:  #81 (line in Coconut source)
        (offset1, poly1), (offset2, poly2) = map(unMultiLaurent, (self, self._of(other)))  #82 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #83 (line in Coconut source)
            lambda q: toMultiLaurent(_summed(offset1, [-n for n in offset2]), q),  #84 (line in Coconut source)
            _divide(poly1, poly2))  #85 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __gcd__(self, other: T.Any) -> T.Any:  #88 (line in Coconut source)
        return _coconut_tail_call_of(_of_polys)(_gcd, self, self._of(other))  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __lcm__(self, other: T.Any) -> T.Any:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_of_polys)(_lcm, self, self._of(other))  #90 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('terms',))  #90 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #93 (line in Coconut source)
if TYPE_CHECKING:  #93 (line in Coconut source)
    VMultiLaurent = _coconut.TypeAliasType("VMultiLaurent", 'MultiLaurent[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    VMultiLaurent = _coconut_type_alias('VMultiLaurent', 'MultiLaurent[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #93 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    UMultiLaurent = _coconut.TypeAliasType("UMultiLaurent", 'MultiLaurent[_coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    UMultiLaurent = _coconut_type_alias('UMultiLaurent', 'MultiLaurent[_coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #94 (line in Coconut source)



@_coconut_tco  #97 (line in Coconut source)
def _of_polys(  #97 (line in Coconut source)
    func: T.Any,  #98 (line in Coconut source)
    p: MultiLaurent[T.Any],  #99 (line in Coconut source)
    q: MultiLaurent[T.Any]  #100 (line in Coconut source)
    ) -> MultiLaurent[T.Any]:  #101 (line in Coconut source)
    return _coconut_tail_call_of(toMultiLaurent)([], func(unMultiLaurent(p)[1], unMultiLaurent(q)[1]))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_polys)  #97 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def toMultiLaurent(offset: _coconut.typing.Sequence[int], p: MultiPoly[_coconut_typevar_A_3]) -> MultiLaurent[_coconut_typevar_A_3]:  #105 (line in Coconut source)
    """
    toMultiLaurent :: Vector n Int -> MultiPoly v n a -> MultiLaurent v n a
    -- p times each variable to the power that's in a list
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(MultiLaurent._made)(((_summed(powers, offset), c) for powers, c in p.terms.items()))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMultiLaurent)  #105 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #113 (line in Coconut source)

def unMultiLaurent(p: MultiLaurent[_coconut_typevar_A_4]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[int], MultiPoly[_coconut_typevar_A_4]]):  #113 (line in Coconut source)
    """
    unMultiLaurent :: MultiLaurent v n a -> (Vector n Int, MultiPoly v n a)
    -- the lowest power of each variable, and what's left without them
    """  #117 (line in Coconut source)
    terms = p.terms.items()  #118 (line in Coconut source)
    lowest = tuple(  #119 (line in Coconut source)
        (min(powers)  #120 (line in Coconut source)
        for powers in zip(*[_padded(_width(p), powers) for powers, _ in terms])))  #121 (line in Coconut source)
    return (  #123 (line in Coconut source)
        lowest,  #124 (line in Coconut source)
        toMultiPoly(((_summed(powers, [-n for n in lowest]), c) for powers, c in terms)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unMultiLaurent)  #113 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def variable(i: int) -> MultiLaurent[T.Any]:  #129 (line in Coconut source)
    """
    -- the variable with this number, from 0 for X (which Haskell only has names for up to Z)
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(monomial)([0,] * i + [1,], 1)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variable)  #129 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def monomial(powers: _coconut.typing.Sequence[int], c: _coconut_typevar_A_5) -> MultiLaurent[_coconut_typevar_A_5]:  #136 (line in Coconut source)
    """
    monomial :: (Eq a, Semiring a) => Vector n Int -> a -> MultiLaurent v n a
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(MultiLaurent._made)([(powers, c),])  #140 (line in Coconut source)


#: X, Y, Z :: (Eq a, Semiring a) => MultiLaurent v n a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(monomial)  #136 (line in Coconut source)


X: MultiLaurent[T.Any] = variable(0)  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)
Y: MultiLaurent[T.Any] = variable(1)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)
Z: MultiLaurent[T.Any] = variable(2)  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


def _coconut_op_U5e_U2d(x: T.Any, n: int):  #149 (line in Coconut source)
    """
    (^-) :: (Eq a, Semiring a) => MultiLaurent v n a -> Int -> MultiLaurent v n a
    -- x ** -n, for a variable or a product of them
    """  #153 (line in Coconut source)
    return x**-n  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2d)  #149 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #157 (line in Coconut source)

def scale(powers: _coconut.typing.Sequence[int], c: _coconut_typevar_A_6, p: MultiLaurent[_coconut_typevar_A_6]) -> MultiLaurent[_coconut_typevar_A_6]:  #157 (line in Coconut source)
    """
    scale :: (Eq a, Semiring a) => Vector n Int -> a -> MultiLaurent v n a -> MultiLaurent v n a
    -- p * monomial(powers, c)
    """  #161 (line in Coconut source)
    return p * monomial(powers, c)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #157 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def eval(p: MultiLaurent[_coconut_typevar_A_7], values: _coconut.typing.Sequence[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #165 (line in Coconut source)
    """
    eval :: Field a => MultiLaurent v n a -> Vector n a -> a
    -- with a value for each variable. (A negative power of an int is a Fraction.)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(p._at)(values)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def subst(p: MultiPoly[T.Any], values: _coconut.typing.Sequence[T.Any]) -> T.Any:  #173 (line in Coconut source)
    """
    subst :: (Eq a, Semiring a) => MultiPoly v n a -> Vector n (MultiLaurent w n a) -> MultiLaurent w n a
    -- p, a MultiPoly, with others in the place of its variables
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(p._with_each)(values)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #173 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def deriv(i: int, p: MultiLaurent[_coconut_typevar_A_8]) -> MultiLaurent[_coconut_typevar_A_8]:  #181 (line in Coconut source)
    """
    deriv :: (Eq a, Ring a) => Finite n -> MultiLaurent v n a -> MultiLaurent v n a
    -- with respect to the variable with this number
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(p._derived)(i)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriv)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def segregate(p: MultiLaurent[T.Any]) -> T.Mapping[int, MultiLaurent[T.Any]]:  #189 (line in Coconut source)
    """
    segregate :: MultiLaurent v (1 + m) a -> VLaurent (MultiLaurent v m a)
    -- a mapping from the powers of X to polynomials in the other variables (see Data.Poly.Multi)
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(_split(p))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(segregate)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def unsegregate(parts: T.Mapping[int, MultiLaurent[T.Any]]) -> MultiLaurent[T.Any]:  #197 (line in Coconut source)
    """
    unsegregate :: VLaurent (MultiLaurent v m a) -> MultiLaurent v (1 + m) a
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(MultiLaurent._made)(  #201 (line in Coconut source)
        (((first, *powers), c)  #202 (line in Coconut source)
        for first, part in parts.items()  #203 (line in Coconut source)
        for powers, c in part.terms.items()))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsegregate)  #197 (line in Coconut source)


__all__ = ["_coconut_op_U5e_U2d",  #208 (line in Coconut source)
    "X",  #210 (line in Coconut source)
    "Y",  #211 (line in Coconut source)
    "Z",  #212 (line in Coconut source)
    "VMultiLaurent",  #213 (line in Coconut source)
    "UMultiLaurent",  #214 (line in Coconut source)
    "MultiLaurent",  #215 (line in Coconut source)
    "toMultiLaurent",  #216 (line in Coconut source)
    "unMultiLaurent",  #217 (line in Coconut source)
    "variable",  #218 (line in Coconut source)
    "monomial",  #219 (line in Coconut source)
    "scale",  #220 (line in Coconut source)
    "eval",  #221 (line in Coconut source)
    "subst",  #222 (line in Coconut source)
    "deriv",  #223 (line in Coconut source)
    "segregate",  #224 (line in Coconut source)
    "unsegregate"]  #225 (line in Coconut source)
