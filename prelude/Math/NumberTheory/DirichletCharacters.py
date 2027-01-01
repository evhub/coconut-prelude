#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x76e48dcc

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Math/NumberTheory/DirichletCharacters.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.NumberTheory.DirichletCharacters (from arithmoi): the functions from residues to roots of
unity that a product goes through.

    chi = indexToChar(45, 5)                    # the fifth of the 24 characters by the modulus 45
    evalGeneral(chi, 7)                         # NonZero e^(2πi/3)
    induced(135, chi)                           # Just(the character that agrees with it)

In Haskell, a character's modulus is in its type; here, the functions that make one take it first.
A character knows its modulus, so the others don't need it, and take an ordinary int as well as a
Mod.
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


from math import gcd as _gcd  #14 (line in Coconut source)
from math import lcm as _lcm  #14 (line in Coconut source)
from math import prod as _prod  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.Data.Mod import Mod  #17 (line in Coconut source)
from prelude.Data.Semigroup import stimes  #18 (line in Coconut source)
from prelude.Data.Vector import Vector  #19 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Chinese import chinese  #20 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Multiplicative import discrete_logarithm  #21 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Multiplicative import generates  #21 (line in Coconut source)
from prelude.Math.NumberTheory.Moduli.Multiplicative import MultMod  #21 (line in Coconut source)
from prelude.Math.NumberTheory.Primes.Internal import factor_int  #26 (line in Coconut source)
from prelude.Math.NumberTheory.RootsOfUnity import RootOfUnity  #27 (line in Coconut source)
from prelude.Math.NumberTheory.RootsOfUnity import toComplex  #27 (line in Coconut source)
from prelude.Math.NumberTheory.RootsOfUnity import toRootOfUnity  #27 (line in Coconut source)
from prelude.base.classes import fmap  #32 (line in Coconut source)
from prelude.base.classes import mappend  #32 (line in Coconut source)
from prelude.base.deriving import deriving  #33 (line in Coconut source)
from prelude.base.deriving import Ord  #33 (line in Coconut source)
from prelude.base.num import over  #34 (line in Coconut source)
from prelude.base.types import error  #35 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)


_ONE = RootOfUnity.__mempty__()  #38 (line in Coconut source)


