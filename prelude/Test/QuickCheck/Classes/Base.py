#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x896394db

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/QuickCheck/Classes/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.QuickCheck.Classes.Base (the quickcheck-classes-base package): the laws of
the type classes in base, as properties, to check an instance with.

    lawsCheck(monoidLaws(Shape))                    # an IO that says how each law went
    lawsCheckOne(Tree, [functorLaws, foldableLaws, traversableLaws])
    assertLaws(monadLaws(Parser))                   # for pytest: an AssertionError if one fails

The values come from arbitrary(tp). A type that holds others can be given
without what it holds (Maybe, or type Either[str, int], where the int is what
changes), or as a Gen of values that hold ints. If its values can't be compared,
such as a State's, observe is a function to something that can be:

    monadLaws(states, observe=m => runState(m, 3))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.classes import alt  #20 (line in Coconut source)
from prelude.base.classes import ap  #20 (line in Coconut source)
from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import empty  #20 (line in Coconut source)
from prelude.base.classes import fail as fail_  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import liftA2  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import mconcat  #20 (line in Coconut source)
from prelude.base.classes import mempty  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import seqM  #20 (line in Coconut source)
from prelude.base.classes import stimes  #20 (line in Coconut source)
from prelude.base.enum import maxBound  #36 (line in Coconut source)
from prelude.base.enum import minBound  #36 (line in Coconut source)
from prelude.base.enum import pred  #36 (line in Coconut source)
from prelude.base.enum import succ  #36 (line in Coconut source)
from prelude.base.foldable import foldMap  #37 (line in Coconut source)
from prelude.base.foldable import foldl  #37 (line in Coconut source)
from prelude.base.foldable import foldl1  #37 (line in Coconut source)
from prelude.base.foldable import foldr  #37 (line in Coconut source)
from prelude.base.foldable import foldr1  #37 (line in Coconut source)
from prelude.base.foldable import length  #37 (line in Coconut source)
from prelude.base.foldable import null  #37 (line in Coconut source)
from prelude.base.foldable import sequenceA  #37 (line in Coconut source)
from prelude.base.foldable import toList  #37 (line in Coconut source)
from prelude.base.foldable import traverse  #37 (line in Coconut source)
from prelude.base.io import IO  #40 (line in Coconut source)
from prelude.base.io import unIO  #40 (line in Coconut source)
from prelude.base.num import abs  #41 (line in Coconut source)
from prelude.base.num import div  #41 (line in Coconut source)
from prelude.base.num import divMod  #41 (line in Coconut source)
from prelude.base.num import mod  #41 (line in Coconut source)
from prelude.base.num import negate  #41 (line in Coconut source)
from prelude.base.num import quot  #41 (line in Coconut source)
from prelude.base.num import quotRem  #41 (line in Coconut source)
from prelude.base.num import rem  #41 (line in Coconut source)
from prelude.base.num import signum  #41 (line in Coconut source)
from prelude.base.show import show  #42 (line in Coconut source)
from prelude.base.show import showList  #42 (line in Coconut source)
from prelude.base.show import showsPrec  #42 (line in Coconut source)
from prelude.base.types import Just  #43 (line in Coconut source)
from prelude.base.types import nothing  #43 (line in Coconut source)
from prelude.base.types import Unit  #43 (line in Coconut source)
from prelude.Control.Category import dot  #44 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #45 (line in Coconut source)
from prelude.Control.Monad.Writer import writer  #45 (line in Coconut source)
from prelude.Control.Monad.Zip import mzip  #46 (line in Coconut source)
from prelude.Data.Bifoldable import bifold  #47 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldMap  #47 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldr  #47 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #48 (line in Coconut source)
from prelude.Data.Bifunctor import first  #48 (line in Coconut source)
from prelude.Data.Bifunctor import second  #48 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #49 (line in Coconut source)
from prelude.Data.Bits import bit  #50 (line in Coconut source)
from prelude.Data.Bits import clearBit  #50 (line in Coconut source)
from prelude.Data.Bits import complement  #50 (line in Coconut source)
from prelude.Data.Bits import complementBit  #50 (line in Coconut source)
from prelude.Data.Bits import countLeadingZeros  #50 (line in Coconut source)
from prelude.Data.Bits import countTrailingZeros  #50 (line in Coconut source)
from prelude.Data.Bits import finiteBitSize  #50 (line in Coconut source)
from prelude.Data.Bits import popCount  #50 (line in Coconut source)
from prelude.Data.Bits import rotateL  #50 (line in Coconut source)
from prelude.Data.Bits import rotateR  #50 (line in Coconut source)
from prelude.Data.Bits import setBit  #50 (line in Coconut source)
from prelude.Data.Bits import shiftL  #50 (line in Coconut source)
from prelude.Data.Bits import shiftR  #50 (line in Coconut source)
from prelude.Data.Bits import testBit  #50 (line in Coconut source)
from prelude.Data.Bits import xor  #50 (line in Coconut source)
from prelude.Data.Foldable import fold  #62 (line in Coconut source)
from prelude.Data.Foldable import foldl_  #62 (line in Coconut source)
from prelude.Data.Foldable import foldr_  #62 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #63 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #64 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #65 (line in Coconut source)
from prelude.Data.Ix import inRange  #66 (line in Coconut source)
from prelude.Data.Ix import index  #66 (line in Coconut source)
from prelude.Data.Ix import range_ as _ix_range  #66 (line in Coconut source)
from prelude.Data.Ix import rangeSize  #66 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #67 (line in Coconut source)
from prelude.Data.Semigroup import sconcat  #68 (line in Coconut source)
from prelude.Data.Traversable import fmapDefault  #69 (line in Coconut source)
from prelude.Data.Traversable import foldMapDefault  #69 (line in Coconut source)
from prelude.GHC.Exts import fromList  #70 (line in Coconut source)
from prelude.GHC.Exts import fromListN  #70 (line in Coconut source)
from prelude.System.Exit import exitFailure  #71 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #72 (line in Coconut source)
from prelude.Test.QuickCheck import Args  #72 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #72 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #72 (line in Coconut source)
from prelude.Test.QuickCheck import counterexample  #72 (line in Coconut source)
from prelude.Test.QuickCheck import forAllShrink  #72 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #72 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #72 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #72 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheck  #72 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #72 (line in Coconut source)
from prelude.Test.QuickCheck import shrink  #72 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #72 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #72 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3d  #85 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3e  #85 (line in Coconut source)
from prelude.Text.Read import readMaybe  #86 (line in Coconut source)
from prelude.typevars import TypeForm  #87 (line in Coconut source)
from prelude.util import type_parts  #88 (line in Coconut source)


class Laws(_coconut.NamedTuple("Laws", [("lawsTypeclass", 'str'), ("lawsProperties", 'T.List[(_coconut.typing.Tuple[str, Property])]')])):  #91 (line in Coconut source)
    """
    data Laws = Laws { lawsTypeclass :: String, lawsProperties :: [(String, Property)] }
    -- the laws of a type class, for one type
    """  #95 (line in Coconut source)


    # Properties of values whose types are only known at runtime:


    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('lawsTypeclass', 'lawsProperties')  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        lawsTypeclass: str  #91 (line in Coconut source)
        lawsProperties: T.List[(_coconut.typing.Tuple[str, Property])]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lawsTypeclass, lawsProperties,) = _coconut.data_field_getters(2)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lawsTypeclass', 'lawsProperties'))  #91 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    Values = _coconut.TypeAliasType("Values", '_coconut.typing.Union[TypeForm[T.Any], Gen[T.Any]]')  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    Values = _coconut_type_alias('Values', '_coconut.typing.Union[TypeForm[T.Any], Gen[T.Any]]', _coconut.globals())  #101 (line in Coconut source)



if TYPE_CHECKING:  #104 (line in Coconut source)
    def _generated(tp: Values) -> (_coconut.typing.Tuple[Gen[T.Any], _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]]):  #104 (line in Coconut source)
        """A generator of a type's values, and what they shrink to."""  #104 (line in Coconut source)

        if (isinstance)(tp, Gen):  #107 (line in Coconut source)
            return (tp, const(()))  #107 (line in Coconut source)
        return (arbitrary(tp), _coconut_partial(shrink, tp))  #108 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'Values', "return": '(_coconut.typing.Tuple[Gen[T.Any], _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]])'})  #104 (line in Coconut source)
    def _generated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """A generator of a type's values, and what they shrink to."""  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #107 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #107 (line in Coconut source)
                if (isinstance)(tp, Gen):  #107 (line in Coconut source)

                    return (tp, const(()))  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_0 = False  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #108 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #108 (line in Coconut source)

                return (arbitrary(tp), _coconut_partial(shrink, tp))  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _generated', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _for_all(types: _coconut.typing.Sequence[Values], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #111 (line in Coconut source)
        """A property of a function of values of each of these types."""  #111 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((types,)))  #114 (line in Coconut source)
        if _coconut.isinstance(types, _coconut.abc.Sequence) and not _coconut.isinstance(types, (_coconut.str, _coconut.bytes)) and _coconut.len(types) == 0:  #114 (line in Coconut source)
            return func()  #114 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((types,)))  #115 (line in Coconut source)
        _coconut_case_item_0 = types  #115 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #115 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #115 (line in Coconut source)
            tp = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
            _coconut_case_types_0 = _coconut.list(_coconut_case_item_0)[1:]  #115 (line in Coconut source)
            return forAllShrink(  #115 (line in Coconut source)
                *_generated(tp), lambda x: _for_all(_coconut_case_types_0, _coconut_partial(func, x)))  #116 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 types, func', {"types": '_coconut.typing.Sequence[Values]', "func": '_coconut.typing.Callable[..., T.Any]', "return": 'T.Any'})  #111 (line in Coconut source)
    def _for_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """A property of a function of values of each of these types."""  #111 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #114 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #114 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                func = _coconut_match_set_name_func  #114 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #114 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], func)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                return _coconut_tail_call_of(func)()  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #115 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #115 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_4) >= 1:  #115 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #115 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4[1:]  #115 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_6  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #115 (line in Coconut source)
                types = _coconut_match_set_name_types  #115 (line in Coconut source)
                func = _coconut_match_set_name_func  #115 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #115 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([tp, *types], func)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                return _coconut_tail_call_of(forAllShrink)(  #115 (line in Coconut source)
                    *_generated(tp), lambda x: _for_all(types, _coconut_partial(func, x)))  #116 (line in Coconut source)



        if _coconut_match_check_1 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _for_all', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




