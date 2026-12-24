#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd58cc83b

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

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
from prelude.base.enum import maxBound  #23 (line in Coconut source)
from prelude.base.enum import minBound  #23 (line in Coconut source)
from prelude.base.enum import pred  #23 (line in Coconut source)
from prelude.base.enum import succ  #23 (line in Coconut source)
from prelude.base.foldable import foldMap  #24 (line in Coconut source)
from prelude.base.foldable import foldl  #24 (line in Coconut source)
from prelude.base.foldable import foldl1  #24 (line in Coconut source)
from prelude.base.foldable import foldr  #24 (line in Coconut source)
from prelude.base.foldable import foldr1  #24 (line in Coconut source)
from prelude.base.foldable import length  #24 (line in Coconut source)
from prelude.base.foldable import null  #24 (line in Coconut source)
from prelude.base.foldable import sequenceA  #24 (line in Coconut source)
from prelude.base.foldable import toList  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #24 (line in Coconut source)
from prelude.base.io import IO  #27 (line in Coconut source)
from prelude.base.io import unIO  #27 (line in Coconut source)
from prelude.base.num import abs  #28 (line in Coconut source)
from prelude.base.num import div  #28 (line in Coconut source)
from prelude.base.num import divMod  #28 (line in Coconut source)
from prelude.base.num import mod  #28 (line in Coconut source)
from prelude.base.num import negate  #28 (line in Coconut source)
from prelude.base.num import quot  #28 (line in Coconut source)
from prelude.base.num import quotRem  #28 (line in Coconut source)
from prelude.base.num import rem  #28 (line in Coconut source)
from prelude.base.num import signum  #28 (line in Coconut source)
from prelude.base.show import show  #29 (line in Coconut source)
from prelude.base.show import showList  #29 (line in Coconut source)
from prelude.base.show import showsPrec  #29 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.base.types import Unit  #30 (line in Coconut source)
from prelude.Control.Category import dot  #31 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #32 (line in Coconut source)
from prelude.Control.Monad.Writer import writer  #32 (line in Coconut source)
from prelude.Control.Monad.Zip import mzip  #33 (line in Coconut source)
from prelude.Data.Bifoldable import bifold  #34 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldMap  #34 (line in Coconut source)
from prelude.Data.Bifoldable import bifoldr  #34 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #35 (line in Coconut source)
from prelude.Data.Bifunctor import first  #35 (line in Coconut source)
from prelude.Data.Bifunctor import second  #35 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #36 (line in Coconut source)
from prelude.Data.Bits import bit  #37 (line in Coconut source)
from prelude.Data.Bits import clearBit  #37 (line in Coconut source)
from prelude.Data.Bits import complement  #37 (line in Coconut source)
from prelude.Data.Bits import complementBit  #37 (line in Coconut source)
from prelude.Data.Bits import countLeadingZeros  #37 (line in Coconut source)
from prelude.Data.Bits import countTrailingZeros  #37 (line in Coconut source)
from prelude.Data.Bits import finiteBitSize  #37 (line in Coconut source)
from prelude.Data.Bits import popCount  #37 (line in Coconut source)
from prelude.Data.Bits import rotateL  #37 (line in Coconut source)
from prelude.Data.Bits import rotateR  #37 (line in Coconut source)
from prelude.Data.Bits import setBit  #37 (line in Coconut source)
from prelude.Data.Bits import shiftL  #37 (line in Coconut source)
from prelude.Data.Bits import shiftR  #37 (line in Coconut source)
from prelude.Data.Bits import testBit  #37 (line in Coconut source)
from prelude.Data.Bits import xor  #37 (line in Coconut source)
from prelude.Data.Foldable import fold  #41 (line in Coconut source)
from prelude.Data.Foldable import foldl_  #41 (line in Coconut source)
from prelude.Data.Foldable import foldr_  #41 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #42 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #43 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #44 (line in Coconut source)
from prelude.Data.Ix import inRange  #45 (line in Coconut source)
from prelude.Data.Ix import index  #45 (line in Coconut source)
from prelude.Data.Ix import range_ as _ix_range  #45 (line in Coconut source)
from prelude.Data.Ix import rangeSize  #45 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #46 (line in Coconut source)
from prelude.Data.Semigroup import sconcat  #47 (line in Coconut source)
from prelude.Data.Traversable import fmapDefault  #48 (line in Coconut source)
from prelude.Data.Traversable import foldMapDefault  #48 (line in Coconut source)
from prelude.GHC.Exts import fromList  #49 (line in Coconut source)
from prelude.GHC.Exts import fromListN  #49 (line in Coconut source)
from prelude.System.Exit import exitFailure  #50 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #51 (line in Coconut source)
from prelude.Test.QuickCheck import Args  #51 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #51 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #51 (line in Coconut source)
from prelude.Test.QuickCheck import counterexample  #51 (line in Coconut source)
from prelude.Test.QuickCheck import forAllShrink  #51 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #51 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #51 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #51 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheck  #51 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #51 (line in Coconut source)
from prelude.Test.QuickCheck import shrink  #51 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #51 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #51 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3d  #55 (line in Coconut source)
from prelude.Test.QuickCheck import _coconut_op_U3d_U3d_U3e  #55 (line in Coconut source)
from prelude.Text.Read import readMaybe  #56 (line in Coconut source)
from prelude.typevars import TypeForm  #57 (line in Coconut source)
from prelude.util import type_parts  #58 (line in Coconut source)


class Laws(_coconut.typing.NamedTuple("Laws", [("lawsTypeclass", 'str'), ("lawsProperties", 'T.List[(_coconut.typing.Tuple[str, Property])]')])):  #61 (line in Coconut source)
    """
    data Laws = Laws { lawsTypeclass :: String, lawsProperties :: [(String, Property)] }
    -- the laws of a type class, for one type
    """  #65 (line in Coconut source)


# Properties of values whose types are only known at runtime:


    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('lawsTypeclass', 'lawsProperties')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        lawsTypeclass: str  #61 (line in Coconut source)
        lawsProperties: T.List[(_coconut.typing.Tuple[str, Property])]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lawsTypeclass, lawsProperties,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lawsTypeclass', 'lawsProperties'))  #61 (line in Coconut source)

if TYPE_CHECKING:  #71 (line in Coconut source)
    Values = _coconut.TypeAliasType("Values", '_coconut.typing.Union[TypeForm[T.Any], Gen[T.Any]]')  # type: _coconut.typing.TypeAlias  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    Values = _coconut_type_alias('Values', '_coconut.typing.Union[TypeForm[T.Any], Gen[T.Any]]', _coconut.globals())  #71 (line in Coconut source)



if TYPE_CHECKING:  #74 (line in Coconut source)
    def _generated(tp: Values) -> (_coconut.typing.Tuple[Gen[T.Any], _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]]):  #74 (line in Coconut source)
        """A generator of a type's values, and what they shrink to."""  #74 (line in Coconut source)

        if (isinstance)(tp, Gen):  #77 (line in Coconut source)
            return (tp, const(()))  #77 (line in Coconut source)
        return (arbitrary(tp), _coconut_partial(shrink, tp))  #78 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'Values', "return": '(_coconut.typing.Tuple[Gen[T.Any], _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]]])'})  #74 (line in Coconut source)
    def _generated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """A generator of a type's values, and what they shrink to."""  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #77 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #77 (line in Coconut source)
                if (isinstance)(tp, Gen):  #77 (line in Coconut source)

                    return (tp, const(()))  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_0 = False  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #78 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #78 (line in Coconut source)

                return (arbitrary(tp), _coconut_partial(shrink, tp))  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _generated:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _for_all(types: _coconut.typing.Sequence[Values], func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #81 (line in Coconut source)
        """A property of a function of values of each of these types."""  #81 (line in Coconut source)

        if _coconut.isinstance(types, _coconut.abc.Sequence) and not _coconut.isinstance(types, (_coconut.str, _coconut.bytes)) and _coconut.len(types) == 0:  #84 (line in Coconut source)
            return func()  #84 (line in Coconut source)
        _coconut_case_item_0 = types  #85 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #85 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #85 (line in Coconut source)
            tp = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
            _coconut_case_types_0 = _coconut.list(_coconut_case_item_0)[1:]  #85 (line in Coconut source)
            return forAllShrink(*_generated(tp), lambda x: _for_all(_coconut_case_types_0, _coconut_partial(func, x)))  #85 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('1 types, func', {"types": '_coconut.typing.Sequence[Values]', "func": '_coconut.typing.Callable[..., T.Any]', "return": 'T.Any'})  #82 (line in Coconut source)
    def _for_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """A property of a function of values of each of these types."""  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #84 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 0):  #84 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                func = _coconut_match_set_name_func  #84 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #84 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _for_all:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)

                return _coconut_tail_call_of(func)()  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #85 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_args[0])  #85 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #85 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_4) >= 1:  #85 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_4[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #85 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4[1:]  #85 (line in Coconut source)
                        _coconut_match_set_name_types = _coconut_match_temp_6  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #85 (line in Coconut source)
                types = _coconut_match_set_name_types  #85 (line in Coconut source)
                func = _coconut_match_set_name_func  #85 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #85 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _for_all:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)

                return _coconut_tail_call_of(forAllShrink)(*_generated(tp), lambda x: _for_all(types, _coconut_partial(func, x)))  #85 (line in Coconut source)



        if _coconut_match_check_1 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _for_all:', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




@_coconut_tco  #88 (line in Coconut source)
def _small(tp: Values) -> Gen[T.Any]:  #88 (line in Coconut source)
    """Smaller values, for laws that combine every element of one with every element of another."""  #89 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: _generated(tp)[0].run(n // 16 + 1, r))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_small)  #88 (line in Coconut source)


def _law(name: str, text: str, types: _coconut.typing.Sequence[Values], func: _coconut.typing.Callable[..., T.Any]) -> (_coconut.typing.Tuple[str, Property]):  #93 (line in Coconut source)
    return (name, counterexample(text, _for_all(types, func)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_law)  #93 (line in Coconut source)


def _holding(tp: Values, *contents: T.Any) -> Values:  #97 (line in Coconut source)
    """A type that holds others, with ints if it isn't said what it holds."""  #98 (line in Coconut source)
    if (isinstance)(tp, Gen) or T.get_args(tp):  #99 (line in Coconut source)
        return tp  #100 (line in Coconut source)
    if tp is tuple:  #101 (line in Coconut source)
        return T.Tuple[int, ...]  #102 (line in Coconut source)
    try:  #103 (line in Coconut source)
        return T.cast(T.Any, tp)[contents[0] if len(contents) == 1 else contents]  #104 (line in Coconut source)
    except TypeError:  #105 (line in Coconut source)
        return tp  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holding)  #97 (line in Coconut source)


def _comparing(observe: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any, T.Any, T.Any], Property]:  #109 (line in Coconut source)
    """Whether two values are the same, whose type might only be known from another's."""  #110 (line in Coconut source)
    return lambda x, y, like: (_coconut_op_U3d_U3d_U3d)(observe(asTypeOf(x, like)), observe(asTypeOf(y, like)))  #111 (line in Coconut source)