# Zero, or a root of unity:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_OrZero: 'OrZero[_coconut.typing.Any]'  #45 (line in Coconut source)
@deriving(Ord)  #44 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OrZero'))  #45 (line in Coconut source)
class _coconut_union_OrZero(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
    """
    type OrZero a = Ap Maybe a
    -- as a Monoid, a product with a Zero is Zero (unlike Maybe's Nothing)
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_OrZero[_coconut.typing.Any]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OrZero[_coconut.typing.Any]]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Zero', 'NonZero')  #45 (line in Coconut source)

    if TYPE_CHECKING:  #55 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_0], NonZero[_coconut_typevar_A_0]], other: OrZero[_coconut_typevar_A_0]) -> OrZero[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)

            if _coconut.isinstance(self, NonZero) and _coconut.isinstance(other, NonZero):  #57 (line in Coconut source)
                x = self.value  #57 (line in Coconut source)
                y = other.value  #57 (line in Coconut source)
                return NonZero(mappend(x, y))  #57 (line in Coconut source)
            return Zero()  #58 (line in Coconut source)

    else:  #55 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'OrZero[_coconut_typevar_A_0]', "return": 'OrZero[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #55 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #55 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #55 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            if not _coconut_match_check_0:  #57 (line in Coconut source)
                if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, NonZero)) and (_coconut.isinstance(_coconut_match_temp_1, NonZero)):  #57 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, NonZero, 'NonZero', 1)  #57 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, NonZero, 'NonZero', 1)  #57 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #57 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)
                    y = _coconut_match_set_name_y  #57 (line in Coconut source)

                    return NonZero(mappend(x, y))  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)

                    return Zero()  #58 (line in Coconut source)


            if _coconut_match_check_0 is False:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




    if TYPE_CHECKING:  #60 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Zero[_coconut_typevar_A_0], NonZero[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], /) -> OrZero[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)

            if _coconut.isinstance(self, NonZero):  #62 (line in Coconut source)
                x = self.value  #62 (line in Coconut source)
                return NonZero(func(x))  #62 (line in Coconut source)
            return Zero()  #63 (line in Coconut source)


    else:  #60 (line in Coconut source)
        @_coconut_match_params('2 self, func')  #60 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #60 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
            if not _coconut_match_check_1:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #62 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, NonZero):  #62 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, NonZero, 'NonZero', 1)  #62 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #62 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #62 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_1 = True  #62 (line in Coconut source)
                if _coconut_match_check_1:  #62 (line in Coconut source)
                    x = _coconut_match_set_name_x  #62 (line in Coconut source)
                    func = _coconut_match_set_name_func  #62 (line in Coconut source)

                    return NonZero(func(x))  #62 (line in Coconut source)

            if not _coconut_match_check_1:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_1 = True  #63 (line in Coconut source)
                if _coconut_match_check_1:  #63 (line in Coconut source)

                    return Zero()  #63 (line in Coconut source)



            if _coconut_match_check_1 is False:  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)
class Zero(_coconut_union_OrZero[_coconut_typevar_A_0], _coconut.collections.namedtuple("Zero", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
        __match_args__ = ('value',)  #52 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #52 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #52 (line in Coconut source)
        @_coconut.property  #52 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.NamedTuple("NonZero", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
        __slots__ = ()  #52 (line in Coconut source)
class NonZero(_coconut_union_OrZero[_coconut_typevar_A_0], _coconut_data_fields_NonZero[_coconut_typevar_A_0], _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('value',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        value: _coconut_typevar_A_0  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #52 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    OrZero: _coconut.typing.TypeAlias = _coconut.typing.Union[Zero[_coconut_typevar_A_0], NonZero[_coconut_typevar_A_0]]  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_OrZero.__union_variants__ = (Zero, NonZero)  #45 (line in Coconut source)
    _coconut_union_OrZero.__union__ = _coconut_union_OrZero  #45 (line in Coconut source)
    OrZero = _coconut_union_OrZero  #45 (line in Coconut source)

if TYPE_CHECKING:  #66 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def orZeroToNum(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: OrZero[_coconut_typevar_A_1]) -> T.Any:  #66 (line in Coconut source)
        """
    orZeroToNum :: Num a => (b -> a) -> OrZero b -> a
    """  #66 (line in Coconut source)

        if _coconut.isinstance(x, NonZero):  #71 (line in Coconut source)
            _coconut_case_x_0 = x.value  #71 (line in Coconut source)
            return func(_coconut_case_x_0)  #71 (line in Coconut source)
        return 0  #72 (line in Coconut source)


# A character is a product of one for each prime power in its modulus, which is known by its value
# for a generator of the residues (or, for a power of 2, for the two generators -1 and exp(4)).


else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"return": 'T.Any'})  #66 (line in Coconut source)
    def orZeroToNum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """
    orZeroToNum :: Num a => (b -> a) -> OrZero b -> a
    """  #66 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_2:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, NonZero):  #71 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, NonZero, 'NonZero', 1)  #71 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_2 = True  #71 (line in Coconut source)
            if _coconut_match_check_2:  #71 (line in Coconut source)
                func = _coconut_match_set_name_func  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #71 (line in Coconut source)

        if not _coconut_match_check_2:  #72 (line in Coconut source)
            if _coconut_match_args_len == 2:  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_2 = True  #72 (line in Coconut source)
            if _coconut_match_check_2:  #72 (line in Coconut source)

                return 0  #72 (line in Coconut source)







        if _coconut_match_check_2 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def orZeroToNum[A]', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




class _coconut_union__Factor(_coconut.union_base):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_OddPrime], _coconut.typing.Type[_TwoPower], _coconut.typing.Type[_Two]], ...]]'  #79 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Factor]]'  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        _coconut_union_variants = ('_OddPrime', '_TwoPower', '_Two')  #79 (line in Coconut source)

    if TYPE_CHECKING:  #87 (line in Coconut source)
        @property  #87 (line in Coconut source)
        def modulus(self: _Factor) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #87 (line in Coconut source)
                if _coconut.isinstance(self, _OddPrime) or _coconut.isinstance(self, _TwoPower) or _coconut.isinstance(self, _Two):  #87 (line in Coconut source)
                    pass  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #87 (line in Coconut source)
            if _coconut.isinstance(self, _OddPrime):  #90 (line in Coconut source)
                p = self.prime  #90 (line in Coconut source)
                _coconut_case_k_0 = self.power  #90 (line in Coconut source)
                return p**_coconut_case_k_0  #90 (line in Coconut source)
            if _coconut.isinstance(self, _TwoPower):  #91 (line in Coconut source)
                _coconut_case_k_1 = self.power  #91 (line in Coconut source)
                return 2**_coconut_case_k_1  #91 (line in Coconut source)
            if _coconut.isinstance(self, _Two):  #92 (line in Coconut source)
                return 2  #92 (line in Coconut source)

            raise _coconut.NotImplementedError  #87 (line in Coconut source)
    else:  #87 (line in Coconut source)
        @property  #87 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'int'}, classdict=_coconut.locals())  #88 (line in Coconut source)
        def modulus(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #88 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #88 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            if not _coconut_match_check_3:  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, _OddPrime):  #90 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _OddPrime and _coconut.len(_coconut_match_temp_9) == 4 else _coconut_match_data_fields(_coconut_match_temp_9, _OddPrime, '_OddPrime', 4)  #90 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_10[0]  #90 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_10[1]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_3 = True  #90 (line in Coconut source)
                if _coconut_match_check_3:  #90 (line in Coconut source)
                    p = _coconut_match_set_name_p  #90 (line in Coconut source)
                    k = _coconut_match_set_name_k  #90 (line in Coconut source)

                    return p**k  #90 (line in Coconut source)

            if not _coconut_match_check_3:  #91 (line in Coconut source)
                if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, _TwoPower):  #91 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _TwoPower and _coconut.len(_coconut_match_temp_11) == 3 else _coconut_match_data_fields(_coconut_match_temp_11, _TwoPower, '_TwoPower', 3)  #91 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #91 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_12[0]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_3 = True  #91 (line in Coconut source)
                if _coconut_match_check_3:  #91 (line in Coconut source)
                    k = _coconut_match_set_name_k  #91 (line in Coconut source)

                    return 2**k  #91 (line in Coconut source)

            if not _coconut_match_check_3:  #92 (line in Coconut source)
                if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, _Two):  #92 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Two and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, _Two, '_Two', 0)  #92 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_3 = True  #92 (line in Coconut source)
                if _coconut_match_check_3:  #92 (line in Coconut source)

                    return 2  #92 (line in Coconut source)


            if _coconut_match_check_3 is False:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def modulus', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




    if TYPE_CHECKING:  #94 (line in Coconut source)
        @property  #94 (line in Coconut source)
        def orders(self: _Factor) -> _coconut.typing.Sequence[int]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            """How many values each of the roots can have."""  #94 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #94 (line in Coconut source)
                if _coconut.isinstance(self, _OddPrime) or _coconut.isinstance(self, _TwoPower) or _coconut.isinstance(self, _Two):  #94 (line in Coconut source)
                    pass  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #94 (line in Coconut source)
            if _coconut.isinstance(self, _OddPrime):  #98 (line in Coconut source)
                p = self.prime  #98 (line in Coconut source)
                _coconut_case_k_2 = self.power  #98 (line in Coconut source)
                return [p**(_coconut_case_k_2 - 1) * (p - 1),]  #98 (line in Coconut source)
            if _coconut.isinstance(self, _TwoPower):  #99 (line in Coconut source)
                _coconut_case_k_3 = self.power  #99 (line in Coconut source)
                return [2, 2**(_coconut_case_k_3 - 2)]  #99 (line in Coconut source)
            if _coconut.isinstance(self, _Two):  #100 (line in Coconut source)
                return []  #100 (line in Coconut source)

            raise _coconut.NotImplementedError  #94 (line in Coconut source)
    else:  #94 (line in Coconut source)
        @property  #94 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[int]'}, classdict=_coconut.locals())  #95 (line in Coconut source)
        def orders(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
            """How many values each of the roots can have."""  #95 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #95 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #95 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #95 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
            if not _coconut_match_check_4:  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, _OddPrime):  #98 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _OddPrime and _coconut.len(_coconut_match_temp_15) == 4 else _coconut_match_data_fields(_coconut_match_temp_15, _OddPrime, '_OddPrime', 4)  #98 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #98 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_16[0]  #98 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_16[1]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_4 = True  #98 (line in Coconut source)
                if _coconut_match_check_4:  #98 (line in Coconut source)
                    p = _coconut_match_set_name_p  #98 (line in Coconut source)
                    k = _coconut_match_set_name_k  #98 (line in Coconut source)

                    return [p**(k - 1) * (p - 1),]  #98 (line in Coconut source)

            if not _coconut_match_check_4:  #99 (line in Coconut source)
                if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _TwoPower):  #99 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _TwoPower and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _TwoPower, '_TwoPower', 3)  #99 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #99 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_18[0]  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_4 = True  #99 (line in Coconut source)
                if _coconut_match_check_4:  #99 (line in Coconut source)
                    k = _coconut_match_set_name_k  #99 (line in Coconut source)

                    return [2, 2**(k - 2)]  #99 (line in Coconut source)

            if not _coconut_match_check_4:  #100 (line in Coconut source)
                if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Two):  #100 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Two and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, _Two, '_Two', 0)  #100 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_4 = True  #100 (line in Coconut source)
                if _coconut_match_check_4:  #100 (line in Coconut source)

                    return []  #100 (line in Coconut source)


            if _coconut_match_check_4 is False:  #95 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def orders', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




    if TYPE_CHECKING:  #102 (line in Coconut source)
        @property  #102 (line in Coconut source)
        def roots(self: _Factor) -> _coconut.typing.Sequence[RootOfUnity]:  # pyright: ignore[reportGeneralTypeIssues]  #102 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #102 (line in Coconut source)
                if _coconut.isinstance(self, _OddPrime) or _coconut.isinstance(self, _TwoPower) or _coconut.isinstance(self, _Two):  #102 (line in Coconut source)
                    pass  #102 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #102 (line in Coconut source)
            if _coconut.isinstance(self, _OddPrime):  #105 (line in Coconut source)
                _coconut_case_x_1 = self.value  #105 (line in Coconut source)
                return [_coconut_case_x_1,]  #105 (line in Coconut source)
            if _coconut.isinstance(self, _TwoPower):  #106 (line in Coconut source)
                _coconut_case_x_2 = self.first  #106 (line in Coconut source)
                y = self.second  #106 (line in Coconut source)
                return [_coconut_case_x_2, y]  #106 (line in Coconut source)
            if _coconut.isinstance(self, _Two):  #107 (line in Coconut source)
                return []  #107 (line in Coconut source)

            raise _coconut.NotImplementedError  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        @property  #102 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[RootOfUnity]'}, classdict=_coconut.locals())  #103 (line in Coconut source)
        def roots(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #103 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
            if not _coconut_match_check_5:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, _OddPrime):  #105 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _OddPrime and _coconut.len(_coconut_match_temp_21) == 4 else _coconut_match_data_fields(_coconut_match_temp_21, _OddPrime, '_OddPrime', 4)  #105 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[3]  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_5 = True  #105 (line in Coconut source)
                if _coconut_match_check_5:  #105 (line in Coconut source)
                    x = _coconut_match_set_name_x  #105 (line in Coconut source)

                    return [x,]  #105 (line in Coconut source)

            if not _coconut_match_check_5:  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _TwoPower):  #106 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _TwoPower and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, _TwoPower, '_TwoPower', 3)  #106 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_24[1]  #106 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_24[2]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_5 = True  #106 (line in Coconut source)
                if _coconut_match_check_5:  #106 (line in Coconut source)
                    x = _coconut_match_set_name_x  #106 (line in Coconut source)
                    y = _coconut_match_set_name_y  #106 (line in Coconut source)

                    return [x, y]  #106 (line in Coconut source)

            if not _coconut_match_check_5:  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, _Two):  #107 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Two and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, _Two, '_Two', 0)  #107 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_5 = True  #107 (line in Coconut source)
                if _coconut_match_check_5:  #107 (line in Coconut source)

                    return []  #107 (line in Coconut source)


            if _coconut_match_check_5 is False:  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def roots', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




    if TYPE_CHECKING:  #109 (line in Coconut source)
        def with_roots(self: _Factor, roots: _coconut.typing.Iterable[RootOfUnity]) -> _Factor:  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)

            if _coconut.isinstance(self, _OddPrime):  #111 (line in Coconut source)
                p = self.prime  #111 (line in Coconut source)
                _coconut_case_k_4 = self.power  #111 (line in Coconut source)
                g = self.generator  #111 (line in Coconut source)
                return _OddPrime(p, _coconut_case_k_4, g, *roots)  #111 (line in Coconut source)
            if _coconut.isinstance(self, _TwoPower):  #112 (line in Coconut source)
                _coconut_case_k_5 = self.power  #112 (line in Coconut source)
                return _TwoPower(_coconut_case_k_5, *roots)  #112 (line in Coconut source)
            two = self  #113 (line in Coconut source)
            return two  #113 (line in Coconut source)

    else:  #109 (line in Coconut source)
        @_coconut_match_params('1 self, roots', {"roots": '_coconut.typing.Iterable[RootOfUnity]', "return": '_Factor'}, classdict=_coconut.locals())  #109 (line in Coconut source)
        def with_roots(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #109 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #109 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #109 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #109 (line in Coconut source)
            if not _coconut_match_check_6:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("roots" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #111 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("roots")  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, _OddPrime):  #111 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _OddPrime and _coconut.len(_coconut_match_temp_27) == 4 else _coconut_match_data_fields(_coconut_match_temp_27, _OddPrime, '_OddPrime', 4)  #111 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_28  #111 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_29[0]  #111 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_29[1]  #111 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_29[2]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_6 = True  #111 (line in Coconut source)
                if _coconut_match_check_6:  #111 (line in Coconut source)
                    p = _coconut_match_set_name_p  #111 (line in Coconut source)
                    k = _coconut_match_set_name_k  #111 (line in Coconut source)
                    g = _coconut_match_set_name_g  #111 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #111 (line in Coconut source)

                    return _OddPrime(p, k, g, *roots)  #111 (line in Coconut source)

            if not _coconut_match_check_6:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("roots" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #112 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("roots")  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, _TwoPower):  #112 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _TwoPower and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, _TwoPower, '_TwoPower', 3)  #112 (line in Coconut source)
                        _coconut_match_set_name_roots = _coconut_match_temp_31  #112 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #112 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_32[0]  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_6 = True  #112 (line in Coconut source)
                if _coconut_match_check_6:  #112 (line in Coconut source)
                    k = _coconut_match_set_name_k  #112 (line in Coconut source)
                    roots = _coconut_match_set_name_roots  #112 (line in Coconut source)

                    return _TwoPower(k, *roots)  #112 (line in Coconut source)

            if not _coconut_match_check_6:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("two" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                    _coconut_match_set_name_two = _coconut_match_args[0]  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_6 = True  #113 (line in Coconut source)
                if _coconut_match_check_6:  #113 (line in Coconut source)
                    two = _coconut_match_set_name_two  #113 (line in Coconut source)

                    return two  #113 (line in Coconut source)


            if _coconut_match_check_6 is False:  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def with_roots', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




    if TYPE_CHECKING:  #115 (line in Coconut source)
        @_coconut_tco  #115 (line in Coconut source)
        def at(self: _Factor, m: int) -> RootOfUnity:  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
            """The value for a number that has an inverse."""  #115 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #115 (line in Coconut source)
                if _coconut.isinstance(self, _OddPrime) or _coconut.isinstance(self, _TwoPower) or _coconut.isinstance(self, _Two):  #115 (line in Coconut source)
                    pass  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #115 (line in Coconut source)
            if _coconut.isinstance(self, _OddPrime):  #118 (line in Coconut source)
                p = self.prime  #118 (line in Coconut source)
                _coconut_case_k_6 = self.power  #118 (line in Coconut source)
                g = self.generator  #118 (line in Coconut source)
                _coconut_case_x_3 = self.value  #118 (line in Coconut source)
                return stimes(  #118 (line in Coconut source)
                    discrete_logarithm(p, _coconut_case_k_6, g, m % p**_coconut_case_k_6), _coconut_case_x_3)  #119 (line in Coconut source)
            if _coconut.isinstance(self, _TwoPower):  #121 (line in Coconut source)
                _coconut_case_k_7 = self.power  #121 (line in Coconut source)
                _coconut_case_x_4 = self.first  #121 (line in Coconut source)
                y = self.second  #121 (line in Coconut source)
                return mappend(  #121 (line in Coconut source)
                    _coconut_case_x_4 if m & 2 else _ONE, stimes(_lambda(_coconut_case_k_7, m), y))  #122 (line in Coconut source)
            if _coconut.isinstance(self, _Two):  #124 (line in Coconut source)
                return _ONE  #124 (line in Coconut source)

            raise _coconut.NotImplementedError  #115 (line in Coconut source)
    else:  #115 (line in Coconut source)
        @_coconut_tco  #115 (line in Coconut source)
        @_coconut_match_params('1 self, m', {"m": 'int', "return": 'RootOfUnity'}, classdict=_coconut.locals())  #115 (line in Coconut source)
        def at(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
            """The value for a number that has an inverse."""  #115 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #115 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #115 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #115 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
            if not _coconut_match_check_7:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #118 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, _OddPrime):  #118 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is _OddPrime and _coconut.len(_coconut_match_temp_33) == 4 else _coconut_match_data_fields(_coconut_match_temp_33, _OddPrime, '_OddPrime', 4)  #118 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_34  #118 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_35[0]  #118 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_35[1]  #118 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_35[2]  #118 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_35[3]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_7 = True  #118 (line in Coconut source)
                if _coconut_match_check_7:  #118 (line in Coconut source)
                    p = _coconut_match_set_name_p  #118 (line in Coconut source)
                    k = _coconut_match_set_name_k  #118 (line in Coconut source)
                    g = _coconut_match_set_name_g  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)
                    m = _coconut_match_set_name_m  #118 (line in Coconut source)

                    return _coconut_tail_call_of(stimes)(  #118 (line in Coconut source)
                        discrete_logarithm(p, k, g, m % p**k), x)  #119 (line in Coconut source)

            if not _coconut_match_check_7:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #121 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #121 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, _TwoPower):  #121 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _TwoPower and _coconut.len(_coconut_match_temp_36) == 3 else _coconut_match_data_fields(_coconut_match_temp_36, _TwoPower, '_TwoPower', 3)  #121 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_37  #121 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #121 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_38[0]  #121 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_38[1]  #121 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_38[2]  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_7 = True  #121 (line in Coconut source)
                if _coconut_match_check_7:  #121 (line in Coconut source)
                    k = _coconut_match_set_name_k  #121 (line in Coconut source)
                    x = _coconut_match_set_name_x  #121 (line in Coconut source)
                    y = _coconut_match_set_name_y  #121 (line in Coconut source)
                    m = _coconut_match_set_name_m  #121 (line in Coconut source)

                    return _coconut_tail_call_of(mappend)(  #121 (line in Coconut source)
                        x if m & 2 else _ONE, stimes(_lambda(k, m), y))  #122 (line in Coconut source)

            if not _coconut_match_check_7:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                if _coconut_match_args_len == 2:  #124 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, _Two):  #124 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Two and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, _Two, '_Two', 0)  #124 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_7 = True  #124 (line in Coconut source)
                if _coconut_match_check_7:  #124 (line in Coconut source)

                    return _ONE  #124 (line in Coconut source)


            if _coconut_match_check_7 is False:  #115 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def at', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




    if TYPE_CHECKING:  #126 (line in Coconut source)
        def table(self: _Factor) -> _coconut.typing.Sequence[OrZero[RootOfUnity]]:  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            """The values for every number less than the modulus."""  #126 (line in Coconut source)

            if _coconut.isinstance(self, _OddPrime):  #129 (line in Coconut source)
                p = self.prime  #129 (line in Coconut source)
                k = self.power  #129 (line in Coconut source)
                g = self.generator  #129 (line in Coconut source)
                x = self.value  #129 (line in Coconut source)
                if TYPE_CHECKING:  #132 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((m * g % p**k, mappend(y, x))) for [m, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #134 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #132 (line in Coconut source)
                    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
                        if TYPE_CHECKING:  #132 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut.unmatched  #132 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut.unmatched  #132 (line in Coconut source)
                            m = _coconut.unmatched  #134 (line in Coconut source)
                            y = _coconut.unmatched  #134 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)
                        if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #132 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #132 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #132 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((m, y))', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_args[0]  #132 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2)):  #132 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((m, y))', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_41[0]  #132 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_41[1]  #132 (line in Coconut source)
                        if _coconut_match_kwargs:  #132 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((m, y))', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)
                        m = _coconut_match_set_name_m  #132 (line in Coconut source)
                        y = _coconut_match_set_name_y  #132 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #132 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((m, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
                        return (m * g % p**k, mappend(y, x))  #134 (line in Coconut source)

                _coconut_where_values_0 = dict(  #132 (line in Coconut source)
                    _coconut_iter_getitem(iterate(  #133 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([((m * g % p**k, mappend(y, x))) for [m, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (1, _ONE)), _coconut.slice(None,  #134 (line in Coconut source)
                    p**(k - 1) * (p - 1))))  #135 (line in Coconut source)
                return [NonZero(_coconut_where_values_0[m]) if m in _coconut_where_values_0 else Zero() for m in range(p**k)]  #130 (line in Coconut source)

            factor = self  #137 (line in Coconut source)
            return [  #137 (line in Coconut source)
                NonZero(factor.at(m)) if m % 2 else Zero() for m in range(factor.modulus)]  #138 (line in Coconut source)


    else:  #126 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[OrZero[RootOfUnity]]'}, classdict=_coconut.locals())  #126 (line in Coconut source)
        def table(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
            """The values for every number less than the modulus."""  #126 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #126 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #126 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if not _coconut_match_check_8:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #129 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, _OddPrime):  #129 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _OddPrime and _coconut.len(_coconut_match_temp_42) == 4 else _coconut_match_data_fields(_coconut_match_temp_42, _OddPrime, '_OddPrime', 4)  #129 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_43[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_43[1]  #129 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_43[2]  #129 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_43[3]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_8 = True  #129 (line in Coconut source)
                if _coconut_match_check_8:  #129 (line in Coconut source)
                    p = _coconut_match_set_name_p  #129 (line in Coconut source)
                    k = _coconut_match_set_name_k  #129 (line in Coconut source)
                    g = _coconut_match_set_name_g  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)

                    if TYPE_CHECKING:  #132 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((m * g % p**k, mappend(y, x))) for [m, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #134 (line in Coconut source)
                    else:  #132 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #132 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
                            if TYPE_CHECKING:  #132 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut.unmatched  #132 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut.unmatched  #132 (line in Coconut source)
                                m = _coconut.unmatched  #134 (line in Coconut source)
                                y = _coconut.unmatched  #134 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)
                            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #132 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #132 (line in Coconut source)
                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #132 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((m, y))', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_args[0]  #132 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2)):  #132 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((m, y))', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_41[0]  #132 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_41[1]  #132 (line in Coconut source)
                            if _coconut_match_kwargs:  #132 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((m, y))', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)
                            m = _coconut_match_set_name_m  #132 (line in Coconut source)
                            y = _coconut_match_set_name_y  #132 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #132 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((m, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)
                            return (m * g % p**k, mappend(y, x))  #134 (line in Coconut source)

                    _coconut_where_values_0 = dict(  #132 (line in Coconut source)
                        _coconut_iter_getitem(iterate(  #133 (line in Coconut source)
                            (((lambda _coconut_lambda_arg_0: ([((m * g % p**k, mappend(y, x))) for [m, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (1, _ONE)), _coconut.slice(None,  #134 (line in Coconut source)
                        p**(k - 1) * (p - 1))))  #135 (line in Coconut source)
                    return [NonZero(_coconut_where_values_0[m]) if m in _coconut_where_values_0 else Zero() for m in range(p**k)]  #130 (line in Coconut source)


            if not _coconut_match_check_8:  #137 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("factor" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("factor")  #137 (line in Coconut source)
                    _coconut_match_set_name_factor = _coconut_match_temp_44  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_8 = True  #137 (line in Coconut source)
                if _coconut_match_check_8:  #137 (line in Coconut source)
                    factor = _coconut_match_set_name_factor  #137 (line in Coconut source)

                    return [NonZero(factor.at(m)) if m % 2 else Zero() for m in range(factor.modulus)]  #138 (line in Coconut source)



            if _coconut_match_check_8 is False:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def table', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Factor = _coconut.class_named(_coconut_py_str('_Factor'))(_coconut_union__Factor)  #79 (line in Coconut source)
class _OddPrime(_coconut_union__Factor, _coconut.NamedTuple("_OddPrime", [("prime", 'int'), ("power", 'int'), ("generator", 'int'), ("value", 'RootOfUnity')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('prime', 'power', 'generator', 'value')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        prime: int  #80 (line in Coconut source)
        power: int  #80 (line in Coconut source)
        generator: int  #80 (line in Coconut source)
        value: RootOfUnity  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prime, power, generator, value,) = _coconut.data_field_getters(4)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prime', 'power', 'generator', 'value'))  #80 (line in Coconut source)

class _TwoPower(_coconut_union__Factor, _coconut.NamedTuple("_TwoPower", [("power", 'int'), ("first", 'RootOfUnity'), ("second", 'RootOfUnity')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('power', 'first', 'second')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        power: int  #82 (line in Coconut source)
        first: RootOfUnity  #82 (line in Coconut source)
        second: RootOfUnity  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (power, first, second,) = _coconut.data_field_getters(3)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('power', 'first', 'second'))  #82 (line in Coconut source)

class _Two(_coconut_union__Factor, _coconut.collections.namedtuple("_Two", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    _Factor: _coconut.typing.TypeAlias = _OddPrime | _TwoPower | _Two  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _coconut_union__Factor.__union_variants__ = (_OddPrime, _TwoPower, _Two)  #79 (line in Coconut source)
    _coconut_union__Factor.__union__ = _coconut_union__Factor  #79 (line in Coconut source)
    _Factor = _coconut_union__Factor  #79 (line in Coconut source)

def _lambda(k: int, m: int) -> int:  #142 (line in Coconut source)
    """The logarithm of m or -m, whichever is 1 by the modulus 4, by the base exp(4)."""  #143 (line in Coconut source)
    _coconut_where_order_0 = 1 << (k - 2)  #145 (line in Coconut source)
    _coconut_where_x_0 = -m % (1 << k) if m & 2 else m % (1 << k)  #146 (line in Coconut source)


    return (pow(_coconut_where_x_0, 2 * _coconut_where_order_0, 1 << (2 * k - 1)) - 1 >> (k + 1)) & (_coconut_where_order_0 - 1)  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lambda)  #142 (line in Coconut source)


def _exp4(k: int) -> int:  #149 (line in Coconut source)
    """exp(4), as a sum of 2-adic numbers, by the modulus 2 ** k."""  #150 (line in Coconut source)
    terms = (over(4, 1)**j / _prod(range(1, j + 1)) for j in range(k))  #151 (line in Coconut source)
    return sum((q.numerator * pow(q.denominator, -1, 1 << k) for q in terms)) % (1 << k)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exp4)  #149 (line in Coconut source)


@memoize()  #155 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
def _generator(p: int, k: int) -> int:  #156 (line in Coconut source)
    """The least one."""  #157 (line in Coconut source)
    return next((g for g in count(2) if generates(p, k, g)))  #158 (line in Coconut source)



if TYPE_CHECKING:  #161 (line in Coconut source)
    def _principal(p: int, k: int) -> _Factor:  #161 (line in Coconut source)
        """The factor of a prime power that's 1 for each number with an inverse."""  #161 (line in Coconut source)

        if p == 2 and k == 1:  #164 (line in Coconut source)
            return _Two()  #164 (line in Coconut source)
        if p == 2:  #165 (line in Coconut source)
            return _TwoPower(k, _ONE, _ONE)  #165 (line in Coconut source)
        return _OddPrime(p, k, _generator(p, k), _ONE)  #166 (line in Coconut source)


else:  #161 (line in Coconut source)
    @_coconut_match_params('0 p, k', {"p": 'int', "k": 'int', "return": '_Factor'})  #161 (line in Coconut source)
    def _principal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
        """The factor of a prime power that's 1 for each number with an inverse."""  #161 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #161 (line in Coconut source)
        if not _coconut_match_check_9:  #164 (line in Coconut source)
            if _coconut_match_args_len == 2:  #164 (line in Coconut source)
                if (_coconut_match_args[0] == 2) and (_coconut_match_args[1] == 1):  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_9 = True  #164 (line in Coconut source)
            if _coconut_match_check_9:  #164 (line in Coconut source)

                return _Two()  #164 (line in Coconut source)

        if not _coconut_match_check_9:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #165 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #165 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_45  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_9 = True  #165 (line in Coconut source)
            if _coconut_match_check_9:  #165 (line in Coconut source)
                k = _coconut_match_set_name_k  #165 (line in Coconut source)

                return _TwoPower(k, _ONE, _ONE)  #165 (line in Coconut source)

        if not _coconut_match_check_9:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #166 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #166 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_46  #166 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_47  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_9 = True  #166 (line in Coconut source)
            if _coconut_match_check_9:  #166 (line in Coconut source)
                p = _coconut_match_set_name_p  #166 (line in Coconut source)
                k = _coconut_match_set_name_k  #166 (line in Coconut source)

                return _OddPrime(p, k, _generator(p, k), _ONE)  #166 (line in Coconut source)



        if _coconut_match_check_9 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _principal', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




@deriving(Ord)  #169 (line in Coconut source)
class DirichletCharacter(_coconut.NamedTuple("DirichletCharacter", [("modulus", 'int'), ("factors", '_coconut.typing.Sequence[_Factor]')])):  #170 (line in Coconut source)
    """
    newtype DirichletCharacter (n :: Nat) = Generated [DirichletFactor]
    -- made by the functions here. As a Monoid, their values are multiplied; they're also an Enum
    --  that's Bounded, in the order of their characterNumber.
    """  #175 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('modulus', 'factors')  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        modulus: int  #170 (line in Coconut source)
        factors: _coconut.typing.Sequence[_Factor]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modulus, factors,) = _coconut.data_field_getters(2)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

    @_coconut_tco  #176 (line in Coconut source)
    def __call__(self, m: _coconut.typing.Union[int, Mod]) -> OrZero[RootOfUnity]:  #176 (line in Coconut source)
        return _coconut_tail_call_of(evalGeneral)(self, m)  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def _each(self, func: _coconut.typing.Callable[[_Factor, int], _Factor]) -> DirichletCharacter:  #178 (line in Coconut source)
        return _coconut_tail_call_of(DirichletCharacter)(  #179 (line in Coconut source)
            self.modulus, [func(x, i) for i, x in enumerate(self.factors)])  #180 (line in Coconut source)


    @_coconut_tco  #183 (line in Coconut source)
    def __mappend__(self, other: DirichletCharacter) -> DirichletCharacter:  #183 (line in Coconut source)
        if self.modulus != other.modulus:  #184 (line in Coconut source)
            return _coconut_tail_call_of(error)("mappend{DirichletCharacter}: different moduli")  #185 (line in Coconut source)
        return _coconut_tail_call_of(self._each)(  #186 (line in Coconut source)
            lambda x, i: x.with_roots(map(mappend, x.roots, other.factors[i].roots)))  #187 (line in Coconut source)


    @_coconut_tco  #190 (line in Coconut source)
    def __stimes__(self, n: int) -> DirichletCharacter:  #190 (line in Coconut source)
        return _coconut_tail_call_of(self._each)(  #190 (line in Coconut source)
            lambda x, _: x.with_roots(map(_coconut_partial(stimes, n), x.roots)))  #191 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def __mempty__(self) -> DirichletCharacter:  #194 (line in Coconut source)
        return _coconut_tail_call_of(principalChar)(self.modulus)  #194 (line in Coconut source)


    @_coconut_tco  #196 (line in Coconut source)
    def __minBound__(self) -> DirichletCharacter:  #196 (line in Coconut source)
        return _coconut_tail_call_of(principalChar)(self.modulus)  #196 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def __maxBound__(self) -> DirichletCharacter:  #198 (line in Coconut source)
        return _coconut_tail_call_of(self._number)(-1)  #198 (line in Coconut source)


    @_coconut_tco  #200 (line in Coconut source)
    def __fromEnum__(self) -> int:  #200 (line in Coconut source)
        return _coconut_tail_call_of(characterNumber)(self)  #200 (line in Coconut source)


    @_coconut_tco  #202 (line in Coconut source)
    def __succ__(self) -> DirichletCharacter:  #202 (line in Coconut source)
        return _coconut_tail_call_of(self._number)(characterNumber(self) + 1)  #202 (line in Coconut source)


    @_coconut_tco  #204 (line in Coconut source)
    def __pred__(self) -> DirichletCharacter:  #204 (line in Coconut source)
        return _coconut_tail_call_of(self._number)(characterNumber(self) - 1)  #204 (line in Coconut source)


    def __enumFrom__(self) -> _coconut.typing.Iterable[DirichletCharacter]:  #206 (line in Coconut source)
        return ((map)(self._number,  #210 (line in Coconut source)
            (count)(  #209 (line in Coconut source)
            (characterNumber)(self))))  #208 (line in Coconut source)


    def __enumFromThen__(self, second: DirichletCharacter) -> _coconut.typing.Iterable[DirichletCharacter]:  #213 (line in Coconut source)
        start = characterNumber(self)  #214 (line in Coconut source)
        return map(self._number, count(start, characterNumber(second) - start))  #215 (line in Coconut source)


    def __enumFromTo__(self, last: DirichletCharacter) -> _coconut.typing.Iterable[DirichletCharacter]:  #217 (line in Coconut source)
        return map(self._number, range(characterNumber(self), characterNumber(last) + 1))  #218 (line in Coconut source)


    def __enumFromThenTo__(  #220 (line in Coconut source)
        self,  #221 (line in Coconut source)
        second: DirichletCharacter,  #222 (line in Coconut source)
        last: DirichletCharacter) -> _coconut.typing.Iterable[DirichletCharacter]:  #223 (line in Coconut source)
        start = characterNumber(self)  #225 (line in Coconut source)
        step = characterNumber(second) - start  #226 (line in Coconut source)
        return map(  #227 (line in Coconut source)
            self._number,  #228 (line in Coconut source)
            range(start, characterNumber(last) + (1 if step > 0 else -1), step))  #229 (line in Coconut source)


    @_coconut_tco  #232 (line in Coconut source)
    def _number(self, index: int) -> DirichletCharacter:  #232 (line in Coconut source)
        """
        Another by the same modulus. Its index is a number whose digits, from the last factor's
        first, say which root each value is.
        """  #236 (line in Coconut source)

        def digits(state: (_coconut.typing.Tuple[int, _coconut.typing.Sequence[_Factor]]), factor: _Factor) -> (_coconut.typing.Tuple[int, _coconut.typing.Sequence[_Factor]]):  #238 (line in Coconut source)
            def digit(found: (_coconut.typing.Tuple[int, _coconut.typing.Sequence[RootOfUnity]]), order: int) -> (_coconut.typing.Tuple[int, _coconut.typing.Sequence[RootOfUnity]]):  #239 (line in Coconut source)
                left, roots = found  #240 (line in Coconut source)
                return (left // order, [*roots, toRootOfUnity(over(left % order, order))])  #241 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(digit, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "RootOfUnity": lambda: RootOfUnity})  #239 (line in Coconut source)


            rest, roots = reduce(digit, factor.orders, (state[0], []))  #243 (line in Coconut source)
            return rest, [*state[1], factor.with_roots(roots)]  #244 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(digits, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "_Factor": lambda: _Factor})  #238 (line in Coconut source)


        count_ = _prod((n for x in self.factors for n in x.orders))  #246 (line in Coconut source)
        return _coconut_tail_call_of(DirichletCharacter)(  #247 (line in Coconut source)
            self.modulus, reduce(digits, self.factors, (index % count_, []))[1])  #248 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modulus', 'factors'))  #247 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def principalChar(n: int) -> DirichletCharacter:  #252 (line in Coconut source)
    """
    principalChar :: KnownNat n => DirichletCharacter n
    -- the one by the modulus n that's 1 for every number without a factor in common with it
    """  #256 (line in Coconut source)
    if n < 1:  #257 (line in Coconut source)
        return _coconut_tail_call_of(error)("DirichletCharacter: the modulus must be positive")  #258 (line in Coconut source)
    return _coconut_tail_call_of(DirichletCharacter)(n, list(starmap(_principal, factor_int(n))))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(principalChar)  #252 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def indexToChar(n: int, index: int) -> DirichletCharacter:  #262 (line in Coconut source)
    """
    indexToChar :: KnownNat n => Natural -> DirichletCharacter n
    -- one of the totient(n) characters by the modulus n, by its characterNumber; the principal
    --  character's is 0
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(principalChar(n)._number)(index)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexToChar)  #262 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def indicesToChars(n: int, indices: _coconut_typevar_F_0) -> _coconut_typevar_F_0:  #271 (line in Coconut source)
    """
    indicesToChars :: (KnownNat n, Functor f) => f Natural -> f (DirichletCharacter n)
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(principalChar(n)._number, indices)  # type: ignore  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indicesToChars)  #271 (line in Coconut source)


def allChars(n: int) -> _coconut.typing.Sequence[DirichletCharacter]:  #278 (line in Coconut source)
    """
    allChars :: KnownNat n => [DirichletCharacter n]
    -- every character by the modulus n
    """  #282 (line in Coconut source)
    first = principalChar(n)  #283 (line in Coconut source)
    count_ = _prod((k for x in first.factors for k in x.orders))  #284 (line in Coconut source)
    return [*map(first._number, range(count_)),]  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allChars)  #278 (line in Coconut source)