@_coconut_tco  #120 (line in Coconut source)
def _small(tp: Values) -> Gen[T.Any]:  #120 (line in Coconut source)
    """Smaller values, for laws that combine every element of one with every element of another."""  #121 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: _generated(tp)[0].run(n // 16 + 1, r))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_small)  #120 (line in Coconut source)


def _law(  #125 (line in Coconut source)
    name: str,  #126 (line in Coconut source)
    text: str,  #127 (line in Coconut source)
    types: _coconut.typing.Sequence[Values],  #128 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any]) -> (  #129 (line in Coconut source)
    _coconut.typing.Tuple[str, Property]):  #130 (line in Coconut source)
    return (name, counterexample(text, _for_all(types, func)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_law)  #125 (line in Coconut source)


def _holding(tp: Values, *contents: T.Any) -> Values:  #134 (line in Coconut source)
    """A type that holds others, with ints if it isn't said what it holds."""  #135 (line in Coconut source)
    if (isinstance)(tp, Gen) or T.get_args(tp):  #136 (line in Coconut source)
        return tp  #137 (line in Coconut source)
    if tp is tuple:  #138 (line in Coconut source)
        return T.Tuple[int, ...]  #139 (line in Coconut source)
    try:  #140 (line in Coconut source)
        return T.cast(T.Any, tp)[contents[0] if len(contents) == 1 else contents]  #141 (line in Coconut source)
    except TypeError:  #142 (line in Coconut source)
        return tp  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holding)  #134 (line in Coconut source)


def _comparing(observe: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any, T.Any, T.Any], Property]:  #146 (line in Coconut source)
    """Whether two values are the same, whose type might only be known from another's."""  #147 (line in Coconut source)
    return lambda x, y, like: (_coconut_op_U3d_U3d_U3d)(observe(asTypeOf(x, like)), observe(asTypeOf(y, like)))  #148 (line in Coconut source)


# Functions that can be shown:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparing)  #146 (line in Coconut source)


class Linear(_coconut.NamedTuple("Linear", [("a", 'int'), ("b", 'int')])):  #154 (line in Coconut source)
    """The function x => a * x + b."""  #155 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('a', 'b')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        a: int  #154 (line in Coconut source)
        b: int  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

    def __call__(self, x: T.Any) -> T.Any:  #156 (line in Coconut source)
        return self.a * x + self.b  #156 (line in Coconut source)


    def __show__(self) -> str:  #158 (line in Coconut source)
        return f"(x => {self.a} * x + {self.b})"  #158 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #158 (line in Coconut source)

class Quadratic(_coconut.NamedTuple("Quadratic", [("a", 'int'), ("b", 'int'), ("c", 'int')])):  #161 (line in Coconut source)
    """The function x => a * x ** 2 + b * x + c."""  #162 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        a: int  #161 (line in Coconut source)
        b: int  #161 (line in Coconut source)
        c: int  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c,) = _coconut.data_field_getters(3)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)

    def __call__(self, x: T.Any) -> T.Any:  #163 (line in Coconut source)
        return self.a * x**2 + self.b * x + self.c  #163 (line in Coconut source)


    def __show__(self) -> str:  #165 (line in Coconut source)
        return f"(x => {self.a} * x ** 2 + {self.b} * x + {self.c})"  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c'))  #165 (line in Coconut source)

class LinearTwo(_coconut.NamedTuple("LinearTwo", [("a", 'int'), ("b", 'int')])):  #168 (line in Coconut source)
    """The function (x, y) => a * x + b * y."""  #169 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('a', 'b')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        a: int  #168 (line in Coconut source)
        b: int  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)

    def __call__(self, x: T.Any, y: T.Any) -> T.Any:  #170 (line in Coconut source)
        return self.a * x + self.b * y  #170 (line in Coconut source)


    def __show__(self) -> str:  #172 (line in Coconut source)
        return f"((x, y) => {self.a} * x + {self.b} * y)"  #172 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #172 (line in Coconut source)

class _Effect(_coconut.NamedTuple("_Effect", [("odd", 'T.Any'), ("even", 'T.Any')])):  #175 (line in Coconut source)
    """A function from an int to one of two actions, whose result has the int added to it."""  #176 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('odd', 'even')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        odd: T.Any  #175 (line in Coconut source)
        even: T.Any  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (odd, even,) = _coconut.data_field_getters(2)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)

    @_coconut_tco  #177 (line in Coconut source)
    def __call__(self, x: int) -> T.Any:  #177 (line in Coconut source)
        return _coconut_tail_call_of(fmap)((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), self.odd if x % 2 else self.even)  #177 (line in Coconut source)


    def __show__(self) -> str:  #179 (line in Coconut source)
        return (f"(x => fmap(.+x, {show(self.odd)} if x % 2 else {show(self.even)}))")  #180 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('odd', 'even'))  #179 (line in Coconut source)

_int: Gen[int] = arbitrary(int)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)

_coefficient = choose((0, 9))  #186 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _functions(con: _coconut.typing.Callable[..., T.Any], size: int) -> Gen[T.Any]:  #189 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #189 (line in Coconut source)
        lambda ks: con(*ks), vectorOf(size, _coefficient))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_functions)  #189 (line in Coconut source)


_linear = _functions(Linear, 2)  #194 (line in Coconut source)
_quadratic = _functions(Quadratic, 3)  #195 (line in Coconut source)
_linear_two = _functions(LinearTwo, 2)  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _effects(actions: Values) -> Gen[T.Any]:  #199 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #199 (line in Coconut source)
        lambda ms: _Effect(*ms), vectorOf(2, _generated(actions)[0]))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_effects)  #199 (line in Coconut source)


def _squaring(n: int) -> _coconut.typing.Callable[[int], int]:  #204 (line in Coconut source)
    """The function that an int stands for, where a type should hold functions."""  #205 (line in Coconut source)
    return lambda x: n * x * x + x + n  #206 (line in Coconut source)


# Eq and Ord:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_squaring)  #204 (line in Coconut source)


def eqLaws(tp: Values) -> Laws:  #212 (line in Coconut source)
    """
    eqLaws :: (Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #215 (line in Coconut source)
    return Laws("Eq", [  #216 (line in Coconut source)
        _law("Transitive", "a == b implies (a == c) == (b == c)", [tp,] * 3, lambda a, b, c: (  #217 (line in Coconut source)
            (a == c) is (a == b and b == c) if a == b or b == c else True)),  #218 (line in Coconut source)
        _law(  #220 (line in Coconut source)
            "Symmetric",  #221 (line in Coconut source)
            "a == b implies b == a",  #222 (line in Coconut source)
            [tp,] * 2,  #223 (line in Coconut source)
            lambda a, b: (a == b) is (b == a)),  #224 (line in Coconut source)
        _law("Reflexive", "a == a", [tp,], lambda a: a == a),  #226 (line in Coconut source)
        _law(  #227 (line in Coconut source)
            "Negation",  #228 (line in Coconut source)
            "(a != b) == (not a == b)",  #229 (line in Coconut source)
            [tp,] * 2,  #230 (line in Coconut source)
            lambda a, b: (a != b) is not (a == b))])  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqLaws)  #212 (line in Coconut source)


def substitutiveEqLaws(tp: Values, *funcs: _coconut.typing.Callable[[T.Any], T.Any]) -> Laws:  #236 (line in Coconut source)
    """
    substitutiveEqLaws :: (Eq a, Arbitrary a, CoArbitrary a, Function a, Show a) => Proxy a -> Laws
    -- that functions (hash and show, if none are given) are the same on equal values
    """  #240 (line in Coconut source)
    return Laws("Eq", [  #241 (line in Coconut source)
        _law("Substitutivity", "a == b implies f(a) == f(b)", [tp,] * 2, lambda a, b: (  #242 (line in Coconut source)
            a != b or all((f(a) == f(b) for f in (funcs or (hash, show)))))),])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substitutiveEqLaws)  #236 (line in Coconut source)


def ordLaws(tp: Values) -> Laws:  #248 (line in Coconut source)
    """
    ordLaws :: (Ord a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #251 (line in Coconut source)
    return Laws("Ord", [  #252 (line in Coconut source)
        _law("Antisymmetry", "a <= b and b <= a if and only if a == b", [tp,] * 2, lambda a, b: (  #253 (line in Coconut source)
            (a <= b and b <= a) is (a == b))),  #254 (line in Coconut source)
        _law("Transitivity", "a <= b and b <= c implies a <= c", [tp,] * 3, lambda a, b, c: (  #256 (line in Coconut source)
            a <= c if a <= b and b <= c else True)),  #257 (line in Coconut source)
        _law("Totality", "a <= b or b <= a", [tp,] * 2, lambda a, b: a <= b or b <= a),  #259 (line in Coconut source)
        _law("Comparisons", "<, >, and >= agree with <=", [tp,] * 2, lambda a, b: (  #260 (line in Coconut source)
            (a < b) is not (b <= a) and (a > b) is (b < a) and (a >= b) is (b <= a)))])  #261 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordLaws)  #248 (line in Coconut source)


_associative: (_coconut.typing.Tuple[str, str]) = (  #269 (line in Coconut source)
    "Associative", "mappend(a, mappend(b, c)) == mappend(mappend(a, b), c)")  #270 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)

_commutative: (_coconut.typing.Tuple[str, str]) = ("Commutative", "mappend(a, b) == mappend(b, a)")  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _is_associative(a: T.Any, b: T.Any, c: T.Any) -> Property:  #276 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3d))(mappend(a, mappend(b, c)), mappend(mappend(a, b), c))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_associative)  #276 (line in Coconut source)


def semigroupLaws(tp: Values) -> Laws:  #280 (line in Coconut source)
    """
    semigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #283 (line in Coconut source)
    return Laws("Semigroup", [  #284 (line in Coconut source)
        _law(*_associative, [tp,] * 3, _is_associative),  #285 (line in Coconut source)
        _law(  #286 (line in Coconut source)
            "Concatenation",  #287 (line in Coconut source)
            "sconcat(xs) == foldr1(mappend, xs)",  #288 (line in Coconut source)
            [_some(tp),],  #289 (line in Coconut source)
            lambda xs: (_coconut_op_U3d_U3d_U3d)(sconcat(xs), foldr1(mappend, xs))),  #290 (line in Coconut source)
        _law("Times", "stimes(n, a) == foldr1(mappend, [a] * n)", [choose((1, 5)), tp], lambda n, a: ((_coconut_op_U3d_U3d_U3d)(  #292 (line in Coconut source)
            stimes(n, a), foldr1(mappend, [a,] * n))))])  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semigroupLaws)  #280 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _some(tp: Values) -> Gen[T.List[T.Any]]:  #298 (line in Coconut source)
    return _coconut_tail_call_of(choose((1, 5)).__bind__)(  #298 (line in Coconut source)
        lambda n: vectorOf(n, _generated(tp)[0]))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #298 (line in Coconut source)


def commutativeSemigroupLaws(tp: Values) -> Laws:  #303 (line in Coconut source)
    """
    commutativeSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #306 (line in Coconut source)
    return Laws(  #307 (line in Coconut source)
        "Commutative Semigroup",  #308 (line in Coconut source)
        [_law(*_commutative, [tp,] * 2, lambda a, b: (_coconut_op_U3d_U3d_U3d)(mappend(a, b), mappend(b, a))),])  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeSemigroupLaws)  #303 (line in Coconut source)