# Functions that can be shown:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparing)  #109 (line in Coconut source)


class Linear(_coconut.typing.NamedTuple("Linear", [("a", 'int'), ("b", 'int')])):  #117 (line in Coconut source)
    """The function x => a * x + b."""  #118 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('a', 'b')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        a: int  #117 (line in Coconut source)
        b: int  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

    def __call__(self, x: T.Any) -> T.Any:  #119 (line in Coconut source)
        return self.a * x + self.b  #119 (line in Coconut source)


    def __show__(self) -> str:  #121 (line in Coconut source)
        return f"(x => {self.a} * x + {self.b})"  #121 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #121 (line in Coconut source)

class Quadratic(_coconut.typing.NamedTuple("Quadratic", [("a", 'int'), ("b", 'int'), ("c", 'int')])):  #124 (line in Coconut source)
    """The function x => a * x ** 2 + b * x + c."""  #125 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('a', 'b', 'c')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        a: int  #124 (line in Coconut source)
        b: int  #124 (line in Coconut source)
        c: int  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b, c,) = _coconut.data_field_getters(3)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)

    def __call__(self, x: T.Any) -> T.Any:  #126 (line in Coconut source)
        return self.a * x**2 + self.b * x + self.c  #126 (line in Coconut source)


    def __show__(self) -> str:  #128 (line in Coconut source)
        return f"(x => {self.a} * x ** 2 + {self.b} * x + {self.c})"  #128 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b', 'c'))  #128 (line in Coconut source)

class LinearTwo(_coconut.typing.NamedTuple("LinearTwo", [("a", 'int'), ("b", 'int')])):  #131 (line in Coconut source)
    """The function (x, y) => a * x + b * y."""  #132 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('a', 'b')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        a: int  #131 (line in Coconut source)
        b: int  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)

    def __call__(self, x: T.Any, y: T.Any) -> T.Any:  #133 (line in Coconut source)
        return self.a * x + self.b * y  #133 (line in Coconut source)


    def __show__(self) -> str:  #135 (line in Coconut source)
        return f"((x, y) => {self.a} * x + {self.b} * y)"  #135 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #135 (line in Coconut source)

class _Effect(_coconut.typing.NamedTuple("_Effect", [("odd", 'T.Any'), ("even", 'T.Any')])):  #138 (line in Coconut source)
    """A function from an int to one of two actions, whose result has the int added to it."""  #139 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('odd', 'even')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        odd: T.Any  #138 (line in Coconut source)
        even: T.Any  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (odd, even,) = _coconut.data_field_getters(2)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)

    @_coconut_tco  #140 (line in Coconut source)
    def __call__(self, x: int) -> T.Any:  #140 (line in Coconut source)
        return _coconut_tail_call_of(fmap)((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), self.odd if x % 2 else self.even)  #140 (line in Coconut source)


    def __show__(self) -> str:  #142 (line in Coconut source)
        return f"(x => fmap(.+x, {show(self.odd)} if x % 2 else {show(self.even)}))"  #142 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('odd', 'even'))  #142 (line in Coconut source)

_int: Gen[int] = arbitrary(int)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)

_coefficient = choose((0, 9))  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _functions(con: _coconut.typing.Callable[..., T.Any], size: int) -> Gen[T.Any]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda ks: con(*ks), vectorOf(size, _coefficient))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_functions)  #150 (line in Coconut source)


_linear = _functions(Linear, 2)  #153 (line in Coconut source)
_quadratic = _functions(Quadratic, 3)  #154 (line in Coconut source)
_linear_two = _functions(LinearTwo, 2)  #155 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _effects(actions: Values) -> Gen[T.Any]:  #158 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda ms: _Effect(*ms), vectorOf(2, _generated(actions)[0]))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_effects)  #158 (line in Coconut source)


def _squaring(n: int) -> _coconut.typing.Callable[[int], int]:  #161 (line in Coconut source)
    """The function that an int stands for, where a type should hold functions."""  #162 (line in Coconut source)
    return lambda x: n * x * x + x + n  #163 (line in Coconut source)


# Eq and Ord:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_squaring)  #161 (line in Coconut source)


def eqLaws(tp: Values) -> Laws:  #169 (line in Coconut source)
    """
    eqLaws :: (Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #172 (line in Coconut source)
    return Laws("Eq", [  #173 (line in Coconut source)
        _law("Transitive", "a == b implies (a == c) == (b == c)", [tp,] * 3, lambda a, b, c: (  #174 (line in Coconut source)
            (a == c) is (a == b and b == c) if a == b or b == c else True)),  #175 (line in Coconut source)
        _law("Symmetric", "a == b implies b == a", [tp,] * 2, lambda a, b: (a == b) is (b == a)),  #177 (line in Coconut source)
        _law("Reflexive", "a == a", [tp,], lambda a: a == a),  #178 (line in Coconut source)
        _law("Negation", "(a != b) == (not a == b)", [tp,] * 2, lambda a, b: (a != b) is not (a == b))])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqLaws)  #169 (line in Coconut source)


def substitutiveEqLaws(tp: Values, *funcs: _coconut.typing.Callable[[T.Any], T.Any]) -> Laws:  #183 (line in Coconut source)
    """
    substitutiveEqLaws :: (Eq a, Arbitrary a, CoArbitrary a, Function a, Show a) => Proxy a -> Laws
    -- that functions (hash and show, if none are given) are the same on equal values
    """  #187 (line in Coconut source)
    return Laws("Eq", [  #188 (line in Coconut source)
        _law("Substitutivity", "a == b implies f(a) == f(b)", [tp,] * 2, lambda a, b: (  #189 (line in Coconut source)
            a != b or all((f(a) == f(b) for f in (funcs or (hash, show)))))),])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substitutiveEqLaws)  #183 (line in Coconut source)


def ordLaws(tp: Values) -> Laws:  #195 (line in Coconut source)
    """
    ordLaws :: (Ord a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #198 (line in Coconut source)
    return Laws("Ord", [  #199 (line in Coconut source)
        _law("Antisymmetry", "a <= b and b <= a if and only if a == b", [tp,] * 2, lambda a, b: (  #200 (line in Coconut source)
            (a <= b and b <= a) is (a == b))),  #201 (line in Coconut source)
        _law("Transitivity", "a <= b and b <= c implies a <= c", [tp,] * 3, lambda a, b, c: (  #203 (line in Coconut source)
            a <= c if a <= b and b <= c else True)),  #204 (line in Coconut source)
        _law("Totality", "a <= b or b <= a", [tp,] * 2, lambda a, b: a <= b or b <= a),  #206 (line in Coconut source)
        _law("Comparisons", "<, >, and >= agree with <=", [tp,] * 2, lambda a, b: (  #207 (line in Coconut source)
            (a < b) is not (b <= a) and (a > b) is (b < a) and (a >= b) is (b <= a)))])  #208 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordLaws)  #195 (line in Coconut source)


_associative: (_coconut.typing.Tuple[str, str]) = ("Associative", "mappend(a, mappend(b, c)) == mappend(mappend(a, b), c)")  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)

_commutative: (_coconut.typing.Tuple[str, str]) = ("Commutative", "mappend(a, b) == mappend(b, a)")  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _is_associative(a: T.Any, b: T.Any, c: T.Any) -> Property:  #221 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3d_U3d_U3d))(mappend(a, mappend(b, c)), mappend(mappend(a, b), c))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_associative)  #221 (line in Coconut source)