def characterNumber(chi: DirichletCharacter) -> int:  #288 (line in Coconut source)
    """
    characterNumber :: DirichletCharacter n -> Integer
    """  #291 (line in Coconut source)
    digits = [  #292 (line in Coconut source)
        (order, int(root.fromRootOfUnity * order))  #293 (line in Coconut source)
        for x in chi.factors  #294 (line in Coconut source)
        for order, root in zip(x.orders, x.roots)]  #295 (line in Coconut source)
    return reduce(lambda total, digit: total * digit[0] + digit[1], reversed(digits), 0)  #297 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(characterNumber)  #288 (line in Coconut source)


def eval(chi: DirichletCharacter, m: _coconut.typing.Union[int, Mod, MultMod]) -> RootOfUnity:  #303 (line in Coconut source)
    """
    eval :: DirichletCharacter n -> MultMod n -> RootOfUnity
    -- for a number that has an inverse
    """  #307 (line in Coconut source)
    _coconut_where_n_0 = _number_of(m)  #309 (line in Coconut source)


    return reduce(mappend, (x.at(_coconut_where_n_0) for x in chi.factors), _ONE)  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #303 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    def _number_of(m: _coconut.typing.Union[int, Mod, MultMod]) -> int:  #312 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(MultMod, _coconut.typing.cast(MultMod, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #314 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #314 (line in Coconut source)
            _coconut_case_m_0 = m  #314 (line in Coconut source)
            return _coconut_case_m_0.multElement.unMod  #314 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Mod, _coconut.typing.cast(Mod, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #315 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #315 (line in Coconut source)
            _coconut_case_m_1 = m  #315 (line in Coconut source)
            return _coconut_case_m_1.unMod  #315 (line in Coconut source)
        if _coconut.isinstance(m, int):  #316 (line in Coconut source)
            n = m  #316 (line in Coconut source)
            return n  #316 (line in Coconut source)


        raise _coconut.NotImplementedError  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": '_coconut.typing.Union[int, Mod, MultMod]', "return": 'int'})  #312 (line in Coconut source)
    def _number_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #312 (line in Coconut source)
        if not _coconut_match_check_10:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #314 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_48, MultMod):  #314 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_48  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_10 = True  #314 (line in Coconut source)
            if _coconut_match_check_10:  #314 (line in Coconut source)
                m = _coconut_match_set_name_m  #314 (line in Coconut source)

                return m.multElement.unMod  #314 (line in Coconut source)

        if not _coconut_match_check_10:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #315 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, Mod):  #315 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_49  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_10 = True  #315 (line in Coconut source)
            if _coconut_match_check_10:  #315 (line in Coconut source)
                m = _coconut_match_set_name_m  #315 (line in Coconut source)

                return m.unMod  #315 (line in Coconut source)

        if not _coconut_match_check_10:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #316 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_50, int):  #316 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_50  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_10 = True  #316 (line in Coconut source)
            if _coconut_match_check_10:  #316 (line in Coconut source)
                n = _coconut_match_set_name_n  #316 (line in Coconut source)

                return n  #316 (line in Coconut source)



        if _coconut_match_check_10 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number_of', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)