def idempotentSemigroupLaws(tp: Values) -> Laws:  #313 (line in Coconut source)
    """
    idempotentSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #316 (line in Coconut source)
    return Laws(  #317 (line in Coconut source)
        "Idempotent Semigroup",  #318 (line in Coconut source)
        [_law("Idempotent", "mappend(a, a) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(mappend(a, a), a)),])  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idempotentSemigroupLaws)  #313 (line in Coconut source)


def rectangularBandSemigroupLaws(tp: Values) -> Laws:  #323 (line in Coconut source)
    """
    rectangularBandSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #326 (line in Coconut source)
    return Laws("Rectangular Band Semigroup", [  #327 (line in Coconut source)
        _law(  #328 (line in Coconut source)
            "Rectangular Band",  #329 (line in Coconut source)
            "mappend(a, mappend(b, a)) == a",  #330 (line in Coconut source)
            [tp,] * 2,  #331 (line in Coconut source)
            lambda a, b: (_coconut_op_U3d_U3d_U3d)(mappend(a, mappend(b, a)), a)),])  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangularBandSemigroupLaws)  #323 (line in Coconut source)


def exponentialSemigroupLaws(tp: Values) -> Laws:  #337 (line in Coconut source)
    """
    exponentialSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #340 (line in Coconut source)
    return Laws("Exponential Semigroup", [  #341 (line in Coconut source)
        _law(  #342 (line in Coconut source)
            "Exponential",  #343 (line in Coconut source)
            "stimes(n, mappend(a, b)) == mappend(stimes(n, a), stimes(n, b))",  #344 (line in Coconut source)
            [choose((1, 5)), tp, tp],  #345 (line in Coconut source)
            lambda n, a, b: (_coconut_op_U3d_U3d_U3d)(stimes(n, mappend(a, b)), mappend(  #346 (line in Coconut source)
                stimes(n, a), stimes(n, b)))),])  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialSemigroupLaws)  #337 (line in Coconut source)


def monoidLaws(tp: Values) -> Laws:  #353 (line in Coconut source)
    """
    monoidLaws :: (Monoid a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #356 (line in Coconut source)
    return Laws("Monoid", [  #357 (line in Coconut source)
        _law(*_associative, [tp,] * 3, _is_associative),  #358 (line in Coconut source)
        _law(  #359 (line in Coconut source)
            "Left Identity",  #360 (line in Coconut source)
            "mappend(mempty, a) == a",  #361 (line in Coconut source)
            [tp,],  #362 (line in Coconut source)
            lambda a: (_coconut_op_U3d_U3d_U3d)(mappend(asTypeOf(mempty, a), a), a)),  #363 (line in Coconut source)
        _law(  #365 (line in Coconut source)
            "Right Identity",  #366 (line in Coconut source)
            "mappend(a, mempty) == a",  #367 (line in Coconut source)
            [tp,],  #368 (line in Coconut source)
            lambda a: (_coconut_op_U3d_U3d_U3d)(mappend(a, asTypeOf(mempty, a)), a)),  #369 (line in Coconut source)
        _law("Concatenation", "mconcat(xs) == foldr(mappend, mempty, xs)", [_some(tp),], lambda xs: ((_coconut_op_U3d_U3d_U3d)(  #371 (line in Coconut source)
            mconcat(xs), foldr(mappend, mempty, xs))))])  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monoidLaws)  #353 (line in Coconut source)


def commutativeMonoidLaws(tp: Values) -> Laws:  #377 (line in Coconut source)
    """
    commutativeMonoidLaws :: (Monoid a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #380 (line in Coconut source)
    return Laws("Commutative Monoid", commutativeSemigroupLaws(tp).lawsProperties)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeMonoidLaws)  #377 (line in Coconut source)


def semigroupMonoidLaws(tp: Values) -> Laws:  #384 (line in Coconut source)
    """
    semigroupMonoidLaws :: (Semigroup a, Monoid a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #387 (line in Coconut source)
    return Laws("Semigroup/Monoid", [  #388 (line in Coconut source)
        _law("sconcat", "sconcat([x, *xs]) == mconcat([x, *xs])", [tp, _some(tp)], lambda x, xs: ((_coconut_op_U3d_U3d_U3d)(  #389 (line in Coconut source)
            sconcat([x, *xs]), mconcat([x, *xs])))),])  #390 (line in Coconut source)


# Show, Read, Enum, Bounded, Ix, and IsList:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semigroupMonoidLaws)  #384 (line in Coconut source)


def showLaws(tp: Values) -> Laws:  #398 (line in Coconut source)
    """
    showLaws :: (Show a, Arbitrary a) => Proxy a -> Laws
    """  #401 (line in Coconut source)
    return Laws("Show", [  #402 (line in Coconut source)
        _law(  #403 (line in Coconut source)
            "Show",  #404 (line in Coconut source)
            "show(a) == showsPrec(0, a)(\"\")",  #405 (line in Coconut source)
            [tp,],  #406 (line in Coconut source)
            lambda a: (_coconut_op_U3d_U3d_U3d)(show(a), showsPrec(0, a)(""))),  #407 (line in Coconut source)
        _law("Equivariance: showsPrec", "showsPrec(d, a)(r) + s == showsPrec(d, a)(r + s)", [choose((0, 11)), tp, str, str], (  #409 (line in Coconut source)
            lambda d, a, r, s: (_coconut_op_U3d_U3d_U3d)(showsPrec(d, a)(r) + s, showsPrec(d, a)(r + s)))),  #410 (line in Coconut source)
        _law("Equivariance: showList", "showList(xs)(r) + s == showList(xs)(r + s)", [_some(tp), str, str], lambda xs, r, s: ((_coconut_op_U3d_U3d_U3d)(  #412 (line in Coconut source)
            showList(xs)(r) + s, showList(xs)(r + s))))])  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLaws)  #398 (line in Coconut source)


def showReadLaws(tp: Values) -> Laws:  #418 (line in Coconut source)
    """
    showReadLaws :: (Show a, Read a, Eq a, Arbitrary a) => Proxy a -> Laws
    """  #421 (line in Coconut source)
    _coconut_where_readAs_0 = _coconut_complex_partial(readMaybe, {1: tp if not (isinstance)(tp, Gen) else None}, 2, ())  #440 (line in Coconut source)


    return Laws("Show/Read", [  #422 (line in Coconut source)
        _law(  #423 (line in Coconut source)
            "Partial Isomorphism: show/read",  #424 (line in Coconut source)
            "readMaybe(show(a), tp) == Just(a)",  #425 (line in Coconut source)
            [tp,],  #426 (line in Coconut source)
            lambda a: (_coconut_op_U3d_U3d_U3d)(_coconut_where_readAs_0(show(a)), Just(a))),  #427 (line in Coconut source)
        _law("Partial Isomorphism: show/read with initial space", "readMaybe(' ' + show(a), tp) == Just(a)", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3d)(  #429 (line in Coconut source)
            _coconut_where_readAs_0(" " + show(a)), Just(a)))),  #430 (line in Coconut source)
        _law("Partial Isomorphism: in a list", "readMaybe(show([a, b]), list[tp]) == Just([a, b])", [tp,] * 2, lambda a, b: ((_coconut_op_U3d_U3d_U3d)(  #432 (line in Coconut source)
            readMaybe(  #433 (line in Coconut source)
                show([a, b]),  #434 (line in Coconut source)
                T.cast(T.Any, T.List)[tp] if not (isinstance)(tp, Gen) else None),  #435 (line in Coconut source)
            Just([a, b]))))])  #437 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showReadLaws)  #418 (line in Coconut source)