def semigroupLaws(tp: Values) -> Laws:  #225 (line in Coconut source)
    """
    semigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #228 (line in Coconut source)
    return Laws("Semigroup", [  #229 (line in Coconut source)
        _law(*_associative, [tp,] * 3, _is_associative),  #230 (line in Coconut source)
        _law(  #231 (line in Coconut source)
            "Concatenation",  #232 (line in Coconut source)
            "sconcat(xs) == foldr1(mappend, xs)",  #233 (line in Coconut source)
            [_some(tp),],  #234 (line in Coconut source)
            lambda xs: (_coconut_op_U3d_U3d_U3d)(sconcat(xs), foldr1(mappend, xs))),  #235 (line in Coconut source)
        _law("Times", "stimes(n, a) == foldr1(mappend, [a] * n)", [choose((1, 5)), tp], lambda n, a: ((_coconut_op_U3d_U3d_U3d)(  #237 (line in Coconut source)
            stimes(n, a), foldr1(mappend, [a,] * n))))])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semigroupLaws)  #225 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def _some(tp: Values) -> Gen[T.List[T.Any]]:  #243 (line in Coconut source)
    return _coconut_tail_call_of(choose((1, 5)).__bind__)(lambda n: vectorOf(n, _generated(tp)[0]))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #243 (line in Coconut source)


def commutativeSemigroupLaws(tp: Values) -> Laws:  #246 (line in Coconut source)
    """
    commutativeSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #249 (line in Coconut source)
    return Laws("Commutative Semigroup", [_law(*_commutative, [tp,] * 2, lambda a, b: (_coconut_op_U3d_U3d_U3d)(mappend(a, b), mappend(b, a))),])  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeSemigroupLaws)  #246 (line in Coconut source)


def idempotentSemigroupLaws(tp: Values) -> Laws:  #253 (line in Coconut source)
    """
    idempotentSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #256 (line in Coconut source)
    return Laws("Idempotent Semigroup", [_law("Idempotent", "mappend(a, a) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(mappend(a, a), a)),])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idempotentSemigroupLaws)  #253 (line in Coconut source)


def rectangularBandSemigroupLaws(tp: Values) -> Laws:  #260 (line in Coconut source)
    """
    rectangularBandSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #263 (line in Coconut source)
    return Laws("Rectangular Band Semigroup", [  #264 (line in Coconut source)
        _law(  #265 (line in Coconut source)
            "Rectangular Band", "mappend(a, mappend(b, a)) == a", [tp,] * 2, lambda a, b: (_coconut_op_U3d_U3d_U3d)(mappend(a, mappend(b, a)), a)),])  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rectangularBandSemigroupLaws)  #260 (line in Coconut source)


def exponentialSemigroupLaws(tp: Values) -> Laws:  #271 (line in Coconut source)
    """
    exponentialSemigroupLaws :: (Semigroup a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #274 (line in Coconut source)
    return Laws("Exponential Semigroup", [  #275 (line in Coconut source)
        _law(  #276 (line in Coconut source)
            "Exponential", "stimes(n, mappend(a, b)) == mappend(stimes(n, a), stimes(n, b))", [choose((1, 5)), tp, tp],  #277 (line in Coconut source)
            lambda n, a, b: (_coconut_op_U3d_U3d_U3d)(stimes(n, mappend(a, b)), mappend(stimes(n, a), stimes(n, b)))),])  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialSemigroupLaws)  #271 (line in Coconut source)


def monoidLaws(tp: Values) -> Laws:  #283 (line in Coconut source)
    """
    monoidLaws :: (Monoid a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #286 (line in Coconut source)
    return Laws("Monoid", [  #287 (line in Coconut source)
        _law(*_associative, [tp,] * 3, _is_associative),  #288 (line in Coconut source)
        _law("Left Identity", "mappend(mempty, a) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(mappend(asTypeOf(mempty, a), a), a)),  #289 (line in Coconut source)
        _law("Right Identity", "mappend(a, mempty) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(mappend(a, asTypeOf(mempty, a)), a)),  #290 (line in Coconut source)
        _law("Concatenation", "mconcat(xs) == foldr(mappend, mempty, xs)", [_some(tp),], lambda xs: ((_coconut_op_U3d_U3d_U3d)(  #291 (line in Coconut source)
            mconcat(xs), foldr(mappend, mempty, xs))))])  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monoidLaws)  #283 (line in Coconut source)


def commutativeMonoidLaws(tp: Values) -> Laws:  #297 (line in Coconut source)
    """
    commutativeMonoidLaws :: (Monoid a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #300 (line in Coconut source)
    return Laws("Commutative Monoid", commutativeSemigroupLaws(tp).lawsProperties)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeMonoidLaws)  #297 (line in Coconut source)


def semigroupMonoidLaws(tp: Values) -> Laws:  #304 (line in Coconut source)
    """
    semigroupMonoidLaws :: (Semigroup a, Monoid a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #307 (line in Coconut source)
    return Laws("Semigroup/Monoid", [  #308 (line in Coconut source)
        _law("sconcat", "sconcat([x, *xs]) == mconcat([x, *xs])", [tp, _some(tp)], lambda x, xs: ((_coconut_op_U3d_U3d_U3d)(  #309 (line in Coconut source)
            sconcat([x, *xs]), mconcat([x, *xs])))),])  #310 (line in Coconut source)


# Show, Read, Enum, Bounded, Ix, and IsList:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semigroupMonoidLaws)  #304 (line in Coconut source)


def showLaws(tp: Values) -> Laws:  #318 (line in Coconut source)
    """
    showLaws :: (Show a, Arbitrary a) => Proxy a -> Laws
    """  #321 (line in Coconut source)
    return Laws("Show", [  #322 (line in Coconut source)
        _law("Show", "show(a) == showsPrec(0, a)(\"\")", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(show(a), showsPrec(0, a)(""))),  #323 (line in Coconut source)
        _law("Equivariance: showsPrec", "showsPrec(d, a)(r) + s == showsPrec(d, a)(r + s)", [choose((0, 11)), tp, str, str], (  #324 (line in Coconut source)
            lambda d, a, r, s: (_coconut_op_U3d_U3d_U3d)(showsPrec(d, a)(r) + s, showsPrec(d, a)(r + s)))),  #325 (line in Coconut source)
        _law("Equivariance: showList", "showList(xs)(r) + s == showList(xs)(r + s)", [_some(tp), str, str], lambda xs, r, s: ((_coconut_op_U3d_U3d_U3d)(  #327 (line in Coconut source)
            showList(xs)(r) + s, showList(xs)(r + s))))])  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLaws)  #318 (line in Coconut source)


def showReadLaws(tp: Values) -> Laws:  #333 (line in Coconut source)
    """
    showReadLaws :: (Show a, Read a, Eq a, Arbitrary a) => Proxy a -> Laws
    """  #336 (line in Coconut source)
    _coconut_where_readAs_0 = _coconut_complex_partial(readMaybe, {1: tp if not (isinstance)(tp, Gen) else None}, 2, ())  #346 (line in Coconut source)


    return Laws("Show/Read", [  #337 (line in Coconut source)
        _law("Partial Isomorphism: show/read", "readMaybe(show(a), tp) == Just(a)", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(_coconut_where_readAs_0(show(a)), Just(a))),  #338 (line in Coconut source)
        _law("Partial Isomorphism: show/read with initial space", "readMaybe(' ' + show(a), tp) == Just(a)", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3d)(  #339 (line in Coconut source)
            _coconut_where_readAs_0(" " + show(a)), Just(a)))),  #340 (line in Coconut source)
        _law("Partial Isomorphism: in a list", "readMaybe(show([a, b]), list[tp]) == Just([a, b])", [tp,] * 2, lambda a, b: ((_coconut_op_U3d_U3d_U3d)(  #342 (line in Coconut source)
            readMaybe(show([a, b]), T.cast(T.Any, T.List)[tp] if not (isinstance)(tp, Gen) else None), Just([a, b]))))])  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showReadLaws)  #333 (line in Coconut source)