def evalGeneral(chi: DirichletCharacter, m: _coconut.typing.Union[int, Mod]) -> OrZero[RootOfUnity]:  #319 (line in Coconut source)
    """
    evalGeneral :: KnownNat n => DirichletCharacter n -> Mod n -> OrZero RootOfUnity
    -- (or just call it)
    """  #323 (line in Coconut source)
    return NonZero(eval(chi, m)) if _gcd(_number_of(m), chi.modulus) == 1 else Zero()  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalGeneral)  #319 (line in Coconut source)


def evalAll(chi: DirichletCharacter) -> Vector[OrZero[RootOfUnity]]:  #327 (line in Coconut source)
    """
    evalAll :: KnownNat n => DirichletCharacter n -> Vector (OrZero RootOfUnity)
    -- for each number less than the modulus, which is faster than one at a time
    """  #331 (line in Coconut source)
    tables = [x.table() for x in chi.factors]  #332 (line in Coconut source)
    one: OrZero[RootOfUnity] = NonZero(_ONE)  #333 (line in Coconut source)
    return tuple(  #334 (line in Coconut source)
        (reduce(mappend, (t[m % len(t)] for t in tables), one) for m in range(chi.modulus)))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAll)  #327 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def fromTable(n: int, table: _coconut.typing.Sequence[OrZero[RootOfUnity]]) -> Maybe[DirichletCharacter]:  #339 (line in Coconut source)
    """
    fromTable :: KnownNat n => Vector (OrZero RootOfUnity) -> Maybe (DirichletCharacter n)
    -- the character by the modulus n that has these values, if there is one: evalAll backwards
    """  #343 (line in Coconut source)

    def root_at(g: int, m: int) -> OrZero[RootOfUnity]:  #345 (line in Coconut source)
        """The value for a number that's g by the modulus m, and 1 by the rest of n."""  #346 (line in Coconut source)
        _coconut_case_match_to_0 = chinese((g, m), (1, n // m))  #347 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #348 (line in Coconut source)
            x = _coconut.unmatched  #348 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #348 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #348 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_temp_51[0]  #348 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 2):  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_52[0]  #348 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #348 (line in Coconut source)
        if _coconut_case_match_check_0:  #348 (line in Coconut source)
            x = _coconut_match_set_name_x  #348 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #348 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((x, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #348 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #348 (line in Coconut source)
            return table[x % n]  #349 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #350 (line in Coconut source)
            return Zero()  #351 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(root_at, None, lambda: {"int": lambda: int, "OrZero": lambda: OrZero, "RootOfUnity": lambda: RootOfUnity})  #345 (line in Coconut source)


    if TYPE_CHECKING:  #353 (line in Coconut source)
        def generators(factor: _Factor) -> _coconut.typing.Sequence[int]:  #353 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #353 (line in Coconut source)
                if _coconut.isinstance(factor, _OddPrime) or _coconut.isinstance(factor, _TwoPower) or _coconut.isinstance(factor, _Two):  #353 (line in Coconut source)
                    pass  #353 (line in Coconut source)
                else:  #353 (line in Coconut source)
                    _coconut.match_must_be_total(factor)  #353 (line in Coconut source)
            if _coconut.isinstance(factor, _OddPrime):  #355 (line in Coconut source)
                g = factor.generator  #355 (line in Coconut source)
                return [g,]  #355 (line in Coconut source)
            if _coconut.isinstance(factor, _TwoPower):  #356 (line in Coconut source)
                k = factor.power  #356 (line in Coconut source)
                return [-1, _exp4(k)]  #356 (line in Coconut source)
            if _coconut.isinstance(factor, _Two):  #357 (line in Coconut source)
                return []  #357 (line in Coconut source)

            raise _coconut.NotImplementedError  #353 (line in Coconut source)
    else:  #353 (line in Coconut source)
        @_coconut_match_params('1 factor', {"factor": '_Factor', "return": '_coconut.typing.Sequence[int]'}, closure={"_Factor": lambda: _Factor, "_coconut": lambda: _coconut, "int": lambda: int})  #353 (line in Coconut source)
        def generators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)

            _coconut_match_check_11 = False  # type: _coconut.bool  #353 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
            if not _coconut_match_check_11:  #355 (line in Coconut source)
                if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #355 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, _OddPrime):  #355 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is _OddPrime and _coconut.len(_coconut_match_temp_53) == 4 else _coconut_match_data_fields(_coconut_match_temp_53, _OddPrime, '_OddPrime', 4)  #355 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #355 (line in Coconut source)
                            _coconut_match_set_name_g = _coconut_match_temp_54[2]  #355 (line in Coconut source)
                            if not _coconut_match_kwargs:  #355 (line in Coconut source)
                                _coconut_match_check_11 = True  #355 (line in Coconut source)
                if _coconut_match_check_11:  #355 (line in Coconut source)
                    g = _coconut_match_set_name_g  #355 (line in Coconut source)

                    return [g,]  #355 (line in Coconut source)

            if not _coconut_match_check_11:  #356 (line in Coconut source)
                if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #356 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, _TwoPower):  #356 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is _TwoPower and _coconut.len(_coconut_match_temp_55) == 3 else _coconut_match_data_fields(_coconut_match_temp_55, _TwoPower, '_TwoPower', 3)  #356 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #356 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_56[0]  #356 (line in Coconut source)
                            if not _coconut_match_kwargs:  #356 (line in Coconut source)
                                _coconut_match_check_11 = True  #356 (line in Coconut source)
                if _coconut_match_check_11:  #356 (line in Coconut source)
                    k = _coconut_match_set_name_k  #356 (line in Coconut source)

                    return [-1, _exp4(k)]  #356 (line in Coconut source)

            if not _coconut_match_check_11:  #357 (line in Coconut source)
                if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #357 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, _Two):  #357 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Two and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, _Two, '_Two', 0)  #357 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #357 (line in Coconut source)
                            if not _coconut_match_kwargs:  #357 (line in Coconut source)
                                _coconut_match_check_11 = True  #357 (line in Coconut source)
                if _coconut_match_check_11:  #357 (line in Coconut source)

                    return []  #357 (line in Coconut source)


            if _coconut_match_check_11 is False:  #353 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def generators', _coconut_match_args, _coconut_match_kwargs)  #353 (line in Coconut source)




    if len(table) != n:  #359 (line in Coconut source)
        return nothing  #360 (line in Coconut source)
    first = principalChar(n)  #361 (line in Coconut source)
    found = [[root_at(g, x.modulus) for g in generators(x)] for x in first.factors]  #362 (line in Coconut source)
    if any(((_coconut.isinstance)(r, Zero) for roots in found for r in roots)):  #363 (line in Coconut source)
        return nothing  #364 (line in Coconut source)
    chi = first._each(lambda x, i: x.with_roots((r.value for r in found[i])))  # type: ignore  #365 (line in Coconut source)
    fits = all(  #366 (line in Coconut source)
        (0 == r.fromRootOfUnity * order % 1  #367 (line in Coconut source)
        for x in chi.factors  #368 (line in Coconut source)
        for r, order in zip(x.roots, x.orders)))  #369 (line in Coconut source)
    if fits and evalAll(chi) == tuple(table):  #371 (line in Coconut source)
        return _coconut_tail_call_of(Just)(chi)  #371 (line in Coconut source)
    return nothing  #371 (line in Coconut source)


# Kinds of characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromTable)  #339 (line in Coconut source)


def isPrincipal(chi: DirichletCharacter) -> bool:  #377 (line in Coconut source)
    """
    isPrincipal :: DirichletCharacter n -> Bool
    """  #380 (line in Coconut source)
    return all((root == _ONE for x in chi.factors for root in x.roots))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrincipal)  #377 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def orderChar(chi: DirichletCharacter) -> int:  #384 (line in Coconut source)
    """
    orderChar :: DirichletCharacter n -> Integer
    -- the least power of it that's the principal character
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(_lcm)(*(root.fromRootOfUnity.denominator for x in chi.factors for root in x.roots))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderChar)  #384 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def induced(n: int, chi: DirichletCharacter) -> Maybe[DirichletCharacter]:  #392 (line in Coconut source)
    """
    induced :: (KnownNat d, KnownNat n) => DirichletCharacter d -> Maybe (DirichletCharacter n)
    -- the character by the modulus n, a multiple of chi's, that has the same values wherever it
    --  isn't zero
    """  #397 (line in Coconut source)
    old = {_prime_of(x): x for x in chi.factors}  #398 (line in Coconut source)

    @_coconut_tco  #400 (line in Coconut source)
    def extend(factor: _Factor, _: int) -> _Factor:  #400 (line in Coconut source)
        _coconut_case_match_to_1 = old.get(_prime_of(factor))  #401 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #402 (line in Coconut source)
        if _coconut_case_match_to_1 is None:  #402 (line in Coconut source)
            _coconut_case_match_check_1 = True  #402 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #402 (line in Coconut source)
            return factor  #403 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #404 (line in Coconut source)
            if TYPE_CHECKING:  #404 (line in Coconut source)
                x = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #404 (line in Coconut source)
                assert _coconut_case_match_to_1 is not None  #404 (line in Coconut source)
            x = _coconut_case_match_to_1  #404 (line in Coconut source)
            return _coconut_tail_call_of(_by_values_of)(x, factor)  #405 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(extend, None, lambda: {"_Factor": lambda: _Factor, "int": lambda: int})  #400 (line in Coconut source)


    if n % chi.modulus == 0:  #407 (line in Coconut source)
        return _coconut_tail_call_of(Just)(principalChar(n)._each(extend))  #407 (line in Coconut source)
    return nothing  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(induced)  #392 (line in Coconut source)


if TYPE_CHECKING:  #410 (line in Coconut source)
    def _prime_of(factor: _Factor) -> int:  #410 (line in Coconut source)

        if _coconut.isinstance(factor, _OddPrime):  #412 (line in Coconut source)
            p = factor.prime  #412 (line in Coconut source)
            return p  #412 (line in Coconut source)
        return 2  #413 (line in Coconut source)


else:  #410 (line in Coconut source)
    @_coconut_match_params('1 factor', {"factor": '_Factor', "return": 'int'})  #410 (line in Coconut source)
    def _prime_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #410 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
        if not _coconut_match_check_12:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, _OddPrime):  #412 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is _OddPrime and _coconut.len(_coconut_match_temp_59) == 4 else _coconut_match_data_fields(_coconut_match_temp_59, _OddPrime, '_OddPrime', 4)  #412 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_60[0]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_12 = True  #412 (line in Coconut source)
            if _coconut_match_check_12:  #412 (line in Coconut source)
                p = _coconut_match_set_name_p  #412 (line in Coconut source)

                return p  #412 (line in Coconut source)

        if not _coconut_match_check_12:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1:  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_12 = True  #413 (line in Coconut source)
            if _coconut_match_check_12:  #413 (line in Coconut source)

                return 2  #413 (line in Coconut source)



        if _coconut_match_check_12 is False:  #410 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prime_of', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)




if TYPE_CHECKING:  #416 (line in Coconut source)
    def _by_values_of(old: _Factor, new: _Factor) -> _Factor:  #416 (line in Coconut source)
        """A factor for another power of the same prime, with the first one's values."""  #416 (line in Coconut source)

        if _coconut.isinstance(old, _OddPrime) and _coconut.isinstance(new, _OddPrime) and _coconut.bool():  #419 (line in Coconut source)
            _coconut_case_g_0 = old.generator  #419 (line in Coconut source)
            _coconut_case_x_5 = old.value  #419 (line in Coconut source)
            _coconut_case_p_0 = new.prime  #419 (line in Coconut source)
            _coconut_case_k_8 = new.power  #419 (line in Coconut source)
            return _OddPrime(_coconut_case_p_0, _coconut_case_k_8, _coconut_case_g_0, _coconut_case_x_5)  #419 (line in Coconut source)
        if _coconut.isinstance(new, _OddPrime):  #420 (line in Coconut source)
            _coconut_case_p_1 = new.prime  #420 (line in Coconut source)
            _coconut_case_k_9 = new.power  #420 (line in Coconut source)
            _coconut_case_g_1 = new.generator  #420 (line in Coconut source)
            return _OddPrime(_coconut_case_p_1, _coconut_case_k_9, _coconut_case_g_1, old.at(_coconut_case_g_1))  #420 (line in Coconut source)
        if _coconut.isinstance(old, _TwoPower) and _coconut.isinstance(new, _TwoPower):  #421 (line in Coconut source)
            _coconut_case_x_6 = old.first  #421 (line in Coconut source)
            y = old.second  #421 (line in Coconut source)
            _coconut_case_k_10 = new.power  #421 (line in Coconut source)
            return _TwoPower(_coconut_case_k_10, _coconut_case_x_6, y)  #421 (line in Coconut source)
        return new  #422 (line in Coconut source)