def ixLaws(tp: Values) -> Laws:  #443 (line in Coconut source)
    """
    ixLaws :: (Ix a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #446 (line in Coconut source)
    _coconut_where_between_0 = lambda name, text, types, func: (  #463 (line in Coconut source)
        _law(name, "for l <= u, " + text, [tp, tp, *types], lambda l, u, *others: ((_coconut_op_U3d_U3d_U3e)(  #464 (line in Coconut source)
            (l <= u and rangeSize((l, u)) < 100), (lambda: func(l, u, *others))))))  #465 (line in Coconut source)


    return Laws("Ix", [  #447 (line in Coconut source)
        _coconut_where_between_0("InRange", "inRange((l, u), i) == (i in range((l, u)))", [tp,], lambda l, u, i: ((_coconut_op_U3d_U3d_U3d)(  #448 (line in Coconut source)
            inRange((l, u), i), (i in list(_ix_range((l, u))))))),  #449 (line in Coconut source)
        _coconut_where_between_0("RangeIndex", "for i in range, range((l, u))[index((l, u), i)] == i", [], lambda l, u: ((_coconut_op_U3d_U3d_U3d)(  #451 (line in Coconut source)
            [list(_ix_range((l, u)))[index((l, u), i)] for i in _ix_range((l, u))],  #452 (line in Coconut source)
            list(_ix_range((l, u)))))),  #453 (line in Coconut source)
        _coconut_where_between_0("MapIndexRange", "map(index((l, u)), range((l, u))) == [0, ..., rangeSize((l, u)) - 1]", [], lambda l, u: ((_coconut_op_U3d_U3d_U3d)(  #455 (line in Coconut source)
            [index((l, u), i) for i in _ix_range((l, u))],  #456 (line in Coconut source)
            list(range(rangeSize((l, u))))))),  #457 (line in Coconut source)
        _coconut_where_between_0("RangeSize", "rangeSize((l, u)) == length(range((l, u)))", [], lambda l, u: ((_coconut_op_U3d_U3d_U3d)(  #459 (line in Coconut source)
            rangeSize((l, u)), len(list(_ix_range((l, u)))))))])  #460 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixLaws)  #443 (line in Coconut source)


def isListLaws(tp: T.Any) -> Laws:  #470 (line in Coconut source)
    """
    isListLaws :: (IsList a, Show a, Show (Item a), Arbitrary a, Arbitrary (Item a), Eq a) => Proxy a -> Laws
    -- for a type that fromList and toList convert, given with its elements' type (Seq[int])
    """  #474 (line in Coconut source)
    _coconut_where_origin_0, (_coconut_where_elem_0,) = type_parts(tp)  #486 (line in Coconut source)


    return Laws("IsList", [  #475 (line in Coconut source)
        _law(  #476 (line in Coconut source)
            "Partial Isomorphism",  #477 (line in Coconut source)
            "fromList(toList(xs)) == xs",  #478 (line in Coconut source)
            [tp,],  #479 (line in Coconut source)
            lambda xs: (_coconut_op_U3d_U3d_U3d)(fromList(_coconut_where_origin_0, toList(xs)), xs)),  #480 (line in Coconut source)
        _law("Length Preservation", "fromList(xs) == fromListN(len(xs), xs)", [_some(_coconut_where_elem_0),], lambda xs: ((_coconut_op_U3d_U3d_U3d)(  #482 (line in Coconut source)
            fromList(_coconut_where_origin_0, xs), fromListN(_coconut_where_origin_0, len(xs), xs))))])  #483 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isListLaws)  #470 (line in Coconut source)


def enumLaws(tp: Values) -> Laws:  #489 (line in Coconut source)
    """
    enumLaws :: (Enum a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #492 (line in Coconut source)
    return Laws("Enum", [  #493 (line in Coconut source)
        _law(  #494 (line in Coconut source)
            "Succ Pred Identity", "succ(pred(a)) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(succ(pred(a)), a)),  #495 (line in Coconut source)
        _law(  #497 (line in Coconut source)
            "Pred Succ Identity", "pred(succ(a)) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(pred(succ(a)), a))])  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumLaws)  #489 (line in Coconut source)


def boundedEnumLaws(tp: Values) -> Laws:  #503 (line in Coconut source)
    """
    boundedEnumLaws :: (Enum a, Bounded a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #506 (line in Coconut source)
    return Laws("Enum", [  #507 (line in Coconut source)
        _law("Succ Pred Identity", "succ(pred(a)) == a, unless a == minBound", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3e)(  #508 (line in Coconut source)
            (a != minBound(type(a))), (lambda: (_coconut_op_U3d_U3d_U3d)(succ(pred(a)), a))))),  #509 (line in Coconut source)
        _law("Pred Succ Identity", "pred(succ(a)) == a, unless a == maxBound", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3e)(  #511 (line in Coconut source)
            (a != maxBound(type(a))), (lambda: (_coconut_op_U3d_U3d_U3d)(pred(succ(a)), a)))))])  #512 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedEnumLaws)  #503 (line in Coconut source)


def numLaws(tp: Values) -> Laws:  #520 (line in Coconut source)
    """
    numLaws :: (Num a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #523 (line in Coconut source)
    return Laws("Num", [  #524 (line in Coconut source)
        _law(  #525 (line in Coconut source)
            "Additive Commutativity",  #526 (line in Coconut source)
            "a + b == b + a",  #527 (line in Coconut source)
            [tp,] * 2, lambda a,  #528 (line in Coconut source)
            b: (_coconut_op_U3d_U3d_U3d)(a + b, b + a)),  #529 (line in Coconut source)
        _law("Additive Left Identity", "0 + a == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(0 + a, a)),  #531 (line in Coconut source)
        _law("Additive Right Identity", "a + 0 == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(a + 0, a)),  #532 (line in Coconut source)
        _law("Multiplicative Associativity", "a * (b * c) == (a * b) * c", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)(a *  #533 (line in Coconut source)
            (b * c), (a * b) * c))),  #534 (line in Coconut source)
        _law("Multiplicative Left Identity", "1 * a == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(1 * a, a)),  #536 (line in Coconut source)
        _law("Multiplicative Right Identity", "a * 1 == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(a * 1, a)),  #537 (line in Coconut source)
        _law("Multiplication Left Distributes Over Addition", "a * (b + c) == a * b + a * c", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)(a *  #538 (line in Coconut source)
            (b + c), a * b + a * c))),  #539 (line in Coconut source)
        _law("Multiplication Right Distributes Over Addition", "(a + b) * c == a * c + b * c", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)((a +  #541 (line in Coconut source)
            b) * c, a * c + b * c))),  #542 (line in Coconut source)
        _law(  #544 (line in Coconut source)
            "Multiplicative Left Annihilation", "0 * a == 0", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(0 * a, a - a)),  #545 (line in Coconut source)
        _law(  #547 (line in Coconut source)
            "Multiplicative Right Annihilation", "a * 0 == 0", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(a * 0, a - a)),  #548 (line in Coconut source)
        _law(  #550 (line in Coconut source)
            "Additive Inverse", "negate(a) + a == 0", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(negate(a) + a, 0 * a)),  #551 (line in Coconut source)
        _law(  #553 (line in Coconut source)
            "Subtraction",  #554 (line in Coconut source)
            "a + negate(b) == a - b",  #555 (line in Coconut source)
            [tp,] * 2,  #556 (line in Coconut source)
            lambda a, b: (_coconut_op_U3d_U3d_U3d)(a + negate(b), a - b)),  #557 (line in Coconut source)
        _law(  #559 (line in Coconut source)
            "Abs Is Idempotent",  #560 (line in Coconut source)
            "abs(abs(a)) == abs(a)",  #561 (line in Coconut source)
            [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(  #562 (line in Coconut source)
            abs(abs(a)), abs(a))),  #563 (line in Coconut source)
        _law(  #565 (line in Coconut source)
            "Signum Is Idempotent",  #566 (line in Coconut source)
            "signum(signum(a)) == signum(a)",  #567 (line in Coconut source)
            [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(  #568 (line in Coconut source)
            signum(signum(a)), signum(a))),  #569 (line in Coconut source)
        _law(  #571 (line in Coconut source)
            "Product Of Abs And Signum Is Id",  #572 (line in Coconut source)
            "abs(a) * signum(a) == a",  #573 (line in Coconut source)
            [tp,],  #574 (line in Coconut source)
            lambda a: (_coconut_op_U3d_U3d_U3d)(abs(a) * signum(a), a))])  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numLaws)  #520 (line in Coconut source)


def integralLaws(tp: Values) -> Laws:  #580 (line in Coconut source)
    """
    integralLaws :: (Integral a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #583 (line in Coconut source)
    _coconut_where_divided_0 = lambda name, text, func: (  #602 (line in Coconut source)
        _law(name, text, [tp,] * 2, lambda x, y: (_coconut_op_U3d_U3d_U3e)((y != 0), (lambda: func(x, y)))))  #603 (line in Coconut source)


    return Laws("Integral", [  #584 (line in Coconut source)
        _coconut_where_divided_0(  #585 (line in Coconut source)
            "Quotient Remainder",  #586 (line in Coconut source)
            "quot(x, y) * y + rem(x, y) == x",  #587 (line in Coconut source)
            lambda x, y: (_coconut_op_U3d_U3d_U3d)(quot(x, y) * y + rem(x, y), x)),  #588 (line in Coconut source)
        _coconut_where_divided_0(  #590 (line in Coconut source)
            "Division Modulus",  #591 (line in Coconut source)
            "div(x, y) * y + mod(x, y) == x",  #592 (line in Coconut source)
            lambda x, y: (_coconut_op_U3d_U3d_U3d)(div(x, y) * y + mod(x, y), x)),  #593 (line in Coconut source)
        _coconut_where_divided_0("QuotRem is (Quot, Rem)", "quotRem(x, y) == (quot(x, y), rem(x, y))", lambda x, y: ((_coconut_op_U3d_U3d_U3d)(  #595 (line in Coconut source)
            quotRem(x, y), (quot(x, y), rem(x, y))))),  #596 (line in Coconut source)
        _coconut_where_divided_0("DivMod is (Div, Mod)", "divMod(x, y) == (div(x, y), mod(x, y))", lambda x, y: ((_coconut_op_U3d_U3d_U3d)(  #598 (line in Coconut source)
            divMod(x, y), (div(x, y), mod(x, y)))))])  #599 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(integralLaws)  #580 (line in Coconut source)


def bitsLaws(tp: Values) -> Laws:  #607 (line in Coconut source)
    """
    bitsLaws :: (FiniteBits a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #610 (line in Coconut source)
    _coconut_where_in_size_0 = lambda n: n if (defines)(n, "__bitSize__") else n & (  #668 (line in Coconut source)
        bit(finiteBitSize(n)) - 1)  #669 (line in Coconut source)
    _coconut_where_zero_0 = lambda n: n ^ n  #671 (line in Coconut source)
    _coconut_where_one_0 = lambda n, i: shiftL(type(n)(1), i)  #672 (line in Coconut source)
    _coconut_where_at_bit_0 = lambda name, text, func: _law(name, text, [tp,], lambda n: (  #673 (line in Coconut source)
        forAllShrink(  #674 (line in Coconut source)
            choose((0, finiteBitSize(n) - 1)), _coconut_partial(shrink, int), lambda i: func(n, i))))  #675 (line in Coconut source)


    # Functor, Applicative, and Monad:


    return Laws("Bits", [  #611 (line in Coconut source)
        _law("Conjunction Idempotence", "n & n == n", [tp,], lambda n: (_coconut_op_U3d_U3d_U3d)((n & n), n)),  #612 (line in Coconut source)
        _law("Disjunction Idempotence", "n | n == n", [tp,], lambda n: (_coconut_op_U3d_U3d_U3d)((n | n), n)),  #613 (line in Coconut source)
        _law(  #614 (line in Coconut source)
            "Double Complement",  #615 (line in Coconut source)
            "complement(complement(n)) == n",  #616 (line in Coconut source)
            [tp,],  #617 (line in Coconut source)
            lambda n: (_coconut_op_U3d_U3d_U3d)(complement(complement(n)), n)),  #618 (line in Coconut source)
        _coconut_where_at_bit_0(  #620 (line in Coconut source)
            "Set Bit",  #621 (line in Coconut source)
            "setBit(n, i) == n | bit(i)",  #622 (line in Coconut source)
            lambda n, i: (_coconut_op_U3d_U3d_U3d)(setBit(n, i), n | _coconut_where_one_0(n, i))),  #623 (line in Coconut source)
        _coconut_where_at_bit_0("Clear Bit", "clearBit(n, i) == n & complement(bit(i))", lambda n, i: ((_coconut_op_U3d_U3d_U3d)(  #625 (line in Coconut source)
            clearBit(n, i), n & complement(_coconut_where_one_0(n, i))))),  #626 (line in Coconut source)
        _coconut_where_at_bit_0("Complement Bit", "complementBit(n, i) == xor(n, bit(i))", lambda n, i: ((_coconut_op_U3d_U3d_U3d)(  #628 (line in Coconut source)
            complementBit(n, i), xor(n, _coconut_where_one_0(n, i))))),  #629 (line in Coconut source)
        _coconut_where_at_bit_0(  #631 (line in Coconut source)
            "Clear Zero",  #632 (line in Coconut source)
            "clearBit(zeroBits, i) == zeroBits",  #633 (line in Coconut source)
            lambda n, i: (_coconut_op_U3d_U3d_U3d)(clearBit(_coconut_where_zero_0(n), i), _coconut_where_zero_0(n))),  #634 (line in Coconut source)
        _coconut_where_at_bit_0(  #636 (line in Coconut source)
            "Set Zero",  #637 (line in Coconut source)
            "setBit(zeroBits, i) == bit(i)",  #638 (line in Coconut source)
            lambda n, i: (_coconut_op_U3d_U3d_U3d)(setBit(_coconut_where_zero_0(n), i), _coconut_where_one_0(n, i))),  #639 (line in Coconut source)
        _coconut_where_at_bit_0(  #641 (line in Coconut source)
            "Test Zero",  #642 (line in Coconut source)
            "testBit(zeroBits, i) == False",  #643 (line in Coconut source)
            lambda n, i: (_coconut_op_U3d_U3d_U3d)(testBit(_coconut_where_zero_0(n), i), False)),  #644 (line in Coconut source)
        _law("Pop Zero", "popCount(zeroBits) == 0", [tp,], lambda n: (_coconut_op_U3d_U3d_U3d)(popCount(_coconut_where_zero_0(n)), 0)),  #646 (line in Coconut source)
        _coconut_where_at_bit_0("Right Rotation", "for n >= 0, rotateR(n, i) == shiftR(n, i) | shiftL(n, finiteBitSize(n) - i)", lambda n, i: ((_coconut_op_U3d_U3d_U3e)((n >= 0), (lambda: (_coconut_op_U3d_U3d_U3d)(  #647 (line in Coconut source)
                _coconut_where_in_size_0(rotateR(n, i)), (  #649 (line in Coconut source)
                    shiftR(n, i) | _coconut_where_in_size_0(shiftL(n, finiteBitSize(n) - i)))))))),  #650 (line in Coconut source)
        _coconut_where_at_bit_0("Left Rotation", "for n >= 0, rotateL(n, i) == shiftL(n, i) | shiftR(n, finiteBitSize(n) - i)", lambda n, i: ((_coconut_op_U3d_U3d_U3e)((n >= 0), (lambda: (_coconut_op_U3d_U3d_U3d)(  #654 (line in Coconut source)
                _coconut_where_in_size_0(rotateL(n, i)),  #656 (line in Coconut source)
                    (_coconut_where_in_size_0(shiftL(n, i)) | shiftR(n, finiteBitSize(n) - i))))))),  #657 (line in Coconut source)
        _law("Count Leading Zeros of Zero", "countLeadingZeros(zeroBits) == finiteBitSize(n)", [tp,], lambda n: ((_coconut_op_U3d_U3d_U3d)(  #661 (line in Coconut source)
            countLeadingZeros(_coconut_where_zero_0(n)), finiteBitSize(n)))),  #662 (line in Coconut source)
        _law("Count Trailing Zeros of Zero", "countTrailingZeros(zeroBits) == finiteBitSize(n)", [tp,], lambda n: ((_coconut_op_U3d_U3d_U3d)(  #664 (line in Coconut source)
            countTrailingZeros(_coconut_where_zero_0(n)), finiteBitSize(n))))])  #665 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitsLaws)  #607 (line in Coconut source)


def functorLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #683 (line in Coconut source)
    """
    functorLaws :: (Functor f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #686 (line in Coconut source)
    _coconut_where_of_ints_0 = _holding(tp, int)  #698 (line in Coconut source)
    _coconut_where_same_0 = _comparing(observe)  #699 (line in Coconut source)


    return Laws("Functor", [  #687 (line in Coconut source)
        _law(  #688 (line in Coconut source)
            "Identity",  #689 (line in Coconut source)
            "fmap(ident, m) == m",  #690 (line in Coconut source)
            [_coconut_where_of_ints_0,],  #691 (line in Coconut source)
            lambda m: _coconut_where_same_0(fmap(ident, m), m, m)),  #692 (line in Coconut source)
        _law("Composition", "fmap(f, fmap(g, m)) == fmap(f .. g, m)", [_coconut_where_of_ints_0, _quadratic, _quadratic], lambda m, f, g:  #694 (line in Coconut source)
            (_coconut_where_same_0(fmap(f, fmap(g, m)), fmap(_coconut_forward_compose(g, f), m), m)))])  #695 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(functorLaws)  #683 (line in Coconut source)


def applicativeLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #702 (line in Coconut source)
    """
    applicativeLaws :: (Applicative f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    -- where a law needs an f that holds functions, it's made with fmap from one that holds ints
    """  #706 (line in Coconut source)
    _coconut_where_of_ints_1 = _small(_holding(tp, int))  #740 (line in Coconut source)
    _coconut_where_same_1 = _comparing(observe)  #741 (line in Coconut source)
    _coconut_where_funcs_0 = lambda m: fmap(_squaring, m)  #742 (line in Coconut source)


    return Laws("Applicative", [  #707 (line in Coconut source)
        _law(  #708 (line in Coconut source)
            "Identity",  #709 (line in Coconut source)
            "ap(pure(ident), m) == m",  #710 (line in Coconut source)
            [_coconut_where_of_ints_1,],  #711 (line in Coconut source)
            lambda m: _coconut_where_same_1(ap(asTypeOf(pure(ident), m), m), m, m)),  #712 (line in Coconut source)
        _law(  #714 (line in Coconut source)
            "Composition",  #715 (line in Coconut source)
            "ap(ap(ap(pure(f => g => f .. g), u), v), w) == ap(u, ap(v, w)), where u and v hold functions",  #716 (line in Coconut source)
            [_coconut_where_of_ints_1,] * 3, lambda m, n, w:  #717 (line in Coconut source)
                _coconut_where_same_1(ap(ap(fmap(lambda f: lambda g: _coconut_forward_compose(g, f), _coconut_where_funcs_0(m)), _coconut_where_funcs_0(n)), w),  #718 (line in Coconut source)
                ap(_coconut_where_funcs_0(m), ap(_coconut_where_funcs_0(n), w)),  #719 (line in Coconut source)
                w)),  #720 (line in Coconut source)
        _law("Homomorphism", "ap(pure(f), pure(x)) == pure(f(x))", [_coconut_where_of_ints_1, _quadratic, _int], lambda m, f, x:  #723 (line in Coconut source)
            (_coconut_where_same_1(ap((asTypeOf)  #724 (line in Coconut source)
            (pure(f),  #737 (line in Coconut source)
            m), pure(x)), pure(f(x)), m))),  #724 (line in Coconut source)
        _law("Interchange", "ap(u, pure(y)) == ap(pure(f => f(y)), u), where u holds functions", [_coconut_where_of_ints_1, _int], lambda m, y:  #726 (line in Coconut source)
                (_coconut_where_same_1(ap(_coconut_where_funcs_0(m), asTypeOf(pure(y), m)),  #728 (line in Coconut source)
                ap(asTypeOf(pure(lambda f: f(y)), m), _coconut_where_funcs_0(m)),  #729 (line in Coconut source)
                m))),  #730 (line in Coconut source)
        _law("LiftA2 Part 1", "liftA2((f, x) => f(x), u, m) == ap(u, m), where u holds functions", [_coconut_where_of_ints_1,] * 2, lambda m, n:  #733 (line in Coconut source)
            (_coconut_where_same_1(liftA2(call, _coconut_where_funcs_0(m), n), ap(_coconut_where_funcs_0(m), n), n))),  #734 (line in Coconut source)
        _law("Fmap", "fmap(f, m) == ap(pure(f), m)", [_quadratic, _coconut_where_of_ints_1], lambda f, m:  #736 (line in Coconut source)
            (_coconut_where_same_1(fmap(f, m), ap(asTypeOf(pure(f), m), m), m)))])  #737 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applicativeLaws)  #702 (line in Coconut source)


def monadLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #745 (line in Coconut source)
    """
    monadLaws :: (Monad f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #748 (line in Coconut source)
    _coconut_where_of_ints_2 = _small(_holding(tp, int))  #779 (line in Coconut source)
    _coconut_where_effects_0 = _effects(_coconut_where_of_ints_2)  #780 (line in Coconut source)
    _coconut_where_same_2 = _comparing(observe)  #781 (line in Coconut source)


    return Laws("Monad", [  #749 (line in Coconut source)
        _law("Left Identity", "bind(pure(x), k) == k(x)", [_int, _coconut_where_effects_0], lambda x, k:  #750 (line in Coconut source)
            (_coconut_where_same_2(bind((asTypeOf)(pure(x), k(x)), k), k(x), k(x)))),  #751 (line in Coconut source)
        _law(  #753 (line in Coconut source)
            "Right Identity",  #754 (line in Coconut source)
            "bind(m, pure) == m",  #755 (line in Coconut source)
            [_coconut_where_of_ints_2,],  #756 (line in Coconut source)
            lambda m: _coconut_where_same_2(bind(m, lambda x: asTypeOf(pure(x), m)), m, m)),  #757 (line in Coconut source)
        _law(  #759 (line in Coconut source)
            "Associativity",  #760 (line in Coconut source)
            "bind(m, x => bind(k(x), h)) == bind(bind(m, k), h)",  #761 (line in Coconut source)
            [_coconut_where_of_ints_2, _coconut_where_effects_0, _coconut_where_effects_0],  #762 (line in Coconut source)
            lambda m, k, h: _coconut_where_same_2(bind(m, lambda x: bind(k(x), h)), bind(bind(m, k), h), m)),  #763 (line in Coconut source)
        _law("Ap", "bind(u, f => fmap(f, m)) == ap(u, m), where u holds functions", [_coconut_where_of_ints_2,] * 2, lambda m, n:  #765 (line in Coconut source)
            (_coconut_where_same_2(  #766 (line in Coconut source)
                bind(fmap(_squaring, m), lambda f: fmap(f, n)),  #767 (line in Coconut source)
                ap(fmap(_squaring, m), n),  #768 (line in Coconut source)
                n))),  #769 (line in Coconut source)
        _law(  #772 (line in Coconut source)
            "Then",  #773 (line in Coconut source)
            "bind(m, const(n)) == seqM(m, n)",  #774 (line in Coconut source)
            [_coconut_where_of_ints_2,] * 2,  #775 (line in Coconut source)
            lambda m, n: _coconut_where_same_2(bind(m, const(n)), seqM(m, n), n))])  #776 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadLaws)  #745 (line in Coconut source)


def alternativeLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #784 (line in Coconut source)
    """
    alternativeLaws :: (Alternative f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #787 (line in Coconut source)
    return Laws("Alternative", _identities(tp, observe))  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternativeLaws)  #784 (line in Coconut source)


def _identities(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #791 (line in Coconut source)
    _coconut_where_of_ints_3 = _holding(tp, int)  #809 (line in Coconut source)
    _coconut_where_same_3 = _comparing(observe)  #810 (line in Coconut source)


    return [  #792 (line in Coconut source)
        _law(  #793 (line in Coconut source)
            "Left Identity",  #794 (line in Coconut source)
            "alt(empty, m) == m",  #795 (line in Coconut source)
            [_coconut_where_of_ints_3,],  #796 (line in Coconut source)
            lambda m: _coconut_where_same_3(alt(asTypeOf(empty, m), m), m, m)),  #797 (line in Coconut source)
        _law(  #799 (line in Coconut source)
            "Right Identity",  #800 (line in Coconut source)
            "alt(m, empty) == m",  #801 (line in Coconut source)
            [_coconut_where_of_ints_3,],  #802 (line in Coconut source)
            lambda m: _coconut_where_same_3(alt(m, asTypeOf(empty, m)), m, m)),  #803 (line in Coconut source)
        _law("Associativity", "alt(a, alt(b, c)) == alt(alt(a, b), c)", [_coconut_where_of_ints_3,] * 3, lambda a, b, c:  #805 (line in Coconut source)
            (_coconut_where_same_3(alt(a, alt(b, c)), alt(alt(a, b), c), a)))]  #806 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identities)  #791 (line in Coconut source)


def monadPlusLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #813 (line in Coconut source)
    """
    monadPlusLaws :: (MonadPlus f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #816 (line in Coconut source)
    _coconut_where_of_ints_4 = _small(_holding(tp, int))  #829 (line in Coconut source)
    _coconut_where_same_4 = _comparing(observe)  #830 (line in Coconut source)


    return Laws("MonadPlus", [  #817 (line in Coconut source)
        *_identities(_coconut_where_of_ints_4, observe),  #818 (line in Coconut source)
        _law("Left Zero", "bind(empty, k) == empty", [_effects(_coconut_where_of_ints_4),], lambda k:  #819 (line in Coconut source)
            (_coconut_where_same_4(bind((asTypeOf)(empty, k(0)), k), empty, k(0)))),  #820 (line in Coconut source)
        _law(  #822 (line in Coconut source)
            "Right Zero",  #823 (line in Coconut source)
            "seqM(m, empty) == empty",  #824 (line in Coconut source)
            [_coconut_where_of_ints_4,],  #825 (line in Coconut source)
            lambda m: _coconut_where_same_4(seqM(m, asTypeOf(empty, m)), empty, m))])  #826 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadPlusLaws)  #813 (line in Coconut source)


def monadFailLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #833 (line in Coconut source)
    """
    monadFailLaws :: (MonadFail f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #836 (line in Coconut source)
    return Laws("MonadFail", [  #837 (line in Coconut source)
        _law("Left Zero", "bind(fail(s), k) == fail(s)", [str, _effects(_small(_holding(tp, int)))], lambda s, k: (  #838 (line in Coconut source)
            _comparing(observe)(bind((asTypeOf)(fail_(s), k(0)), k), fail_(s), k(0)))),])  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadFailLaws)  #833 (line in Coconut source)


def monadZipLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #844 (line in Coconut source)
    """
    monadZipLaws :: (MonadZip f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #847 (line in Coconut source)
    _coconut_where_of_ints_5 = _holding(tp, int)  #857 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #858 (line in Coconut source)
        if TYPE_CHECKING:  #858 (line in Coconut source)
            f = g = _coconut.typing.cast(_coconut.typing.Any, None)  #858 (line in Coconut source)
        else:  #858 (line in Coconut source)
            try: f = _coconut_lambda_locals_0['f'] if 'f' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #858 (line in Coconut source)
            except _coconut.NameError: pass  #858 (line in Coconut source)
            try: g = _coconut_lambda_locals_0['g'] if 'g' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #858 (line in Coconut source)
            except _coconut.NameError: pass  #858 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #858 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #858 (line in Coconut source)
            if TYPE_CHECKING:  #858 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #858 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #858 (line in Coconut source)
                x = _coconut.unmatched  #858 (line in Coconut source)
                y = _coconut.unmatched  #858 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #858 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #858 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #858 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #858 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #858 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #858 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #858 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #858 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_7[1]  #858 (line in Coconut source)
            if _coconut_match_kwargs:  #858 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #858 (line in Coconut source)
            x = _coconut_match_set_name_x  #858 (line in Coconut source)
            y = _coconut_match_set_name_y  #858 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #858 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #858 (line in Coconut source)
            return (f(x), g(y))  #858 (line in Coconut source)

        return _coconut_lambda_0  #858 (line in Coconut source)
    _coconut_where_on_both_0 = lambda f, g: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: f, lambda: g, ))))  #858 (line in Coconut source)


    return Laws("MonadZip", [  #848 (line in Coconut source)
        _law(  #849 (line in Coconut source)
            "Naturality",  #850 (line in Coconut source)
            "fmap(def ((x, y)) => (f(x), g(y)), mzip(a, b)) == mzip(fmap(f, a), fmap(g, b))",  #851 (line in Coconut source)
            [_coconut_where_of_ints_5, _coconut_where_of_ints_5, _linear, _linear], lambda a, b, f, g: _comparing(observe)(  #852 (line in Coconut source)
                fmap(_coconut_where_on_both_0(f, g), mzip(a, b)), mzip(fmap(f, a), fmap(g, b)), a)),])  #853 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadZipLaws)  #844 (line in Coconut source)


def contravariantLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]) -> Laws:  #861 (line in Coconut source)
    """
    contravariantLaws :: (Contravariant f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #864 (line in Coconut source)
    _coconut_where_same_5 = _comparing(observe)  #876 (line in Coconut source)


    # Foldable and Traversable:


    return Laws("Contravariant", [  #865 (line in Coconut source)
        _law(  #866 (line in Coconut source)
            "Identity",  #867 (line in Coconut source)
            "contramap(ident, m) == m",  #868 (line in Coconut source)
            [tp,],  #869 (line in Coconut source)
            lambda m: _coconut_where_same_5(contramap(ident, m), m, m)),  #870 (line in Coconut source)
        _law("Composition", "contramap(f, contramap(g, m)) == contramap(g .. f, m)", [tp, _quadratic, _quadratic], lambda m, f, g:  #872 (line in Coconut source)
            (_coconut_where_same_5(contramap(f, contramap(g, m)), contramap(_coconut_forward_compose(f, g), m), m)))])  #873 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(contravariantLaws)  #861 (line in Coconut source)


def foldableLaws(tp: Values) -> Laws:  #882 (line in Coconut source)
    """
    foldableLaws :: (Foldable f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #885 (line in Coconut source)
    _coconut_where_of_ints_6 = _holding(tp, int)  #929 (line in Coconut source)
    _coconut_where_with_function_0 = [_coconut_where_of_ints_6, _linear_two, _int]  #930 (line in Coconut source)
    _coconut_where_listed_0 = lambda f: lambda x: [f(x),]  #931 (line in Coconut source)
    _coconut_where_elements_0 = _coconut_base_compose(toList, (list, 0, False))  #932 (line in Coconut source)


    return Laws("Foldable", [  #886 (line in Coconut source)
        _law("foldMap", "foldMap(f, t) == foldr((x, y) => mappend(f(x), y), mempty, t)", [_coconut_where_of_ints_6, _quadratic], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #887 (line in Coconut source)
            asTypeOf(foldMap(_coconut_where_listed_0(f), t), []),  #888 (line in Coconut source)
            foldr(lambda x, y: _coconut_where_listed_0(f)(x) + y, [], t)))),  #889 (line in Coconut source)
        _law("fold", "fold(fmap(f, xs)) == foldMap(f, xs), for the list xs of t", [_coconut_where_of_ints_6,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #891 (line in Coconut source)
            asTypeOf(fold([[x,] for x in _coconut_where_elements_0(t)]), []),  #892 (line in Coconut source)
            asTypeOf(foldMap(_coconut_where_listed_0(ident), t), [])))),  #893 (line in Coconut source)
        _law("toList", "toList(t) == foldr((x, xs) => [x, *xs], [], t)", [_coconut_where_of_ints_6,], lambda t: ((_coconut_op_U3d_U3d_U3d)(_coconut_where_elements_0(t),  #895 (line in Coconut source)
            foldr(lambda x, xs: [x, *xs], [], t)))),  #896 (line in Coconut source)
        _law("foldr", "foldr(f, z, t) == foldr(f, z, toList(t))", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #898 (line in Coconut source)
            foldr(f, z, t), reduce(lambda acc, x: f(x, acc), _coconut_where_elements_0(t)[::-1], z)))),  #899 (line in Coconut source)
        _law("foldl", "foldl(f, z, t) == foldl(f, z, toList(t))", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #901 (line in Coconut source)
            foldl(f, z, t), reduce(f, _coconut_where_elements_0(t), z)))),  #902 (line in Coconut source)
        _law("foldr'", "foldr_(f, z, t) == foldr(f, z, t)", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #904 (line in Coconut source)
            foldr_(f, z, t), foldr(f, z, t)))),  #905 (line in Coconut source)
        _law("foldl'", "foldl_(f, z, t) == foldl(f, z, t)", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #907 (line in Coconut source)
            foldl_(f, z, t), foldl(f, z, t)))),  #908 (line in Coconut source)
        _law("foldl1", "foldl1(f, t) == foldl(f, x, xs), where toList(t) == [x, *xs]", [_coconut_where_of_ints_6, _linear_two], lambda t, f: (  #910 (line in Coconut source)
            null(t) or (_coconut_op_U3d_U3d_U3d)(foldl1(f, t), reduce(f, _coconut_where_elements_0(t))))),  #911 (line in Coconut source)
        _law("foldr1", "foldr1(f, t) == foldr(f, x, xs), where toList(t) == [*xs, x]", [_coconut_where_of_ints_6, _linear_two], lambda t, f: (  #913 (line in Coconut source)
            null(t) or (_coconut_op_U3d_U3d_U3d)(foldr1(f, t), reduce(lambda acc, x: f(x, acc), _coconut_where_elements_0(t)[::-1])))),  #914 (line in Coconut source)
        _law(  #916 (line in Coconut source)
            "null",  #917 (line in Coconut source)
            "null(t) == (not toList(t))",  #918 (line in Coconut source)
            [_coconut_where_of_ints_6,],  #919 (line in Coconut source)
            lambda t: (_coconut_op_U3d_U3d_U3d)(null(t), (not _coconut_where_elements_0(t)))),  #920 (line in Coconut source)
        _law(  #922 (line in Coconut source)
            "length",  #923 (line in Coconut source)
            "length(t) == len(toList(t))",  #924 (line in Coconut source)
            [_coconut_where_of_ints_6,],  #925 (line in Coconut source)
            lambda t: (_coconut_op_U3d_U3d_U3d)(length(t), len(_coconut_where_elements_0(t))))])  #926 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldableLaws)  #882 (line in Coconut source)