def ixLaws(tp: Values) -> Laws:  #349 (line in Coconut source)
    """
    ixLaws :: (Ix a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #352 (line in Coconut source)
    _coconut_where_between_0 = lambda name, text, types, func: (  #367 (line in Coconut source)
        _law(name, "for l <= u, " + text, [tp, tp, *types], lambda l, u, *others: ((_coconut_op_U3d_U3d_U3e)(  #368 (line in Coconut source)
            (l <= u and rangeSize((l, u)) < 100), (lambda: func(l, u, *others))))))  #369 (line in Coconut source)


    return Laws("Ix", [  #353 (line in Coconut source)
        _coconut_where_between_0("InRange", "inRange((l, u), i) == (i in range((l, u)))", [tp,], lambda l, u, i: ((_coconut_op_U3d_U3d_U3d)(  #354 (line in Coconut source)
            inRange((l, u), i), (i in list(_ix_range((l, u))))))),  #355 (line in Coconut source)
        _coconut_where_between_0("RangeIndex", "for i in range, range((l, u))[index((l, u), i)] == i", [], lambda l, u: ((_coconut_op_U3d_U3d_U3d)(  #357 (line in Coconut source)
            [list(_ix_range((l, u)))[index((l, u), i)] for i in _ix_range((l, u))], list(_ix_range((l, u)))))),  #358 (line in Coconut source)
        _coconut_where_between_0("MapIndexRange", "map(index((l, u)), range((l, u))) == [0, ..., rangeSize((l, u)) - 1]", [], lambda l, u: ((_coconut_op_U3d_U3d_U3d)(  #360 (line in Coconut source)
            [index((l, u), i) for i in _ix_range((l, u))], list(range(rangeSize((l, u))))))),  #361 (line in Coconut source)
        _coconut_where_between_0("RangeSize", "rangeSize((l, u)) == length(range((l, u)))", [], lambda l, u: ((_coconut_op_U3d_U3d_U3d)(  #363 (line in Coconut source)
            rangeSize((l, u)), len(list(_ix_range((l, u)))))))])  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixLaws)  #349 (line in Coconut source)


def isListLaws(tp: T.Any) -> Laws:  #374 (line in Coconut source)
    """
    isListLaws :: (IsList a, Show a, Show (Item a), Arbitrary a, Arbitrary (Item a), Eq a) => Proxy a -> Laws
    -- for a type that fromList and toList convert, given with its elements' type (Seq[int])
    """  #378 (line in Coconut source)
    _coconut_where_origin_0, (_coconut_where_elem_0,) = type_parts(tp)  #385 (line in Coconut source)


    return Laws("IsList", [  #379 (line in Coconut source)
        _law("Partial Isomorphism", "fromList(toList(xs)) == xs", [tp,], lambda xs: (_coconut_op_U3d_U3d_U3d)(fromList(_coconut_where_origin_0, toList(xs)), xs)),  #380 (line in Coconut source)
        _law("Length Preservation", "fromList(xs) == fromListN(len(xs), xs)", [_some(_coconut_where_elem_0),], lambda xs: ((_coconut_op_U3d_U3d_U3d)(  #381 (line in Coconut source)
            fromList(_coconut_where_origin_0, xs), fromListN(_coconut_where_origin_0, len(xs), xs))))])  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isListLaws)  #374 (line in Coconut source)


def enumLaws(tp: Values) -> Laws:  #388 (line in Coconut source)
    """
    enumLaws :: (Enum a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #391 (line in Coconut source)
    return Laws("Enum", [  #392 (line in Coconut source)
        _law("Succ Pred Identity", "succ(pred(a)) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(succ(pred(a)), a)),  #393 (line in Coconut source)
        _law("Pred Succ Identity", "pred(succ(a)) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(pred(succ(a)), a))])  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumLaws)  #388 (line in Coconut source)


def boundedEnumLaws(tp: Values) -> Laws:  #398 (line in Coconut source)
    """
    boundedEnumLaws :: (Enum a, Bounded a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #401 (line in Coconut source)
    return Laws("Enum", [  #402 (line in Coconut source)
        _law("Succ Pred Identity", "succ(pred(a)) == a, unless a == minBound", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3e)(  #403 (line in Coconut source)
            (a != minBound(type(a))), (lambda: (_coconut_op_U3d_U3d_U3d)(succ(pred(a)), a))))),  #404 (line in Coconut source)
        _law("Pred Succ Identity", "pred(succ(a)) == a, unless a == maxBound", [tp,], lambda a: ((_coconut_op_U3d_U3d_U3e)(  #406 (line in Coconut source)
            (a != maxBound(type(a))), (lambda: (_coconut_op_U3d_U3d_U3d)(pred(succ(a)), a)))))])  #407 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(boundedEnumLaws)  #398 (line in Coconut source)


def numLaws(tp: Values) -> Laws:  #415 (line in Coconut source)
    """
    numLaws :: (Num a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #418 (line in Coconut source)
    return Laws("Num", [  #419 (line in Coconut source)
        _law("Additive Commutativity", "a + b == b + a", [tp,] * 2, lambda a, b: (_coconut_op_U3d_U3d_U3d)(a + b, b + a)),  #420 (line in Coconut source)
        _law("Additive Left Identity", "0 + a == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(0 + a, a)),  #421 (line in Coconut source)
        _law("Additive Right Identity", "a + 0 == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(a + 0, a)),  #422 (line in Coconut source)
        _law("Multiplicative Associativity", "a * (b * c) == (a * b) * c", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)(a *  #423 (line in Coconut source)
            (b * c), (a * b) * c))),  #424 (line in Coconut source)
        _law("Multiplicative Left Identity", "1 * a == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(1 * a, a)),  #426 (line in Coconut source)
        _law("Multiplicative Right Identity", "a * 1 == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(a * 1, a)),  #427 (line in Coconut source)
        _law("Multiplication Left Distributes Over Addition", "a * (b + c) == a * b + a * c", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)(a *  #428 (line in Coconut source)
            (b + c), a * b + a * c))),  #429 (line in Coconut source)
        _law("Multiplication Right Distributes Over Addition", "(a + b) * c == a * c + b * c", [tp,] * 3, lambda a, b, c: ((_coconut_op_U3d_U3d_U3d)((a +  #431 (line in Coconut source)
            b) * c, a * c + b * c))),  #432 (line in Coconut source)
        _law("Multiplicative Left Annihilation", "0 * a == 0", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(0 * a, a - a)),  #434 (line in Coconut source)
        _law("Multiplicative Right Annihilation", "a * 0 == 0", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(a * 0, a - a)),  #435 (line in Coconut source)
        _law("Additive Inverse", "negate(a) + a == 0", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(negate(a) + a, 0 * a)),  #436 (line in Coconut source)
        _law("Subtraction", "a + negate(b) == a - b", [tp,] * 2, lambda a, b: (_coconut_op_U3d_U3d_U3d)(a + negate(b), a - b)),  #437 (line in Coconut source)
        _law("Abs Is Idempotent", "abs(abs(a)) == abs(a)", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(abs(abs(a)), abs(a))),  #438 (line in Coconut source)
        _law("Signum Is Idempotent", "signum(signum(a)) == signum(a)", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(signum(signum(a)), signum(a))),  #439 (line in Coconut source)
        _law("Product Of Abs And Signum Is Id", "abs(a) * signum(a) == a", [tp,], lambda a: (_coconut_op_U3d_U3d_U3d)(abs(a) * signum(a), a))])  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numLaws)  #415 (line in Coconut source)


def integralLaws(tp: Values) -> Laws:  #444 (line in Coconut source)
    """
    integralLaws :: (Integral a, Eq a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #447 (line in Coconut source)
    _coconut_where_divided_0 = lambda name, text, func: (  #458 (line in Coconut source)
        _law(name, text, [tp,] * 2, lambda x, y: (_coconut_op_U3d_U3d_U3e)((y != 0), (lambda: func(x, y)))))  #459 (line in Coconut source)


    return Laws("Integral", [  #448 (line in Coconut source)
        _coconut_where_divided_0("Quotient Remainder", "quot(x, y) * y + rem(x, y) == x", lambda x, y: (_coconut_op_U3d_U3d_U3d)(quot(x, y) * y + rem(x, y), x)),  #449 (line in Coconut source)
        _coconut_where_divided_0("Division Modulus", "div(x, y) * y + mod(x, y) == x", lambda x, y: (_coconut_op_U3d_U3d_U3d)(div(x, y) * y + mod(x, y), x)),  #450 (line in Coconut source)
        _coconut_where_divided_0("QuotRem is (Quot, Rem)", "quotRem(x, y) == (quot(x, y), rem(x, y))", lambda x, y: ((_coconut_op_U3d_U3d_U3d)(  #451 (line in Coconut source)
            quotRem(x, y), (quot(x, y), rem(x, y))))),  #452 (line in Coconut source)
        _coconut_where_divided_0("DivMod is (Div, Mod)", "divMod(x, y) == (div(x, y), mod(x, y))", lambda x, y: ((_coconut_op_U3d_U3d_U3d)(  #454 (line in Coconut source)
            divMod(x, y), (div(x, y), mod(x, y)))))])  #455 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(integralLaws)  #444 (line in Coconut source)


def bitsLaws(tp: Values) -> Laws:  #463 (line in Coconut source)
    """
    bitsLaws :: (FiniteBits a, Arbitrary a, Show a) => Proxy a -> Laws
    """  #466 (line in Coconut source)
    _coconut_where_in_size_0 = lambda n: n if (defines)(n, "__bitSize__") else n & (bit(finiteBitSize(n)) - 1)  #499 (line in Coconut source)
    _coconut_where_zero_0 = lambda n: n ^ n  #500 (line in Coconut source)
    _coconut_where_one_0 = lambda n, i: shiftL(type(n)(1), i)  #501 (line in Coconut source)
    _coconut_where_at_bit_0 = lambda name, text, func: _law(name, text, [tp,], lambda n: (  #502 (line in Coconut source)
        forAllShrink(choose((0, finiteBitSize(n) - 1)), _coconut_partial(shrink, int), lambda i: func(n, i))))  #503 (line in Coconut source)


# Functor, Applicative, and Monad:


    return Laws("Bits", [  #467 (line in Coconut source)
        _law("Conjunction Idempotence", "n & n == n", [tp,], lambda n: (_coconut_op_U3d_U3d_U3d)((n & n), n)),  #468 (line in Coconut source)
        _law("Disjunction Idempotence", "n | n == n", [tp,], lambda n: (_coconut_op_U3d_U3d_U3d)((n | n), n)),  #469 (line in Coconut source)
        _law("Double Complement", "complement(complement(n)) == n", [tp,], lambda n: (_coconut_op_U3d_U3d_U3d)(complement(complement(n)), n)),  #470 (line in Coconut source)
        _coconut_where_at_bit_0("Set Bit", "setBit(n, i) == n | bit(i)", lambda n, i: (_coconut_op_U3d_U3d_U3d)(setBit(n, i), n | _coconut_where_one_0(n, i))),  #471 (line in Coconut source)
        _coconut_where_at_bit_0("Clear Bit", "clearBit(n, i) == n & complement(bit(i))", lambda n, i: ((_coconut_op_U3d_U3d_U3d)(  #472 (line in Coconut source)
            clearBit(n, i), n & complement(_coconut_where_one_0(n, i))))),  #473 (line in Coconut source)
        _coconut_where_at_bit_0("Complement Bit", "complementBit(n, i) == xor(n, bit(i))", lambda n, i: ((_coconut_op_U3d_U3d_U3d)(  #475 (line in Coconut source)
            complementBit(n, i), xor(n, _coconut_where_one_0(n, i))))),  #476 (line in Coconut source)
        _coconut_where_at_bit_0("Clear Zero", "clearBit(zeroBits, i) == zeroBits", lambda n, i: (_coconut_op_U3d_U3d_U3d)(clearBit(_coconut_where_zero_0(n), i), _coconut_where_zero_0(n))),  #478 (line in Coconut source)
        _coconut_where_at_bit_0("Set Zero", "setBit(zeroBits, i) == bit(i)", lambda n, i: (_coconut_op_U3d_U3d_U3d)(setBit(_coconut_where_zero_0(n), i), _coconut_where_one_0(n, i))),  #479 (line in Coconut source)
        _coconut_where_at_bit_0("Test Zero", "testBit(zeroBits, i) == False", lambda n, i: (_coconut_op_U3d_U3d_U3d)(testBit(_coconut_where_zero_0(n), i), False)),  #480 (line in Coconut source)
        _law("Pop Zero", "popCount(zeroBits) == 0", [tp,], lambda n: (_coconut_op_U3d_U3d_U3d)(popCount(_coconut_where_zero_0(n)), 0)),  #481 (line in Coconut source)
        _coconut_where_at_bit_0("Right Rotation", "for n >= 0, rotateR(n, i) == shiftR(n, i) | shiftL(n, finiteBitSize(n) - i)", lambda n, i: ((_coconut_op_U3d_U3d_U3e)((n >= 0), (lambda: (_coconut_op_U3d_U3d_U3d)(  #482 (line in Coconut source)
                _coconut_where_in_size_0(rotateR(n, i)), (shiftR(n, i) | _coconut_where_in_size_0(shiftL(n, finiteBitSize(n) - i)))))))),  #484 (line in Coconut source)
        _coconut_where_at_bit_0("Left Rotation", "for n >= 0, rotateL(n, i) == shiftL(n, i) | shiftR(n, finiteBitSize(n) - i)", lambda n, i: ((_coconut_op_U3d_U3d_U3e)((n >= 0), (lambda: (_coconut_op_U3d_U3d_U3d)(  #487 (line in Coconut source)
                _coconut_where_in_size_0(rotateL(n, i)), (_coconut_where_in_size_0(shiftL(n, i)) | shiftR(n, finiteBitSize(n) - i))))))),  #489 (line in Coconut source)
        _law("Count Leading Zeros of Zero", "countLeadingZeros(zeroBits) == finiteBitSize(n)", [tp,], lambda n: ((_coconut_op_U3d_U3d_U3d)(  #492 (line in Coconut source)
            countLeadingZeros(_coconut_where_zero_0(n)), finiteBitSize(n)))),  #493 (line in Coconut source)
        _law("Count Trailing Zeros of Zero", "countTrailingZeros(zeroBits) == finiteBitSize(n)", [tp,], lambda n: ((_coconut_op_U3d_U3d_U3d)(  #495 (line in Coconut source)
            countTrailingZeros(_coconut_where_zero_0(n)), finiteBitSize(n))))])  #496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitsLaws)  #463 (line in Coconut source)


def functorLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #510 (line in Coconut source)
    """
    functorLaws :: (Functor f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #513 (line in Coconut source)
    _coconut_where_of_ints_0 = _holding(tp, int)  #520 (line in Coconut source)
    _coconut_where_same_0 = _comparing(observe)  #521 (line in Coconut source)


    return Laws("Functor", [  #514 (line in Coconut source)
        _law("Identity", "fmap(ident, m) == m", [_coconut_where_of_ints_0,], lambda m: _coconut_where_same_0(fmap(ident, m), m, m)),  #515 (line in Coconut source)
        _law("Composition", "fmap(f, fmap(g, m)) == fmap(f .. g, m)", [_coconut_where_of_ints_0, _quadratic, _quadratic], lambda m, f, g:  #516 (line in Coconut source)
            (_coconut_where_same_0(fmap(f, fmap(g, m)), fmap(_coconut_forward_compose(g, f), m), m)))])  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(functorLaws)  #510 (line in Coconut source)


def applicativeLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #524 (line in Coconut source)
    """
    applicativeLaws :: (Applicative f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    -- where a law needs an f that holds functions, it's made with fmap from one that holds ints
    """  #528 (line in Coconut source)
    _coconut_where_of_ints_1 = _small(_holding(tp, int))  #550 (line in Coconut source)
    _coconut_where_same_1 = _comparing(observe)  #551 (line in Coconut source)
    _coconut_where_funcs_0 = lambda m: fmap(_squaring, m)  #552 (line in Coconut source)


    return Laws("Applicative", [  #529 (line in Coconut source)
        _law("Identity", "ap(pure(ident), m) == m", [_coconut_where_of_ints_1,], lambda m: _coconut_where_same_1(ap(asTypeOf(pure(ident), m), m), m, m)),  #530 (line in Coconut source)
        _law(  #531 (line in Coconut source)
            "Composition", "ap(ap(ap(pure(f => g => f .. g), u), v), w) == ap(u, ap(v, w)), where u and v hold functions",  #532 (line in Coconut source)
            [_coconut_where_of_ints_1,] * 3, lambda m, n, w:  #533 (line in Coconut source)
                _coconut_where_same_1(ap(ap(fmap(lambda f: lambda g: _coconut_forward_compose(g, f), _coconut_where_funcs_0(m)), _coconut_where_funcs_0(n)), w), ap(_coconut_where_funcs_0(m), ap(_coconut_where_funcs_0(n), w)), w)),  #534 (line in Coconut source)
        _law("Homomorphism", "ap(pure(f), pure(x)) == pure(f(x))", [_coconut_where_of_ints_1, _quadratic, _int], lambda m, f, x:  #537 (line in Coconut source)
            (_coconut_where_same_1(ap((asTypeOf)  #538 (line in Coconut source)
            (pure(f),  #547 (line in Coconut source)
            m), pure(x)), pure(f(x)), m))),  #538 (line in Coconut source)
        _law("Interchange", "ap(u, pure(y)) == ap(pure(f => f(y)), u), where u holds functions", [_coconut_where_of_ints_1, _int], lambda m, y:  #540 (line in Coconut source)
            (_coconut_where_same_1(ap(_coconut_where_funcs_0(m), asTypeOf(pure(y), m)), ap(asTypeOf(pure(lambda f: f(y)), m), _coconut_where_funcs_0(m)), m))),  #541 (line in Coconut source)
        _law("LiftA2 Part 1", "liftA2((f, x) => f(x), u, m) == ap(u, m), where u holds functions", [_coconut_where_of_ints_1,] * 2, lambda m, n:  #543 (line in Coconut source)
            (_coconut_where_same_1(liftA2(call, _coconut_where_funcs_0(m), n), ap(_coconut_where_funcs_0(m), n), n))),  #544 (line in Coconut source)
        _law("Fmap", "fmap(f, m) == ap(pure(f), m)", [_quadratic, _coconut_where_of_ints_1], lambda f, m:  #546 (line in Coconut source)
            (_coconut_where_same_1(fmap(f, m), ap(asTypeOf(pure(f), m), m), m)))])  #547 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applicativeLaws)  #524 (line in Coconut source)


def monadLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #555 (line in Coconut source)
    """
    monadLaws :: (Monad f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #558 (line in Coconut source)
    _coconut_where_of_ints_2 = _small(_holding(tp, int))  #573 (line in Coconut source)
    _coconut_where_effects_0 = _effects(_coconut_where_of_ints_2)  #574 (line in Coconut source)
    _coconut_where_same_2 = _comparing(observe)  #575 (line in Coconut source)


    return Laws("Monad", [  #559 (line in Coconut source)
        _law("Left Identity", "bind(pure(x), k) == k(x)", [_int, _coconut_where_effects_0], lambda x, k:  #560 (line in Coconut source)
            (_coconut_where_same_2(bind((asTypeOf)(pure(x), k(x)), k), k(x), k(x)))),  #561 (line in Coconut source)
        _law("Right Identity", "bind(m, pure) == m", [_coconut_where_of_ints_2,], lambda m: _coconut_where_same_2(bind(m, lambda x: asTypeOf(pure(x), m)), m, m)),  #563 (line in Coconut source)
        _law(  #564 (line in Coconut source)
            "Associativity", "bind(m, x => bind(k(x), h)) == bind(bind(m, k), h)", [_coconut_where_of_ints_2, _coconut_where_effects_0, _coconut_where_effects_0],  #565 (line in Coconut source)
            lambda m, k, h: _coconut_where_same_2(bind(m, lambda x: bind(k(x), h)), bind(bind(m, k), h), m)),  #566 (line in Coconut source)
        _law("Ap", "bind(u, f => fmap(f, m)) == ap(u, m), where u holds functions", [_coconut_where_of_ints_2,] * 2, lambda m, n:  #568 (line in Coconut source)
            (_coconut_where_same_2(bind(fmap(_squaring, m), lambda f: fmap(f, n)), ap(fmap(_squaring, m), n), n))),  #569 (line in Coconut source)
        _law("Then", "bind(m, const(n)) == seqM(m, n)", [_coconut_where_of_ints_2,] * 2, lambda m, n: _coconut_where_same_2(bind(m, const(n)), seqM(m, n), n))])  #571 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadLaws)  #555 (line in Coconut source)


def alternativeLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #578 (line in Coconut source)
    """
    alternativeLaws :: (Alternative f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #581 (line in Coconut source)
    return Laws("Alternative", _identities(tp, observe))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternativeLaws)  #578 (line in Coconut source)


def _identities(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[(_coconut.typing.Tuple[str, Property])]:  #585 (line in Coconut source)
    _coconut_where_of_ints_3 = _holding(tp, int)  #593 (line in Coconut source)
    _coconut_where_same_3 = _comparing(observe)  #594 (line in Coconut source)


    return [  #586 (line in Coconut source)
        _law("Left Identity", "alt(empty, m) == m", [_coconut_where_of_ints_3,], lambda m: _coconut_where_same_3(alt(asTypeOf(empty, m), m), m, m)),  #587 (line in Coconut source)
        _law("Right Identity", "alt(m, empty) == m", [_coconut_where_of_ints_3,], lambda m: _coconut_where_same_3(alt(m, asTypeOf(empty, m)), m, m)),  #588 (line in Coconut source)
        _law("Associativity", "alt(a, alt(b, c)) == alt(alt(a, b), c)", [_coconut_where_of_ints_3,] * 3, lambda a, b, c:  #589 (line in Coconut source)
            (_coconut_where_same_3(alt(a, alt(b, c)), alt(alt(a, b), c), a)))]  #590 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identities)  #585 (line in Coconut source)


def monadPlusLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #597 (line in Coconut source)
    """
    monadPlusLaws :: (MonadPlus f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #600 (line in Coconut source)
    _coconut_where_of_ints_4 = _small(_holding(tp, int))  #608 (line in Coconut source)
    _coconut_where_same_4 = _comparing(observe)  #609 (line in Coconut source)


    return Laws("MonadPlus", [  #601 (line in Coconut source)
        *_identities(_coconut_where_of_ints_4, observe),  #602 (line in Coconut source)
        _law("Left Zero", "bind(empty, k) == empty", [_effects(_coconut_where_of_ints_4),], lambda k:  #603 (line in Coconut source)
            (_coconut_where_same_4(bind((asTypeOf)(empty, k(0)), k), empty, k(0)))),  #604 (line in Coconut source)
        _law("Right Zero", "seqM(m, empty) == empty", [_coconut_where_of_ints_4,], lambda m: _coconut_where_same_4(seqM(m, asTypeOf(empty, m)), empty, m))])  #606 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadPlusLaws)  #597 (line in Coconut source)


def monadFailLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #612 (line in Coconut source)
    """
    monadFailLaws :: (MonadFail f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #615 (line in Coconut source)
    return Laws("MonadFail", [  #616 (line in Coconut source)
        _law("Left Zero", "bind(fail(s), k) == fail(s)", [str, _effects(_small(_holding(tp, int)))], lambda s, k: (  #617 (line in Coconut source)
            _comparing(observe)(bind((asTypeOf)(fail_(s), k(0)), k), fail_(s), k(0)))),])  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadFailLaws)  #612 (line in Coconut source)


def monadZipLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #623 (line in Coconut source)
    """
    monadZipLaws :: (MonadZip f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #626 (line in Coconut source)
    _coconut_where_of_ints_5 = _holding(tp, int)  #635 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #636 (line in Coconut source)
        if TYPE_CHECKING:  #636 (line in Coconut source)
            f = g = _coconut.typing.cast(_coconut.typing.Any, None)  #636 (line in Coconut source)
        else:  #636 (line in Coconut source)
            try: f = _coconut_lambda_locals_0['f'] if 'f' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #636 (line in Coconut source)
            except _coconut.NameError: pass  #636 (line in Coconut source)
            try: g = _coconut_lambda_locals_0['g'] if 'g' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #636 (line in Coconut source)
            except _coconut.NameError: pass  #636 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #636 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #636 (line in Coconut source)
            _coconut_match_check_2 = False  #636 (line in Coconut source)
            if TYPE_CHECKING:  #636 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #636 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #636 (line in Coconut source)
                x = _coconut_sentinel  #636 (line in Coconut source)
                y = _coconut_sentinel  #636 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #636 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #636 (line in Coconut source)
            if _coconut_match_args_len == 1:  #636 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #636 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #636 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #636 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7[1]  #636 (line in Coconut source)
                    if not _coconut_match_kwargs:  #636 (line in Coconut source)
                        _coconut_match_check_2 = True  #636 (line in Coconut source)
            if _coconut_match_check_2:  #636 (line in Coconut source)
                x = _coconut_match_set_name_x  #636 (line in Coconut source)
                y = _coconut_match_set_name_y  #636 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #636 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'on_both = (f, g) => (def ((x, y)) => (f(x), g(y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #636 (line in Coconut source)
            if _coconut_match_check_2 is False:  #636 (line in Coconut source)
                raise _coconut_FunctionMatchError('on_both = (f, g) => (def ((x, y)) => (f(x), g(y)))', _coconut_match_args, _coconut_match_kwargs)  #636 (line in Coconut source)
            return (f(x), g(y))  #636 (line in Coconut source)

        return _coconut_lambda_0  #636 (line in Coconut source)
    _coconut_where_on_both_0 = lambda f, g: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: f, lambda: g, ))))  #636 (line in Coconut source)


    return Laws("MonadZip", [  #627 (line in Coconut source)
        _law(  #628 (line in Coconut source)
            "Naturality", "fmap(def ((x, y)) => (f(x), g(y)), mzip(a, b)) == mzip(fmap(f, a), fmap(g, b))",  #629 (line in Coconut source)
            [_coconut_where_of_ints_5, _coconut_where_of_ints_5, _linear, _linear], lambda a, b, f, g: _comparing(observe)(  #630 (line in Coconut source)
                fmap(_coconut_where_on_both_0(f, g), mzip(a, b)), mzip(fmap(f, a), fmap(g, b)), a)),])  #631 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadZipLaws)  #623 (line in Coconut source)


def contravariantLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]) -> Laws:  #639 (line in Coconut source)
    """
    contravariantLaws :: (Contravariant f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #642 (line in Coconut source)
    _coconut_where_same_5 = _comparing(observe)  #649 (line in Coconut source)


# Foldable and Traversable:


    return Laws("Contravariant", [  #643 (line in Coconut source)
        _law("Identity", "contramap(ident, m) == m", [tp,], lambda m: _coconut_where_same_5(contramap(ident, m), m, m)),  #644 (line in Coconut source)
        _law("Composition", "contramap(f, contramap(g, m)) == contramap(g .. f, m)", [tp, _quadratic, _quadratic], lambda m, f, g:  #645 (line in Coconut source)
            (_coconut_where_same_5(contramap(f, contramap(g, m)), contramap(_coconut_forward_compose(f, g), m), m)))])  #646 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(contravariantLaws)  #639 (line in Coconut source)


def foldableLaws(tp: Values) -> Laws:  #655 (line in Coconut source)
    """
    foldableLaws :: (Foldable f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #658 (line in Coconut source)
    _coconut_where_of_ints_6 = _holding(tp, int)  #690 (line in Coconut source)
    _coconut_where_with_function_0 = [_coconut_where_of_ints_6, _linear_two, _int]  #691 (line in Coconut source)
    _coconut_where_listed_0 = lambda f: lambda x: [f(x),]  #692 (line in Coconut source)
    _coconut_where_elements_0 = _coconut_base_compose(toList, (list, 0, False))  #693 (line in Coconut source)


    return Laws("Foldable", [  #659 (line in Coconut source)
        _law("foldMap", "foldMap(f, t) == foldr((x, y) => mappend(f(x), y), mempty, t)", [_coconut_where_of_ints_6, _quadratic], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #660 (line in Coconut source)
            asTypeOf(foldMap(_coconut_where_listed_0(f), t), []), foldr(lambda x, y: _coconut_where_listed_0(f)(x) + y, [], t)))),  #661 (line in Coconut source)
        _law("fold", "fold(fmap(f, xs)) == foldMap(f, xs), for the list xs of t", [_coconut_where_of_ints_6,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #663 (line in Coconut source)
            asTypeOf(fold([[x,] for x in _coconut_where_elements_0(t)]), []), asTypeOf(foldMap(_coconut_where_listed_0(ident), t), [])))),  #664 (line in Coconut source)
        _law("toList", "toList(t) == foldr((x, xs) => [x, *xs], [], t)", [_coconut_where_of_ints_6,], lambda t: ((_coconut_op_U3d_U3d_U3d)(_coconut_where_elements_0(t),  #666 (line in Coconut source)
            foldr(lambda x, xs: [x, *xs], [], t)))),  #667 (line in Coconut source)
        _law("foldr", "foldr(f, z, t) == foldr(f, z, toList(t))", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #669 (line in Coconut source)
            foldr(f, z, t), reduce(lambda acc, x: f(x, acc), _coconut_where_elements_0(t)[::-1], z)))),  #670 (line in Coconut source)
        _law("foldl", "foldl(f, z, t) == foldl(f, z, toList(t))", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #672 (line in Coconut source)
            foldl(f, z, t), reduce(f, _coconut_where_elements_0(t), z)))),  #673 (line in Coconut source)
        _law("foldr'", "foldr_(f, z, t) == foldr(f, z, t)", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #675 (line in Coconut source)
            foldr_(f, z, t), foldr(f, z, t)))),  #676 (line in Coconut source)
        _law("foldl'", "foldl_(f, z, t) == foldl(f, z, t)", _coconut_where_with_function_0, lambda t, f, z: ((_coconut_op_U3d_U3d_U3d)(  #678 (line in Coconut source)
            foldl_(f, z, t), foldl(f, z, t)))),  #679 (line in Coconut source)
        _law("foldl1", "foldl1(f, t) == foldl(f, x, xs), where toList(t) == [x, *xs]", [_coconut_where_of_ints_6, _linear_two], lambda t, f: (  #681 (line in Coconut source)
            null(t) or (_coconut_op_U3d_U3d_U3d)(foldl1(f, t), reduce(f, _coconut_where_elements_0(t))))),  #682 (line in Coconut source)
        _law("foldr1", "foldr1(f, t) == foldr(f, x, xs), where toList(t) == [*xs, x]", [_coconut_where_of_ints_6, _linear_two], lambda t, f: (  #684 (line in Coconut source)
            null(t) or (_coconut_op_U3d_U3d_U3d)(foldr1(f, t), reduce(lambda acc, x: f(x, acc), _coconut_where_elements_0(t)[::-1])))),  #685 (line in Coconut source)
        _law("null", "null(t) == (not toList(t))", [_coconut_where_of_ints_6,], lambda t: (_coconut_op_U3d_U3d_U3d)(null(t), (not _coconut_where_elements_0(t)))),  #687 (line in Coconut source)
        _law("length", "length(t) == len(toList(t))", [_coconut_where_of_ints_6,], lambda t: (_coconut_op_U3d_U3d_U3d)(length(t), len(_coconut_where_elements_0(t))))])  #688 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldableLaws)  #655 (line in Coconut source)


def traversableLaws(tp: Values) -> Laws:  #696 (line in Coconut source)
    """
    traversableLaws :: (Traversable f, forall a. (Eq, Show, Arbitrary) a => (Eq, Show, Arbitrary) (f a)) => proxy f -> Laws
    """  #699 (line in Coconut source)
    _coconut_where_of_ints_7 = _holding(tp, int)  #726 (line in Coconut source)
    _coconut_where_logging_0 = lambda f: lambda x: writer((f(x), [x,]))  # an order that shows  #727 (line in Coconut source)
    _coconut_where_seen_0 = lambda m, t: _coconut_star_pipe(runWriter(m), lambda x, xs: (asTypeOf(x, Just(t)), asTypeOf(xs, [])))  #728 (line in Coconut source)
    _coconut_where_maybe_0 = lambda x: nothing if x % 7 == 6 else Just(x)  #729 (line in Coconut source)


# Types that hold two:


    return Laws("Traversable", [  #700 (line in Coconut source)
        _law("Naturality", "h(traverse(f, t)) == traverse(h .. f, t), for h = maybeToList", [_coconut_where_of_ints_7, _linear], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #701 (line in Coconut source)
            maybeToList(asTypeOf(traverse(_coconut_base_compose(_coconut_where_maybe_0, (_coconut_partial(fmap, f), 0, False)), t), Just(t))), (  #702 (line in Coconut source)
                asTypeOf(traverse(_coconut_base_compose(_coconut_where_maybe_0, (_coconut_partial(fmap, f), 0, False), (maybeToList, 0, False)), t), [t,]))))),  #703 (line in Coconut source)
        _law("Identity", "traverse(Identity, t) == Identity(t)", [_coconut_where_of_ints_7,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #706 (line in Coconut source)
            asTypeOf(traverse(Identity, t), Identity(t)), Identity(t)))),  #707 (line in Coconut source)
        _law(  #709 (line in Coconut source)
            "Composition", "traverse(Compose .. fmap$(g) .. f, t) == Compose(fmap(traverse$(g), traverse(f, t)))",  #710 (line in Coconut source)
            [_coconut_where_of_ints_7, _linear], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #711 (line in Coconut source)
                _coconut_where_seen_0(asTypeOf(traverse(_coconut_base_compose(_coconut_where_logging_0(f), (_coconut_partial(fmap, _coconut_where_maybe_0), 0, False), (Compose, 0, False)), t), Compose(_coconut_where_logging_0(Just)(t))).getCompose, t),  #712 (line in Coconut source)
                _coconut_where_seen_0(fmap(_coconut_partial(traverse, _coconut_where_maybe_0), asTypeOf(traverse(_coconut_where_logging_0(f), t), _coconut_where_logging_0(ident)(t))), t)))),  #713 (line in Coconut source)
        _law("Sequence", "sequenceA(fmap(f, t)) == traverse(f, t)", [_coconut_where_of_ints_7,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #716 (line in Coconut source)
            asTypeOf(sequenceA(fmap(_coconut_where_maybe_0, t)), Just(t)), asTypeOf(traverse(_coconut_where_maybe_0, t), Just(t))))),  #717 (line in Coconut source)
        _law("foldMap", "foldMap(f, t) == foldMapDefault(f, t)", [_coconut_where_of_ints_7,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #719 (line in Coconut source)
            asTypeOf(foldMap(lambda x: [x,], t), []), asTypeOf(foldMapDefault(lambda x: [x,], t), [])))),  #720 (line in Coconut source)
        _law("fmap", "fmap(f, t) == fmapDefault(f, t)", [_coconut_where_of_ints_7, _quadratic], lambda t, f: ((_coconut_op_U3d_U3d_U3d)(  #722 (line in Coconut source)
            fmap(f, t), fmapDefault(f, t))))])  #723 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversableLaws)  #696 (line in Coconut source)


def bifunctorLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> Laws:  #735 (line in Coconut source)
    """
    bifunctorLaws :: (Bifunctor f, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (f a b)) => proxy f -> Laws
    """  #738 (line in Coconut source)
    _coconut_where_of_ints_8 = _holding(tp, int, int)  #747 (line in Coconut source)
    _coconut_where_same_6 = _comparing(observe)  #748 (line in Coconut source)


    return Laws("Bifunctor", [  #739 (line in Coconut source)
        _law("Identity", "bimap(ident, ident, m) == m", [_coconut_where_of_ints_8,], lambda m: _coconut_where_same_6(bimap(ident, ident, m), m, m)),  #740 (line in Coconut source)
        _law("First Identity", "first(ident, m) == m", [_coconut_where_of_ints_8,], lambda m: _coconut_where_same_6(first(ident, m), m, m)),  #741 (line in Coconut source)
        _law("Second Identity", "second(ident, m) == m", [_coconut_where_of_ints_8,], lambda m: _coconut_where_same_6(second(ident, m), m, m)),  #742 (line in Coconut source)
        _law("Bifunctor Composition", "bimap(f, g, m) == first(f, second(g, m))", [_coconut_where_of_ints_8, _linear, _linear], lambda m, f, g:  #743 (line in Coconut source)
            (_coconut_where_same_6(bimap(f, g, m), first(f, second(g, m)), m)))])  #744 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifunctorLaws)  #735 (line in Coconut source)


def bifoldableLaws(tp: Values) -> Laws:  #751 (line in Coconut source)
    """
    bifoldableLaws :: (Bifoldable f, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (f a b)) => proxy f -> Laws
    """  #754 (line in Coconut source)
    _coconut_where_of_ints_9 = _holding(tp, int, int)  #766 (line in Coconut source)


    return Laws("Bifoldable", [  #755 (line in Coconut source)
        _law("BifoldMap Identity", "bifoldMap(f, g, t) == bifoldr(mappend .. f, mappend .. g, mempty, t)", [_coconut_where_of_ints_9,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #756 (line in Coconut source)
            asTypeOf(bifoldMap(lambda x: [x,], lambda y: [y, y], t), []),  #757 (line in Coconut source)
            bifoldr(lambda x, acc: [x, *acc], lambda y, acc: [y, y, *acc], [], t)))),  #758 (line in Coconut source)
        _law("Bifold Identity", "bifold(bimap(f, g, t)) == bifoldMap(f, g, t)", [_coconut_where_of_ints_9,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #760 (line in Coconut source)
            asTypeOf(bifold(bimap(lambda x: [x,], lambda y: [y, y], t)), []), (  #761 (line in Coconut source)
                asTypeOf(bifoldMap(lambda x: [x,], lambda y: [y, y], t), [])))))])  #762 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldableLaws)  #751 (line in Coconut source)


def bitraversableLaws(tp: Values) -> Laws:  #769 (line in Coconut source)
    """
    bitraversableLaws :: (Bitraversable f, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (f a b)) => proxy f -> Laws
    """  #772 (line in Coconut source)
    _coconut_where_of_ints_10 = _holding(tp, int, int)  #782 (line in Coconut source)
    _coconut_where_maybe_1 = lambda x: nothing if x % 7 == 6 else Just(x)  #783 (line in Coconut source)


    return Laws("Bitraversable", [  #773 (line in Coconut source)
        _law("Naturality", "bitraverse(h .. f, h .. g, t) == h(bitraverse(f, g, t)), for h = maybeToList", [_coconut_where_of_ints_10,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #774 (line in Coconut source)
            asTypeOf(bitraverse(_coconut_base_compose(_coconut_where_maybe_1, (maybeToList, 0, False)), _coconut_base_compose(_coconut_where_maybe_1, (maybeToList, 0, False)), t), [t,]),  #775 (line in Coconut source)
            maybeToList(asTypeOf(bitraverse(_coconut_where_maybe_1, _coconut_where_maybe_1, t), Just(t)))))),  #776 (line in Coconut source)
        _law("Identity", "bitraverse(Identity, Identity, t) == Identity(t)", [_coconut_where_of_ints_10,], lambda t: ((_coconut_op_U3d_U3d_U3d)(  #778 (line in Coconut source)
            asTypeOf(bitraverse(Identity, Identity, t), Identity(t)), Identity(t))))])  #779 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraversableLaws)  #769 (line in Coconut source)


def categoryLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any], identity: T.Any=ident) -> Laws:  #786 (line in Coconut source)
    """
    categoryLaws :: (Category c, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (c a b)) => proxy c -> Laws
    -- given the category's identity, if it isn't a function
    """  #790 (line in Coconut source)
    _coconut_where_same_7 = _comparing(observe)  #798 (line in Coconut source)


    return Laws("Category", [  #791 (line in Coconut source)
        _law("Right Identity", "dot(f, id) == f", [tp,], lambda f: _coconut_where_same_7(dot(f, identity), f, f)),  #792 (line in Coconut source)
        _law("Left Identity", "dot(id, f) == f", [tp,], lambda f: _coconut_where_same_7(dot(identity, f), f, f)),  #793 (line in Coconut source)
        _law("Associativity", "dot(f, dot(g, h)) == dot(dot(f, g), h)", [tp,] * 3, lambda f, g, h:  #794 (line in Coconut source)
            (_coconut_where_same_7(dot(f, dot(g, h)), dot(dot(f, g), h), f)))])  #795 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(categoryLaws)  #786 (line in Coconut source)


def commutativeCategoryLaws(tp: Values, observe: _coconut.typing.Callable[[T.Any], T.Any], identity: T.Any=ident) -> Laws:  #801 (line in Coconut source)
    """
    commutativeCategoryLaws :: (Category c, forall a b. (Eq, Show, Arbitrary) a b => (Eq, Show, Arbitrary) (c a b)) => proxy c -> Laws
    """  #804 (line in Coconut source)
    return Laws("Commutative Category", [  #805 (line in Coconut source)
        *categoryLaws(tp, observe, identity).lawsProperties,  #806 (line in Coconut source)
        _law(  #807 (line in Coconut source)
            "Commutative", "dot(f, g) == dot(g, f)", [tp,] * 2, lambda f, g: _comparing(observe)(dot(f, g), dot(g, f), f))])  #808 (line in Coconut source)


# Checking them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commutativeCategoryLaws)  #801 (line in Coconut source)


@_coconut_tco  #816 (line in Coconut source)
def lawsCheck(laws: Laws) -> IO[Unit]:  #816 (line in Coconut source)
    """
    lawsCheck :: Laws -> IO ()
    -- runs quickCheck on each law
    """  #820 (line in Coconut source)

    def check() -> Unit:  #822 (line in Coconut source)
        consume((_check_law(laws, name, prop, quickCheck) for name, prop in laws.lawsProperties))  #823 (line in Coconut source)
        return ()  #824 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"Unit": lambda: Unit})  #822 (line in Coconut source)


    return _coconut_tail_call_of(IO)(check)  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lawsCheck)  #816 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #829 (line in Coconut source)

@_coconut_tco  #829 (line in Coconut source)
def _check_law(laws: Laws, name: str, prop: Property, check: _coconut.typing.Callable[[Property], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #829 (line in Coconut source)
    print(f"{laws.lawsTypeclass}: {name}", end=" ", flush=True)  #830 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(check(prop))  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_law)  #829 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def lawsCheckOne(tp: Values, laws: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], Laws])]) -> IO[Unit]:  #834 (line in Coconut source)
    """
    lawsCheckOne :: Proxy a -> [Proxy a -> Laws] -> IO ()
    -- checks the laws of several classes for one type
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (consume((unIO(lawsCheck(of(tp))) for of in laws)), ())[1])  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lawsCheckOne)  #834 (line in Coconut source)


@_coconut_tco  #842 (line in Coconut source)
def lawsCheckMany(types: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Laws]])]) -> IO[Unit]:  #842 (line in Coconut source)
    """
    lawsCheckMany :: [(String, [Laws])] -> IO ()
    -- checks the laws of several types, with their names, and exits with a failure if any don't hold
    """  #846 (line in Coconut source)

    def check_type(name: str, all_laws: _coconut.typing.Sequence[Laws]) -> T.List[bool]:  #848 (line in Coconut source)
        line = "-" * (len(name) + 6)  #849 (line in Coconut source)
        print(line, f"-- {name} --", line, sep="\n")  #850 (line in Coconut source)
        return [  #851 (line in Coconut source)
            isSuccess(_check_law(laws, law, prop, quickCheckResult))  #852 (line in Coconut source)
            for laws in all_laws  #853 (line in Coconut source)
            for law, prop in laws.lawsProperties]  #854 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check_type, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Laws": lambda: Laws, "T": lambda: T, "bool": lambda: bool})  #848 (line in Coconut source)


    @_coconut_tco  #857 (line in Coconut source)
    def check() -> Unit:  #857 (line in Coconut source)
        print("Testing properties for common typeclasses")  #858 (line in Coconut source)
        succeeded = [ok for name, all_laws in types for ok in check_type(name, all_laws)]  #859 (line in Coconut source)
        print("\nAll tests succeeded" if all(succeeded) else "\nOne or more tests failed")  #860 (line in Coconut source)
        if all(succeeded):  #861 (line in Coconut source)
            return ()  #861 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(exitFailure)  #861 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"Unit": lambda: Unit})  #857 (line in Coconut source)


    return _coconut_tail_call_of(IO)(check)  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lawsCheckMany)  #842 (line in Coconut source)


def assertLaws(*all_laws: Laws, args: Args=stdArgs._replace(chatty=False)) -> (_coconut.typing.Tuple[()]):  #866 (line in Coconut source)
    """
    Checks laws in a test: it raises an AssertionError that says which one
    doesn't hold, and for what. (Not in quickcheck-classes.)
    """  #870 (line in Coconut source)
    consume(  #871 (line in Coconut source)
        (assertProperty(counterexample(f"{laws.lawsTypeclass}: {name}", prop), args)  #872 (line in Coconut source)
        for laws in all_laws for name, prop in laws.lawsProperties))  #873 (line in Coconut source)
    return ()  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertLaws)  #866 (line in Coconut source)