else:  #416 (line in Coconut source)
    @_coconut_match_params('0 old, new', {"old": '_Factor', "new": '_Factor', "return": '_Factor'})  #416 (line in Coconut source)
    def _by_values_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)
        """A factor for another power of the same prime, with the first one's values."""  #416 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        if not _coconut_match_check_13:  #419 (line in Coconut source)
            if _coconut_match_args_len == 2:  #419 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #419 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #419 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_61, _OddPrime)) and (_coconut.isinstance(_coconut_match_temp_62, _OddPrime)):  #419 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is _OddPrime and _coconut.len(_coconut_match_temp_61) == 4 else _coconut_match_data_fields(_coconut_match_temp_61, _OddPrime, '_OddPrime', 4)  #419 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _OddPrime and _coconut.len(_coconut_match_temp_62) == 4 else _coconut_match_data_fields(_coconut_match_temp_62, _OddPrime, '_OddPrime', 4)  #419 (line in Coconut source)
                    if (_coconut_match_temp_63 is not None) and (_coconut_match_temp_64 is not None):  #419 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_63[2]  #419 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_63[3]  #419 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_64[0]  #419 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_64[1]  #419 (line in Coconut source)
                        g = _coconut_match_set_name_g  #419 (line in Coconut source)
                        if _coconut_match_temp_64[2] == g:  #419 (line in Coconut source)
                            if not _coconut_match_kwargs:  #419 (line in Coconut source)
                                _coconut_match_check_13 = True  #419 (line in Coconut source)
            if _coconut_match_check_13:  #419 (line in Coconut source)
                g = _coconut_match_set_name_g  #419 (line in Coconut source)
                x = _coconut_match_set_name_x  #419 (line in Coconut source)
                p = _coconut_match_set_name_p  #419 (line in Coconut source)
                k = _coconut_match_set_name_k  #419 (line in Coconut source)

                return _OddPrime(p, k, g, x)  #419 (line in Coconut source)

        if not _coconut_match_check_13:  #420 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #420 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[0]  #420 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #420 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, _OddPrime):  #420 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is _OddPrime and _coconut.len(_coconut_match_temp_65) == 4 else _coconut_match_data_fields(_coconut_match_temp_65, _OddPrime, '_OddPrime', 4)  #420 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #420 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_66[0]  #420 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_66[1]  #420 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_66[2]  #420 (line in Coconut source)
                        if not _coconut_match_kwargs:  #420 (line in Coconut source)
                            _coconut_match_check_13 = True  #420 (line in Coconut source)
            if _coconut_match_check_13:  #420 (line in Coconut source)
                old = _coconut_match_set_name_old  #420 (line in Coconut source)
                p = _coconut_match_set_name_p  #420 (line in Coconut source)
                k = _coconut_match_set_name_k  #420 (line in Coconut source)
                g = _coconut_match_set_name_g  #420 (line in Coconut source)

                return _OddPrime(p, k, g, old.at(g))  #420 (line in Coconut source)

        if not _coconut_match_check_13:  #421 (line in Coconut source)
            if _coconut_match_args_len == 2:  #421 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #421 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #421 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_67, _TwoPower)) and (_coconut.isinstance(_coconut_match_temp_68, _TwoPower)):  #421 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is _TwoPower and _coconut.len(_coconut_match_temp_67) == 3 else _coconut_match_data_fields(_coconut_match_temp_67, _TwoPower, '_TwoPower', 3)  #421 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is _TwoPower and _coconut.len(_coconut_match_temp_68) == 3 else _coconut_match_data_fields(_coconut_match_temp_68, _TwoPower, '_TwoPower', 3)  #421 (line in Coconut source)
                    if (_coconut_match_temp_69 is not None) and (_coconut_match_temp_70 is not None):  #421 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_69[1]  #421 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_69[2]  #421 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_70[0]  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_13 = True  #421 (line in Coconut source)
            if _coconut_match_check_13:  #421 (line in Coconut source)
                x = _coconut_match_set_name_x  #421 (line in Coconut source)
                y = _coconut_match_set_name_y  #421 (line in Coconut source)
                k = _coconut_match_set_name_k  #421 (line in Coconut source)

                return _TwoPower(k, x, y)  #421 (line in Coconut source)

        if not _coconut_match_check_13:  #422 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("new" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("new")  #422 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_71  #422 (line in Coconut source)
                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                    _coconut_match_check_13 = True  #422 (line in Coconut source)
            if _coconut_match_check_13:  #422 (line in Coconut source)
                new = _coconut_match_set_name_new  #422 (line in Coconut source)

                return new  #422 (line in Coconut source)



        if _coconut_match_check_13 is False:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_values_of', _coconut_match_args, _coconut_match_kwargs)  #416 (line in Coconut source)