def traversableLaws(tp: Values) -> Laws:  #935 (line in Coconut source)
    """
    traversableLaws :: (Traversable f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #938 (line in Coconut source)
    _coconut_where_of_ints_7 = _holding(tp, int)  #980 (line in Coconut source)
    _coconut_where_logging_0 = lambda f: lambda x: writer((f(x), [x,]))  # an order that shows  #981 (line in Coconut source)
    _coconut_where_seen_0 = lambda m, t: _coconut_star_pipe(runWriter(m), lambda x, xs: (  #982 (line in Coconut source)
        asTypeOf(x, Just(t)), asTypeOf(xs, [])))  #983 (line in Coconut source)
    _coconut_where_maybe_0 = lambda x: nothing if x % 7 == 6 else Just(x)  #985 (line in Coconut source)


    # Types that hold two:


    return Laws("Traversable", [  #939 (line in Coconut source)
        _law("Naturality", "h(traverse(f, t)) == traverse(h .. f, t), for h = maybeToList", [_coconut_where_of_ints_7, _linear], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #940 (line in Coconut source)
            maybeToList(asTypeOf(traverse(_coconut_base_compose(_coconut_where_maybe_0, (_coconut_partial(fmap, f), 0, False)), t), Just(t))), (  #941 (line in Coconut source)
                asTypeOf(traverse(_coconut_base_compose(_coconut_where_maybe_0, (_coconut_partial(fmap, f), 0, False), (maybeToList, 0, False)), t), [t,]))))),  #942 (line in Coconut source)
        _law("Identity", "traverse(Identity, t) == Identity(t)", [_coconut_where_of_ints_7,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #945 (line in Coconut source)
            asTypeOf(traverse(Identity, t), Identity(t)), Identity(t)))),  #946 (line in Coconut source)
        _law(  #948 (line in Coconut source)
            "Composition",  #949 (line in Coconut source)
            "traverse(Compose .. fmap$(g) .. f, t) == Compose(fmap(traverse$(g), traverse(f, t)))",  #950 (line in Coconut source)
            [_coconut_where_of_ints_7, _linear], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #951 (line in Coconut source)
                _coconut_where_seen_0(  #952 (line in Coconut source)
                    asTypeOf(  #953 (line in Coconut source)
                        traverse(_coconut_base_compose(_coconut_where_logging_0(f), (_coconut_partial(fmap, _coconut_where_maybe_0), 0, False), (Compose, 0, False)), t),  #954 (line in Coconut source)
                        Compose(_coconut_where_logging_0(Just)(t))  #955 (line in Coconut source)
                    ).getCompose,  #956 (line in Coconut source)
                    t),  #957 (line in Coconut source)
                    _coconut_where_seen_0(fmap(  #960 (line in Coconut source)
                        _coconut_partial(traverse, _coconut_where_maybe_0),  #961 (line in Coconut source)
                        asTypeOf(traverse(_coconut_where_logging_0(f), t), _coconut_where_logging_0(ident)(t))),  #962 (line in Coconut source)
                    t)))),  #964 (line in Coconut source)
        _law("Sequence", "sequenceA(fmap(f, t)) == traverse(f, t)", [_coconut_where_of_ints_7,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #968 (line in Coconut source)
            asTypeOf(sequenceA(fmap(_coconut_where_maybe_0, t)), Just(t)),  #969 (line in Coconut source)
            asTypeOf(traverse(_coconut_where_maybe_0, t), Just(t))))),  #970 (line in Coconut source)
        _law("foldMap", "foldMap(f, t) == foldMapDefault(f, t)", [_coconut_where_of_ints_7,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #972 (line in Coconut source)
            asTypeOf(foldMap(lambda x: [x,], t), []),  #973 (line in Coconut source)
            asTypeOf(foldMapDefault(lambda x: [x,], t), [])))),  #974 (line in Coconut source)
        _law("fmap", "fmap(f, t) == fmapDefault(f, t)", [_coconut_where_of_ints_7, _quadratic], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #976 (line in Coconut source)
            fmap(f, t), fmapDefault(f, t))))])  #977 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversableLaws)  #935 (line in Coconut source)


def bifunctorLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #991 (line in Coconut source)
    """
    bifunctorLaws :: (Bifunctor f, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (f a b)) => proxy f -> Laws
    """  #994 (line in Coconut source)
    _coconut_where_of_ints_8 = _holding(tp, int, int)  #1018 (line in Coconut source)
    _coconut_where_same_6 = _comparing(observe)  #1019 (line in Coconut source)


    return Laws("Bifunctor", [  #995 (line in Coconut source)
        _law(  #996 (line in Coconut source)
            "Identity",  #997 (line in Coconut source)
            "bimap(ident, ident, m) == m",  #998 (line in Coconut source)
            [_coconut_where_of_ints_8,],  #999 (line in Coconut source)
            lambda m: _coconut_where_same_6(bimap(ident, ident, m), m, m)),  #1000 (line in Coconut source)
        _law(  #1002 (line in Coconut source)
            "First Identity",  #1003 (line in Coconut source)
            "first(ident, m) == m",  #1004 (line in Coconut source)
            [_coconut_where_of_ints_8,],  #1005 (line in Coconut source)
            lambda m: _coconut_where_same_6(first(ident, m), m, m)),  #1006 (line in Coconut source)
        _law(  #1008 (line in Coconut source)
            "Second Identity",  #1009 (line in Coconut source)
            "second(ident, m) == m",  #1010 (line in Coconut source)
            [_coconut_where_of_ints_8,],  #1011 (line in Coconut source)
            lambda m: _coconut_where_same_6(second(ident, m), m, m)),  #1012 (line in Coconut source)
        _law("Bifunctor Composition", "bimap(f, g, m) == first(f, second(g, m))", [_coconut_where_of_ints_8, _linear, _linear], lambda m, f, g:  #1014 (line in Coconut source)
            (_coconut_where_same_6(bimap(f, g, m), first(f, second(g, m)), m)))])  #1015 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifunctorLaws)  #991 (line in Coconut source)


def bifoldableLaws(tp: Values) -> Laws:  #1022 (line in Coconut source)
    """
    bifoldableLaws :: (Bifoldable f, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (f a b)) => proxy f -> Laws
    """  #1025 (line in Coconut source)
    _coconut_where_of_ints_9 = _holding(tp, int, int)  #1037 (line in Coconut source)


    return Laws("Bifoldable", [  #1026 (line in Coconut source)
        _law("BifoldMap Identity", "bifoldMap(f, g, t) == bifoldr(mappend .. f, mappend .. g, mempty, t)", [_coconut_where_of_ints_9,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #1027 (line in Coconut source)
            asTypeOf(bifoldMap(lambda x: [x,], lambda y: [y, y], t), []),  #1028 (line in Coconut source)
            bifoldr(lambda x, acc: [x, *acc], lambda y, acc: [y, y, *acc], [], t)))),  #1029 (line in Coconut source)
        _law("Bifold Identity", "bifold(bimap(f, g, t)) == bifoldMap(f, g, t)", [_coconut_where_of_ints_9,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #1031 (line in Coconut source)
            asTypeOf(bifold(bimap(lambda x: [x,], lambda y: [y, y], t)), []), (  #1032 (line in Coconut source)
                asTypeOf(bifoldMap(lambda x: [x,], lambda y: [y, y], t), [])))))])  #1033 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldableLaws)  #1022 (line in Coconut source)


def bitraversableLaws(tp: Values) -> Laws:  #1040 (line in Coconut source)
    """
    bitraversableLaws :: (Bitraversable f, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (f a b)) => proxy f -> Laws
    """  #1043 (line in Coconut source)
    _coconut_where_of_ints_10 = _holding(tp, int, int)  #1053 (line in Coconut source)
    _coconut_where_maybe_1 = lambda x: nothing if x % 7 == 6 else Just(x)  #1054 (line in Coconut source)


    return Laws("Bitraversable", [  #1044 (line in Coconut source)
        _law("Naturality", "bitraverse(h .. f, h .. g, t) == h(bitraverse(f, g, t)), for h = maybeToList", [_coconut_where_of_ints_10,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #1045 (line in Coconut source)
            asTypeOf(bitraverse(_coconut_base_compose(_coconut_where_maybe_1, (maybeToList, 0, False)), _coconut_base_compose(_coconut_where_maybe_1, (maybeToList, 0, False)), t), [t,]),  #1046 (line in Coconut source)
            maybeToList(asTypeOf(bitraverse(_coconut_where_maybe_1, _coconut_where_maybe_1, t), Just(t)))))),  #1047 (line in Coconut source)
        _law("Identity", "bitraverse(Identity, Identity, t) == Identity(t)", [_coconut_where_of_ints_10,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #1049 (line in Coconut source)
            asTypeOf(bitraverse(Identity, Identity, t), Identity(t)), Identity(t))))])  #1050 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraversableLaws)  #1040 (line in Coconut source)


def categoryLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any], identity: T.Any=ident) -> Laws:  #1057 (line in Coconut source)
    """
    categoryLaws :: (Category c, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (c a b)) => proxy c -> Laws
    -- given the category's identity, if it isn't a function
    """  #1061 (line in Coconut source)
    _coconut_where_same_7 = _comparing(observe)  #1073 (line in Coconut source)


    return Laws("Category", [  #1062 (line in Coconut source)
        _law(  #1063 (line in Coconut source)
            "Right Identity", "dot(f, id) == f", [tp,], lambda f: _coconut_where_same_7(dot(f, identity), f, f)),  #1064 (line in Coconut source)
        _law(  #1066 (line in Coconut source)
            "Left Identity", "dot(id, f) == f", [tp,], lambda f: _coconut_where_same_7(dot(identity, f), f, f)),  #1067 (line in Coconut source)
        _law("Associativity", "dot(f, dot(g, h)) == dot(dot(f, g), h)", [tp,] * 3, lambda f, g, h:  #1069 (line in Coconut source)
            (_coconut_where_same_7(dot(f, dot(g, h)), dot(dot(f, g), h), f)))])  #1070 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(categoryLaws)  #1057 (line in Coconut source)


def commutativeCategoryLaws(  #1076 (line in Coconut source)
    tp: Values,  #1077 (line in Coconut source)
    observe: _coconut.typing.Callable[[T.Any], T.Any],  #1078 (line in Coconut source)
    identity: T.Any=ident  #1079 (line in Coconut source)
    ) -> Laws:  #1080 (line in Coconut source)
    """
    commutativeCategoryLaws :: (Category c, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (c a b)) => proxy c -> Laws
    """  #1083 (line in Coconut source)
    return Laws("Commutative Category", [  #1084 (line in Coconut source)
        *categoryLaws(tp, observe, identity).lawsProperties,  #1085 (line in Coconut source)
        _law(  #1086 (line in Coconut source)
            "Commutative",  #1087 (line in Coconut source)
            "dot(f, g) == dot(g, f)",  #1088 (line in Coconut source)
            [tp,] * 2,  #1089 (line in Coconut source)
            lambda f, g: _comparing(observe)(dot(f, g), dot(g, f), f))])  #1090 (line in Coconut source)


# Checking them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeCategoryLaws)  #1076 (line in Coconut source)


@_coconut_tco  #1098 (line in Coconut source)
def lawsCheck(laws: Laws) -> IO[Unit]:  #1098 (line in Coconut source)
    """
    lawsCheck :: Laws -> IO ()
    -- runs quickCheck on each law
    """  #1102 (line in Coconut source)

    def check() -> Unit:  #1104 (line in Coconut source)
        consume(  #1105 (line in Coconut source)
            (_check_law(laws, name, prop, quickCheck)  #1106 (line in Coconut source)
            for name, prop in laws.lawsProperties))  #1107 (line in Coconut source)
        return ()  #1109 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"Unit": lambda: Unit})  #1104 (line in Coconut source)


    return _coconut_tail_call_of(IO)(check)  #1111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lawsCheck)  #1098 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #1114 (line in Coconut source)

@_coconut_tco  #1115 (line in Coconut source)
def _check_law(laws: Laws, name: str, prop: Property, check: _coconut.typing.Callable[[Property], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #1114 (line in Coconut source)
    print(f"{laws.lawsTypeclass}: {name}", end=" ", flush=True)  #1115 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(check(prop))  #1116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_law)  #1114 (line in Coconut source)


@_coconut_tco  #1119 (line in Coconut source)
def lawsCheckOne(tp: Values, laws: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], Laws])]) -> IO[Unit]:  #1119 (line in Coconut source)
    """
    lawsCheckOne :: Proxy a -> [Proxy a -> Laws] -> IO ()
    -- checks the laws of several classes for one type
    """  #1123 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (consume((unIO(lawsCheck(of(tp))) for of in laws)), ())[1])  #1124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lawsCheckOne)  #1119 (line in Coconut source)


@_coconut_tco  #1127 (line in Coconut source)
def lawsCheckMany(types: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Laws]])]) -> IO[Unit]:  #1127 (line in Coconut source)
    """
    lawsCheckMany :: [(String, [Laws])] -> IO ()
    -- checks the laws of several types, with their names, and exits with a failure if any don't hold
    """  #1131 (line in Coconut source)

    def check_type(name: str, all_laws: _coconut.typing.Sequence[Laws]) -> T.List[bool]:  #1133 (line in Coconut source)
        line = "-" * (len(name) + 6)  #1134 (line in Coconut source)
        print(line, f"-- {name} --", line, sep="\n")  #1135 (line in Coconut source)
        return [  #1136 (line in Coconut source)
            isSuccess(_check_law(laws, law, prop, quickCheckResult))  #1137 (line in Coconut source)
            for laws in all_laws  #1138 (line in Coconut source)
            for law, prop in laws.lawsProperties]  #1139 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_type, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Laws": lambda: Laws, "T": lambda: T, "bool": lambda: bool})  #1133 (line in Coconut source)


    @_coconut_tco  #1142 (line in Coconut source)
    def check() -> Unit:  #1142 (line in Coconut source)
        print("Testing properties for common typeclasses")  #1143 (line in Coconut source)
        succeeded = [ok for name, all_laws in types for ok in check_type(name, all_laws)]  #1144 (line in Coconut source)
        print(  #1145 (line in Coconut source)
            "\nAll tests succeeded" if all(succeeded) else "\nOne or more tests failed")  #1146 (line in Coconut source)
        if all(succeeded):  #1148 (line in Coconut source)
            return ()  #1148 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(exitFailure)  #1148 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"Unit": lambda: Unit})  #1142 (line in Coconut source)


    return _coconut_tail_call_of(IO)(check)  #1150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lawsCheckMany)  #1127 (line in Coconut source)


def assertLaws(*all_laws: Laws, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #1153 (line in Coconut source)
    """
    Checks laws in a test: it raises an AssertionError that says which one
    doesn't hold, and for what. (Not in quickcheck-classes.)
    """  #1157 (line in Coconut source)
    consume(  #1158 (line in Coconut source)
        (assertProperty(counterexample(f"{laws.lawsTypeclass}: {name}", prop), args)  #1159 (line in Coconut source)
        for laws in all_laws for name, prop in laws.lawsProperties))  #1160 (line in Coconut source)
    return ()  #1162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertLaws)  #1153 (line in Coconut source)


__all__ = [  #1165 (line in Coconut source)
    "Laws",  #1166 (line in Coconut source)
    "Values",  #1167 (line in Coconut source)
    "Linear",  #1168 (line in Coconut source)
    "Quadratic",  #1169 (line in Coconut source)
    "LinearTwo",  #1170 (line in Coconut source)
    "eqLaws",  #1171 (line in Coconut source)
    "substitutiveEqLaws",  #1172 (line in Coconut source)
    "ordLaws",  #1173 (line in Coconut source)
    "semigroupLaws",  #1174 (line in Coconut source)
    "commutativeSemigroupLaws",  #1175 (line in Coconut source)
    "idempotentSemigroupLaws",  #1176 (line in Coconut source)
    "rectangularBandSemigroupLaws",  #1177 (line in Coconut source)
    "exponentialSemigroupLaws",  #1178 (line in Coconut source)
    "monoidLaws",  #1179 (line in Coconut source)
    "commutativeMonoidLaws",  #1180 (line in Coconut source)
    "semigroupMonoidLaws",  #1181 (line in Coconut source)
    "showLaws",  #1182 (line in Coconut source)
    "showReadLaws",  #1183 (line in Coconut source)
    "ixLaws",  #1184 (line in Coconut source)
    "isListLaws",  #1185 (line in Coconut source)
    "enumLaws",  #1186 (line in Coconut source)
    "boundedEnumLaws",  #1187 (line in Coconut source)
    "numLaws",  #1188 (line in Coconut source)
    "integralLaws",  #1189 (line in Coconut source)
    "bitsLaws",  #1190 (line in Coconut source)
    "functorLaws",  #1191 (line in Coconut source)
    "applicativeLaws",  #1192 (line in Coconut source)
    "monadLaws",  #1193 (line in Coconut source)
    "alternativeLaws",  #1194 (line in Coconut source)
    "monadPlusLaws",  #1195 (line in Coconut source)
    "monadFailLaws",  #1196 (line in Coconut source)
    "monadZipLaws",  #1197 (line in Coconut source)
    "contravariantLaws",  #1198 (line in Coconut source)
    "foldableLaws",  #1199 (line in Coconut source)
    "traversableLaws",  #1200 (line in Coconut source)
    "bifunctorLaws",  #1201 (line in Coconut source)
    "bifoldableLaws",  #1202 (line in Coconut source)
    "bitraversableLaws",  #1203 (line in Coconut source)
    "categoryLaws",  #1204 (line in Coconut source)
    "commutativeCategoryLaws",  #1205 (line in Coconut source)
    "lawsCheck",  #1206 (line in Coconut source)
    "lawsCheckOne",  #1207 (line in Coconut source)
    "lawsCheckMany",  #1208 (line in Coconut source)
    "assertLaws"]  #1209 (line in Coconut source)