__all__ = [  #878 (line in Coconut source)
    "Laws",  #879 (line in Coconut source)
    "Values",  #880 (line in Coconut source)
    "Linear",  #881 (line in Coconut source)
    "Quadratic",  #882 (line in Coconut source)
    "LinearTwo",  #883 (line in Coconut source)
    "eqLaws",  #884 (line in Coconut source)
    "substitutiveEqLaws",  #885 (line in Coconut source)
    "ordLaws",  #886 (line in Coconut source)
    "semigroupLaws",  #887 (line in Coconut source)
    "commutativeSemigroupLaws",  #888 (line in Coconut source)
    "idempotentSemigroupLaws",  #889 (line in Coconut source)
    "rectangularBandSemigroupLaws",  #890 (line in Coconut source)
    "exponentialSemigroupLaws",  #891 (line in Coconut source)
    "monoidLaws",  #892 (line in Coconut source)
    "commutativeMonoidLaws",  #893 (line in Coconut source)
    "semigroupMonoidLaws",  #894 (line in Coconut source)
    "showLaws",  #895 (line in Coconut source)
    "showReadLaws",  #896 (line in Coconut source)
    "ixLaws",  #897 (line in Coconut source)
    "isListLaws",  #898 (line in Coconut source)
    "enumLaws",  #899 (line in Coconut source)
    "boundedEnumLaws",  #900 (line in Coconut source)
    "numLaws",  #901 (line in Coconut source)
    "integralLaws",  #902 (line in Coconut source)
    "bitsLaws",  #903 (line in Coconut source)
    "functorLaws",  #904 (line in Coconut source)
    "applicativeLaws",  #905 (line in Coconut source)
    "monadLaws",  #906 (line in Coconut source)
    "alternativeLaws",  #907 (line in Coconut source)
    "monadPlusLaws",  #908 (line in Coconut source)
    "monadFailLaws",  #909 (line in Coconut source)
    "monadZipLaws",  #910 (line in Coconut source)
    "contravariantLaws",  #911 (line in Coconut source)
    "foldableLaws",  #912 (line in Coconut source)
    "traversableLaws",  #913 (line in Coconut source)
    "bifunctorLaws",  #914 (line in Coconut source)
    "bifoldableLaws",  #915 (line in Coconut source)
    "bitraversableLaws",  #916 (line in Coconut source)
    "categoryLaws",  #917 (line in Coconut source)
    "commutativeCategoryLaws",  #918 (line in Coconut source)
    "lawsCheck",  #919 (line in Coconut source)
    "lawsCheckOne",  #920 (line in Coconut source)
    "lawsCheckMany",  #921 (line in Coconut source)
    "assertLaws"]  #922 (line in Coconut source)