class RealCharacter(_coconut.NamedTuple("RealCharacter", [("getRealChar", 'DirichletCharacter')])):  #425 (line in Coconut source)
    """
    newtype RealCharacter n = RealChar { getRealChar :: DirichletCharacter n }
    -- one whose values are only 0, 1, and -1
    """  #429 (line in Coconut source)


    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ('getRealChar',)  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        getRealChar: DirichletCharacter  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getRealChar,) = _coconut.data_field_getters(1)  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getRealChar',))  #425 (line in Coconut source)

@_coconut_tco  #432 (line in Coconut source)
def isRealCharacter(chi: DirichletCharacter) -> Maybe[RealCharacter]:  #432 (line in Coconut source)
    """
    isRealCharacter :: DirichletCharacter n -> Maybe (RealCharacter n)
    """  #435 (line in Coconut source)
    if orderChar(chi) <= 2:  #436 (line in Coconut source)
        return _coconut_tail_call_of(Just)(RealCharacter(chi))  #436 (line in Coconut source)
    return nothing  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRealCharacter)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def toRealFunction(chi: RealCharacter, m: _coconut.typing.Union[int, Mod]) -> int:  #439 (line in Coconut source)
    """
    toRealFunction :: KnownNat n => RealCharacter n -> Mod n -> Int
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(orZeroToNum)(  #443 (line in Coconut source)
        lambda root: 1 if root == _ONE else -1, evalGeneral(chi.getRealChar, m))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRealFunction)  #439 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def jacobiCharacter(n: int) -> Maybe[RealCharacter]:  #448 (line in Coconut source)
    """
    jacobiCharacter :: KnownNat n => Maybe (RealCharacter n)
    -- the Jacobi symbol by the modulus n, if it's odd
    """  #452 (line in Coconut source)
    if n % 2:  # type: ignore  #453 (line in Coconut source)
        return _coconut_tail_call_of(Just)(RealCharacter(principalChar(n)._each(lambda x, _: x.with_roots([toRootOfUnity(over(x.power, 2)),]))))  # type: ignore  #453 (line in Coconut source)
    return nothing  # type: ignore  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobiCharacter)  #448 (line in Coconut source)


class PrimitiveCharacter(_coconut.NamedTuple("PrimitiveCharacter", [("getPrimitiveChar", 'DirichletCharacter')])):  #462 (line in Coconut source)
    """
    newtype PrimitiveCharacter n = PrimitiveCharacter { getPrimitiveChar :: DirichletCharacter n }
    -- one that no character by a smaller modulus agrees with
    """  #466 (line in Coconut source)


    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ('getPrimitiveChar',)  #462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #462 (line in Coconut source)
    def __eq__(self, other):  #462 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #462 (line in Coconut source)
    def __hash__(self):  #462 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #462 (line in Coconut source)
    if not TYPE_CHECKING:  #462 (line in Coconut source)
        getPrimitiveChar: DirichletCharacter  #462 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #462 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #462 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #462 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #462 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #462 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPrimitiveChar,) = _coconut.data_field_getters(1)  #462 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #462 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPrimitiveChar',))  #462 (line in Coconut source)

if TYPE_CHECKING:  #469 (line in Coconut source)
    def _primitive_power(factor: _Factor) -> int:  #469 (line in Coconut source)
        """The least power of the prime for which there's a character that this one agrees with."""  #469 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #469 (line in Coconut source)
            if _coconut.isinstance(factor, _Two) or _coconut.isinstance(factor, _OddPrime) or _coconut.isinstance(factor, _TwoPower):  #469 (line in Coconut source)
                pass  #469 (line in Coconut source)
            else:  #469 (line in Coconut source)
                _coconut.match_must_be_total(factor)  #469 (line in Coconut source)
        if _coconut.isinstance(factor, _Two):  #472 (line in Coconut source)
            return 0  #472 (line in Coconut source)
        if _coconut.isinstance(factor, _OddPrime):  #473 (line in Coconut source)
            p = factor.prime  #473 (line in Coconut source)
            _coconut_case_k_11 = factor.power  #473 (line in Coconut source)
            _coconut_case_x_7 = factor.value  #473 (line in Coconut source)
            return 0 if _coconut_case_x_7 == _ONE else next(  #473 (line in Coconut source)
                (j for j in range(1, _coconut_case_k_11 + 1) if stimes(p**(j - 1) * (p - 1), _coconut_case_x_7) == _ONE))  #474 (line in Coconut source)
        if _coconut.isinstance(factor, _TwoPower):  #476 (line in Coconut source)
            _coconut_case_k_12 = factor.power  #476 (line in Coconut source)
            _coconut_case_x_8 = factor.first  #476 (line in Coconut source)
            y = factor.second  #476 (line in Coconut source)
            return 0 if _coconut_case_x_8 == y == _ONE else next(  #476 (line in Coconut source)
                (j for j in range(2, _coconut_case_k_12 + 1) if stimes(2**(j - 2), y) == _ONE))  #477 (line in Coconut source)


        raise _coconut.NotImplementedError  #469 (line in Coconut source)
