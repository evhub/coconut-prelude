#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a610110

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Poly/Laurent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Poly.Laurent (from the poly package): polynomials that can have negative powers (see
Data.Poly).

    (X ** -2 + 1) * (X - X ** -1)           # 1 * X + 0 * X^-1 + ... + (-1) * X^-3
    eval(X ** -1 + 1, 2)                    # Fraction(3, 2)

A power of X can be negative, or be written with Haskell's operator for that: X ^- 1 is X ** -1.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
import prelude.Data.Poly as _Poly  #15 (line in Coconut source)
from prelude.Data.Euclidean import divide as _divide  #16 (line in Coconut source)
from prelude.Data.Euclidean import gcd as _gcd  #16 (line in Coconut source)
from prelude.Data.Euclidean import lcm as _lcm  #16 (line in Coconut source)
from prelude.Data.Poly import Poly  #17 (line in Coconut source)
from prelude.Data.Poly import toPoly  #17 (line in Coconut source)
from prelude.Data.Poly.Internal import Arithmetic  #18 (line in Coconut source)
from prelude.Data.Poly.Internal import is_zero  #18 (line in Coconut source)
from prelude.Data.Poly.Internal import scaled  #18 (line in Coconut source)
from prelude.Data.Poly.Internal import shows_terms  #18 (line in Coconut source)
from prelude.Data.Poly.Multi import _raised  #19 (line in Coconut source)
from prelude.Data.Poly.Multi.Laurent import _coconut_op_U5e_U2d  #20 (line in Coconut source)
from prelude.Data.Semiring import isOne  #21 (line in Coconut source)
from prelude.Data.Semiring import times  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Laurent(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['(_coconut.typing.Tuple[int, _coconut_typevar_A_0])', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any', 'T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('offset', 'poly')  #25 (line in Coconut source)
        def __new__(cls, offset: 'T.Any', poly: 'T.Any') -> 'Laurent[_coconut.typing.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def offset(self) -> 'T.Any':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def poly(self) -> 'T.Any':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Laurent(_coconut.NamedTuple("Laurent", [("offset", 'T.Any'), ("poly", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
@derive_data_methods  #24 (line in Coconut source)
class Laurent(_coconut_data_fields_Laurent[_coconut_typevar_A_0], Arithmetic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data Laurent v a
    -- made by toLaurent, X, and arithmetic; its fields are the lowest power, and a Poly whose
    --  constant isn't zero to multiply it by
    """  #30 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('offset', 'poly')  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        offset: T.Any  #25 (line in Coconut source)
        poly: T.Any  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset, poly,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)

    def __iter__(self) -> T.Iterator[(_coconut.typing.Tuple[int, _coconut_typevar_A_0])]:  #32 (line in Coconut source)
        return enumerate(self.poly, self.offset)  #32 (line in Coconut source)


    def __len__(self) -> int:  #34 (line in Coconut source)
        return len(self.poly)  #34 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #36 (line in Coconut source)
        return [*self,][i]  #36 (line in Coconut source)


    def __contains__(self, term: T.Any) -> bool:  #38 (line in Coconut source)
        return term in [*self,]  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def _of(self, other: T.Any) -> T.Any:  #40 (line in Coconut source)
        # (a Poly is a Laurent too)
        if (isinstance)(other, Poly):  #42 (line in Coconut source)
            return _coconut_tail_call_of(toLaurent)(0, other)  #42 (line in Coconut source)
        return super()._of(other)  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _constant(c: T.Any) -> Laurent[T.Any]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Laurent)(0, Poly._constant(c))  #45 (line in Coconut source)


    def _coefficients(self) -> _coconut.typing.Sequence[T.Any]:  #47 (line in Coconut source)
        return self.poly.unPoly  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def _key(self) -> T.Any:  #49 (line in Coconut source)
        if self.offset:  #50 (line in Coconut source)
            return (self.offset, self.poly)  #50 (line in Coconut source)
        return _coconut_tail_call_of(self.poly._key)()  #50 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def _each(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(toLaurent)(  #53 (line in Coconut source)
            self.offset, self.poly._each(func))  #54 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __eq__(self, other: T.Any) -> bool:  #57 (line in Coconut source)
        return _coconut_tail_call_of(self._equals)(other)  #57 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #59 (line in Coconut source)
        return not self == other  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __hash__(self) -> int:  #61 (line in Coconut source)
        return _coconut_tail_call_of(self._hash)()  #61 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #63 (line in Coconut source)
        return unLaurent(self) < unLaurent(self._of(other))  #63 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #65 (line in Coconut source)
        return unLaurent(self) <= unLaurent(  #65 (line in Coconut source)
            self._of(other))  #66 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #69 (line in Coconut source)
        return unLaurent(self) > unLaurent(self._of(other))  #69 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #71 (line in Coconut source)
        return unLaurent(self) >= unLaurent(  #71 (line in Coconut source)
            self._of(other))  #72 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __repr__(self) -> str:  #75 (line in Coconut source)
        return _coconut_tail_call_of(self.__showsPrec__(0))("")  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #77 (line in Coconut source)
        return _coconut_tail_call_of(shows_terms)([([power,], c) for power, c in self], d)  #78 (line in Coconut source)


    def __rnf__(self) -> Unit:  #80 (line in Coconut source)
        return ()  #80 (line in Coconut source)

    # Semiring, Ring, and GcdDomain, where X is a unit:


    @_coconut_tco  #84 (line in Coconut source)
    def __plus__(self, other: T.Any) -> T.Any:  #84 (line in Coconut source)
        lowest = min(self.offset, other.offset)  #85 (line in Coconut source)
        return _coconut_tail_call_of(toLaurent)(lowest, self._from_power(lowest) + other._from_power(lowest))  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def _from_power(self, lowest: int) -> Poly[T.Any]:  #88 (line in Coconut source)
        """What X ** lowest is multiplied by to make it."""  #89 (line in Coconut source)
        return _coconut_tail_call_of(toPoly)([0,] * (self.offset - lowest) + [*self.poly,])  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __times__(self, other: T.Any) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(toLaurent)(  #92 (line in Coconut source)
            self.offset + other.offset, self.poly * other.poly)  #93 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def _reciprocal(self) -> T.Any:  #96 (line in Coconut source)
        if len(self) == 1 and isOne(self.poly[0]):  #97 (line in Coconut source)
            return _coconut_tail_call_of(Laurent)(-self.offset, self.poly)  #97 (line in Coconut source)
        return _coconut_tail_call_of(error)("(^-) can be applied only to a monom with unit coefficient")  #98 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __divide__(self, other: T.Any) -> T.Any:  #101 (line in Coconut source)
        q = self._of(other)  #102 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(toLaurent, self.offset - q.offset), _divide(self.poly, q.poly))  #103 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __gcd__(self, other: T.Any) -> T.Any:  #105 (line in Coconut source)
        return _coconut_tail_call_of(toLaurent)(  #105 (line in Coconut source)
            0, _gcd(self.poly, self._of(other).poly))  #106 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __lcm__(self, other: T.Any) -> T.Any:  #109 (line in Coconut source)
        return _coconut_tail_call_of(toLaurent)(  #109 (line in Coconut source)
            0, _lcm(self.poly, self._of(other).poly))  #110 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset', 'poly'))  #109 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #114 (line in Coconut source)
if TYPE_CHECKING:  #114 (line in Coconut source)
    VLaurent = _coconut.TypeAliasType("VLaurent", 'Laurent[_coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    VLaurent = _coconut_type_alias('VLaurent', 'Laurent[_coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #114 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    ULaurent = _coconut.TypeAliasType("ULaurent", 'Laurent[_coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    ULaurent = _coconut_type_alias('ULaurent', 'Laurent[_coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #115 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def toLaurent(offset: int, p: Poly[_coconut_typevar_A_3]) -> Laurent[_coconut_typevar_A_3]:  #118 (line in Coconut source)
    """
    toLaurent :: (Eq a, Semiring a) => Int -> Poly v a -> Laurent v a
    -- p * X^offset
    """  #122 (line in Coconut source)
    zeros = next((i for i, c in enumerate(p) if not is_zero(c)), len(p))  #123 (line in Coconut source)
    return _coconut_tail_call_of(Laurent)(offset + zeros if p else 0, Poly(p.unPoly[zeros:]))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLaurent)  #118 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #127 (line in Coconut source)

def unLaurent(p: Laurent[_coconut_typevar_A_4]) -> (_coconut.typing.Tuple[int, Poly[_coconut_typevar_A_4]]):  #127 (line in Coconut source)
    """
    unLaurent :: Laurent v a -> (Int, Poly v a)
    -- the lowest power, and what's left without it
    """  #131 (line in Coconut source)
    return (p.offset, p.poly)  #132 (line in Coconut source)


#: X :: (Eq a, Semiring a) => Laurent v a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unLaurent)  #127 (line in Coconut source)


X: Laurent[T.Any] = Laurent(1, Poly((1,)))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def leading(p: Laurent[_coconut_typevar_A_5]) -> Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_A_5])]:  #139 (line in Coconut source)
    """
    leading :: Laurent v a -> Maybe (Int, a)
    -- the highest power and its coefficient
    """  #143 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((power + p.offset, c)) for [power, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #144 (line in Coconut source)
    else:  #144 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #144 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_set_name_power = _coconut.unmatched  #144 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #144 (line in Coconut source)
                power = _coconut.unmatched  #144 (line in Coconut source)
                c = _coconut.unmatched  #144 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((power, c))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #144 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((power, c))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_set_name_power = _coconut_match_temp_0[0]  #144 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[1]  #144 (line in Coconut source)
            if _coconut_match_kwargs:  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((power, c))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            power = _coconut_match_set_name_power  #144 (line in Coconut source)
            c = _coconut_match_set_name_c  #144 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #144 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((power, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
            return (power + p.offset, c)  #144 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((power + p.offset, c)) for [power, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _Poly.leading(p.poly))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leading)  #139 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def monomial(power: int, c: _coconut_typevar_A_6) -> Laurent[_coconut_typevar_A_6]:  #147 (line in Coconut source)
    """
    monomial :: (Eq a, Semiring a) => Int -> a -> Laurent v a
    -- c * X^power
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(toLaurent)(power, Poly._constant(c))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monomial)  #147 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #155 (line in Coconut source)

def scale(power: int, c: _coconut_typevar_A_7, p: Laurent[_coconut_typevar_A_7]) -> Laurent[_coconut_typevar_A_7]:  #155 (line in Coconut source)
    """
    scale :: (Eq a, Semiring a) => Int -> a -> Laurent v a -> Laurent v a
    -- p * c * X^power
    """  #159 (line in Coconut source)
    return p * monomial(power, c)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #155 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def eval(p: Laurent[_coconut_typevar_A_8], x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #163 (line in Coconut source)
    """
    eval :: Field a => Laurent v a -> a -> a
    -- (a negative power of an int is a Fraction)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((times))(_Poly.eval(p.poly, x), _raised(x, p.offset))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #163 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def subst(p: Poly[T.Any], q: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    subst :: (Eq a, Semiring a) => Poly v a -> Laurent w a -> Laurent w a
    -- p, a Data.Poly Poly, with q in the place of X
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_Poly.subst)(p, q)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subst)  #171 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def deriv(p: Laurent[_coconut_typevar_A_9]) -> Laurent[_coconut_typevar_A_9]:  #179 (line in Coconut source)
    """
    deriv :: (Eq a, Ring a) => Laurent v a -> Laurent v a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(toLaurent)(p.offset - 1, toPoly((scaled(power, c) for power, c in p)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriv)  #179 (line in Coconut source)


__all__ = ["_coconut_op_U5e_U2d",  #186 (line in Coconut source)
    "VLaurent",  #188 (line in Coconut source)
    "ULaurent",  #189 (line in Coconut source)
    "X",  #190 (line in Coconut source)
    "Laurent",  #191 (line in Coconut source)
    "toLaurent",  #192 (line in Coconut source)
    "unLaurent",  #193 (line in Coconut source)
    "leading",  #194 (line in Coconut source)
    "monomial",  #195 (line in Coconut source)
    "scale",  #196 (line in Coconut source)
    "eval",  #197 (line in Coconut source)
    "subst",  #198 (line in Coconut source)
    "deriv"]  #199 (line in Coconut source)