else:  #469 (line in Coconut source)
    @_coconut_match_params('1 factor', {"factor": '_Factor', "return": 'int'})  #469 (line in Coconut source)
    def _primitive_power(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #469 (line in Coconut source)
        """The least power of the prime for which there's a character that this one agrees with."""  #469 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #469 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #469 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #469 (line in Coconut source)
        if not _coconut_match_check_14:  #472 (line in Coconut source)
            if _coconut_match_args_len == 1:  #472 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, _Two):  #472 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is _Two and _coconut.len(_coconut_match_temp_72) == 0 else _coconut_match_data_fields(_coconut_match_temp_72, _Two, '_Two', 0)  #472 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #472 (line in Coconut source)
                        if not _coconut_match_kwargs:  #472 (line in Coconut source)
                            _coconut_match_check_14 = True  #472 (line in Coconut source)
            if _coconut_match_check_14:  #472 (line in Coconut source)

                return 0  #472 (line in Coconut source)

        if not _coconut_match_check_14:  #473 (line in Coconut source)
            if _coconut_match_args_len == 1:  #473 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #473 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, _OddPrime):  #473 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is _OddPrime and _coconut.len(_coconut_match_temp_74) == 4 else _coconut_match_data_fields(_coconut_match_temp_74, _OddPrime, '_OddPrime', 4)  #473 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #473 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_75[0]  #473 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_75[1]  #473 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_75[3]  #473 (line in Coconut source)
                        if not _coconut_match_kwargs:  #473 (line in Coconut source)
                            _coconut_match_check_14 = True  #473 (line in Coconut source)
            if _coconut_match_check_14:  #473 (line in Coconut source)
                p = _coconut_match_set_name_p  #473 (line in Coconut source)
                k = _coconut_match_set_name_k  #473 (line in Coconut source)
                x = _coconut_match_set_name_x  #473 (line in Coconut source)

                return 0 if x == _ONE else next(  #473 (line in Coconut source)
                    (j for j in range(1, k + 1) if stimes(p**(j - 1) * (p - 1), x) == _ONE))  #474 (line in Coconut source)

        if not _coconut_match_check_14:  #476 (line in Coconut source)
            if _coconut_match_args_len == 1:  #476 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, _TwoPower):  #476 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is _TwoPower and _coconut.len(_coconut_match_temp_76) == 3 else _coconut_match_data_fields(_coconut_match_temp_76, _TwoPower, '_TwoPower', 3)  #476 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #476 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_77[0]  #476 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_77[1]  #476 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_77[2]  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_14 = True  #476 (line in Coconut source)
            if _coconut_match_check_14:  #476 (line in Coconut source)
                k = _coconut_match_set_name_k  #476 (line in Coconut source)
                x = _coconut_match_set_name_x  #476 (line in Coconut source)
                y = _coconut_match_set_name_y  #476 (line in Coconut source)

                return 0 if x == y == _ONE else next(  #476 (line in Coconut source)
                    (j for j in range(2, k + 1) if stimes(2**(j - 2), y) == _ONE))  #477 (line in Coconut source)



        if _coconut_match_check_14 is False:  #469 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _primitive_power', _coconut_match_args, _coconut_match_kwargs)  #469 (line in Coconut source)




@_coconut_tco  #481 (line in Coconut source)
def isPrimitive(chi: DirichletCharacter) -> Maybe[PrimitiveCharacter]:  #481 (line in Coconut source)
    """
    isPrimitive :: DirichletCharacter n -> Maybe (PrimitiveCharacter n)
    """  #484 (line in Coconut source)
    if (all((_prime_of(x)**_primitive_power(x) == x.modulus for x in chi.factors))):  #486 (line in Coconut source)
        return _coconut_tail_call_of(Just)(PrimitiveCharacter(chi))  #485 (line in Coconut source)
    return nothing  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrimitive)  #481 (line in Coconut source)


def makePrimitive(chi: DirichletCharacter) -> PrimitiveCharacter:  #490 (line in Coconut source)
    """
    makePrimitive :: DirichletCharacter n -> WithNat PrimitiveCharacter
    -- the one by the smallest modulus that chi is induced by
    """  #494 (line in Coconut source)
    factors = [  #495 (line in Coconut source)
        _by_values_of(x, _principal(_prime_of(x), k))  #496 (line in Coconut source)
        for x in chi.factors  #497 (line in Coconut source)
        for k in [_primitive_power(x),]  #498 (line in Coconut source)
        if k]  #499 (line in Coconut source)
    return PrimitiveCharacter(DirichletCharacter(_prod((x.modulus for x in factors)), factors))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePrimitive)  #490 (line in Coconut source)


def validChar(chi: DirichletCharacter) -> bool:  #504 (line in Coconut source)
    """
    validChar :: KnownNat n => DirichletCharacter n -> Bool
    -- whether it really is a character: for tests
    """  #508 (line in Coconut source)
    principal = principalChar(chi.modulus)  #509 (line in Coconut source)
    return chi._each(lambda x, i: principal.factors[i].with_roots(x.roots)) == chi and all(  #510 (line in Coconut source)
        (stimes(order, root) == _ONE  #511 (line in Coconut source)
        for x in chi.factors  #512 (line in Coconut source)
        for order, root in zip(x.orders, x.roots)))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validChar)  #504 (line in Coconut source)


__all__ = [  #517 (line in Coconut source)
    "RootOfUnity",  #518 (line in Coconut source)
    "toRootOfUnity",  #519 (line in Coconut source)
    "toComplex",  #520 (line in Coconut source)
    "OrZero",  #521 (line in Coconut source)
    "Zero",  #522 (line in Coconut source)
    "NonZero",  #523 (line in Coconut source)
    "orZeroToNum",  #524 (line in Coconut source)
    "DirichletCharacter",  #525 (line in Coconut source)
    "principalChar",  #526 (line in Coconut source)
    "indexToChar",  #527 (line in Coconut source)
    "indicesToChars",  #528 (line in Coconut source)
    "allChars",  #529 (line in Coconut source)
    "characterNumber",  #530 (line in Coconut source)
    "eval",  #531 (line in Coconut source)
    "evalGeneral",  #532 (line in Coconut source)
    "evalAll",  #533 (line in Coconut source)
    "fromTable",  #534 (line in Coconut source)
    "isPrincipal",  #535 (line in Coconut source)
    "orderChar",  #536 (line in Coconut source)
    "induced",  #537 (line in Coconut source)
    "RealCharacter",  #538 (line in Coconut source)
    "isRealCharacter",  #539 (line in Coconut source)
    "toRealFunction",  #540 (line in Coconut source)
    "jacobiCharacter",  #541 (line in Coconut source)
    "PrimitiveCharacter",  #542 (line in Coconut source)
    "isPrimitive",  #543 (line in Coconut source)
    "makePrimitive",  #544 (line in Coconut source)
    "validChar"]  #545 (line in Coconut source)
