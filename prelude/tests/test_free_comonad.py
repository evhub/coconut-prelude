#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa57aa51e

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../prelude-source/tests/test_free_comonad.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""The free and comonad packages' other modules, and deriving Functor, Foldable, and Traversable."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import prelude.Control.Alternative.Free as Alt  #5 (line in Coconut source)
import prelude.Control.Applicative.Trans.Free as ApT  #6 (line in Coconut source)
import prelude.Control.Monad.Free.Ap as FreeAp  #7 (line in Coconut source)
import prelude.Control.Monad.Free.Church as Church  #8 (line in Coconut source)
import prelude.Control.Monad.Trans.Free as FreeT  #9 (line in Coconut source)
from prelude import alt  #10 (line in Coconut source)
from prelude import ap  #10 (line in Coconut source)
from prelude import asTypeOf  #10 (line in Coconut source)
from prelude import bind  #10 (line in Coconut source)
from prelude import deriving  #10 (line in Coconut source)
from prelude import empty  #10 (line in Coconut source)
from prelude import fmap  #10 (line in Coconut source)
from prelude import Foldable  #10 (line in Coconut source)
from prelude import Functor  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import liftA2  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import sequenceA  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude import toList  #10 (line in Coconut source)
from prelude import Traversable  #10 (line in Coconut source)
from prelude import traverse  #10 (line in Coconut source)
from prelude.Control.Applicative.Free import runAp_  #28 (line in Coconut source)
from prelude.Control.Comonad import cfix  #29 (line in Coconut source)
from prelude.Control.Comonad import extend  #29 (line in Coconut source)
from prelude.Control.Comonad import extract  #29 (line in Coconut source)
from prelude.Control.Comonad import kfix  #29 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #30 (line in Coconut source)
from prelude.Control.Comonad.Cofree import coiter  #30 (line in Coconut source)
from prelude.Control.Comonad.Cofree import telescoped  #30 (line in Coconut source)
from prelude.Control.Comonad.Cofree import telescoped_  #30 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unwrap  #30 (line in Coconut source)
from prelude.Control.Comonad.Env import Env  #37 (line in Coconut source)
from prelude.Control.Comonad.Env import EnvT  #37 (line in Coconut source)
from prelude.Control.Comonad.Env import ask  #37 (line in Coconut source)
from prelude.Control.Comonad.Env import asks  #37 (line in Coconut source)
from prelude.Control.Comonad.Env import lowerEnvT  #37 (line in Coconut source)
from prelude.Control.Comonad.Store import Store  #38 (line in Coconut source)
from prelude.Control.Comonad.Store import StoreT  #38 (line in Coconut source)
from prelude.Control.Comonad.Store import experiment  #38 (line in Coconut source)
from prelude.Control.Comonad.Store import lowerPeek  #38 (line in Coconut source)
from prelude.Control.Comonad.Store import lowerPos  #38 (line in Coconut source)
from prelude.Control.Comonad.Store import peek  #38 (line in Coconut source)
from prelude.Control.Comonad.Store import peeks  #38 (line in Coconut source)
from prelude.Control.Comonad.Store import pos  #38 (line in Coconut source)
from prelude.Control.Comonad.Traced import Traced  #48 (line in Coconut source)
from prelude.Control.Comonad.Traced import trace  #48 (line in Coconut source)
from prelude.Control.Comonad.Traced import traces  #48 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import cohoist  #49 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import lower  #49 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import CofreeF  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import CofreeT  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import cofree  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import coiterT  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import headF  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import runCofree  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import tailF  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Cofree import transCofreeT  #50 (line in Coconut source)
from prelude.Control.Comonad.Trans.Coiter import runCoiter  #60 (line in Coconut source)
from prelude.Control.Comonad.Trans.Coiter import unfold as unfoldT  #61 (line in Coconut source)
from prelude.Control.Comonad.Trans.Identity import IdentityT  #62 (line in Coconut source)
from prelude.Control.Lens import ix  #63 (line in Coconut source)
from prelude.Control.Lens import over  #63 (line in Coconut source)
from prelude.Control.Lens import view  #63 (line in Coconut source)
from prelude.Control.Monad.Free import FreeMonad  #64 (line in Coconut source)
from prelude.Control.Monad.Free import foldFree  #64 (line in Coconut source)
from prelude.Control.Monad.Free.Class import wrapT  #65 (line in Coconut source)
from prelude.Control.Monad.Free.TH import makeFree  #66 (line in Coconut source)
from prelude.Control.Monad.Free.TH import makeFreeCon  #66 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #67 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #67 (line in Coconut source)
from prelude.Control.Monad.State import get  #67 (line in Coconut source)
from prelude.Control.Monad.State import put  #67 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #68 (line in Coconut source)
from prelude.Control.Monad.Trans.Iter import iter as iterOnce  #69 (line in Coconut source)
from prelude.Control.Monad.Trans.Iter import runIter  #70 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #71 (line in Coconut source)
from prelude.Data.Functor.Composition import compose  #72 (line in Coconut source)
from prelude.Data.Functor.Composition import decompose  #72 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #73 (line in Coconut source)
from prelude.Data.Tree import Node  #74 (line in Coconut source)
from prelude.base.do_notation import do  #75 (line in Coconut source)
from prelude.tests.helpers import raised  #76 (line in Coconut source)


# deriving:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #82 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Search'))  #83 (line in Coconut source)
class _coconut_union_Search(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Search[_coconut.typing.Any]], ...]]'  #83 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Search[_coconut.typing.Any]]]'  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Branch')  #83 (line in Coconut source)
class Leaf(_coconut_union_Search[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #84 (line in Coconut source)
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

if TYPE_CHECKING:  #85 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.typing.Tuple['Search[_coconut_typevar_A_0]', '_coconut_typevar_A_0', 'Search[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #85 (line in Coconut source)
        __match_args__ = ('left', 'value', 'right')  #85 (line in Coconut source)
        def __new__(cls, left: 'Search[_coconut_typevar_A_0]', value: '_coconut_typevar_A_0', right: 'Search[_coconut_typevar_A_0]'):  #85 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def left(self) -> 'Search[_coconut_typevar_A_0]':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def right(self) -> 'Search[_coconut_typevar_A_0]':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    class _coconut_data_fields_Branch(_coconut.NamedTuple("Branch", [("left", 'Search[_coconut_typevar_A_0]'), ("value", '_coconut_typevar_A_0'), ("right", 'Search[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #85 (line in Coconut source)
        __slots__ = ()  #85 (line in Coconut source)
class Branch(_coconut_union_Search[_coconut_typevar_A_0], _coconut_data_fields_Branch[_coconut_typevar_A_0], _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('left', 'value', 'right')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        left: Search[_coconut_typevar_A_0]  #85 (line in Coconut source)
        value: _coconut_typevar_A_0  #85 (line in Coconut source)
        right: Search[_coconut_typevar_A_0]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, value, right,) = _coconut.data_field_getters(3)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'value', 'right'))  #85 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    Search: _coconut.typing.TypeAlias = _coconut.typing.Union[Leaf[_coconut_typevar_A_0], Branch[_coconut_typevar_A_0]]  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    _coconut_union_Search.__union_variants__ = (Leaf, Branch)  #83 (line in Coconut source)
    _coconut_union_Search.__union__ = _coconut_union_Search  #83 (line in Coconut source)
    Search = _coconut_union_Search  #83 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #88 (line in Coconut source)
if TYPE_CHECKING:  #88 (line in Coconut source)
    Pairs = _coconut.TypeAliasType("Pairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    Pairs = _coconut_type_alias('Pairs', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #88 (line in Coconut source)



_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #92 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.typing.Tuple['str', '_coconut_typevar_A_2', '_coconut.typing.Iterable[_coconut_typevar_A_2]', 'T.Dict[str, T.List[_coconut_typevar_A_2]]', 'Pairs[_coconut_typevar_A_2]', '_coconut.typing.Optional[_coconut_typevar_A_2]', '_coconut_typevar_E_0', '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_2]):  #92 (line in Coconut source)
        __match_args__ = ('label', 'one', 'several', 'nested', 'pairs', 'maybe', 'env', 'run')  #92 (line in Coconut source)
        def __new__(cls,  #92 (line in Coconut source)
            label: 'str',  #93 (line in Coconut source)
            one: '_coconut_typevar_A_2',  #94 (line in Coconut source)
            several: '_coconut.typing.Iterable[_coconut_typevar_A_2]',  #95 (line in Coconut source)
            nested: 'T.Dict[str, T.List[_coconut_typevar_A_2]]',  #96 (line in Coconut source)
            pairs: 'Pairs[_coconut_typevar_A_2]',  #97 (line in Coconut source)
            maybe: '_coconut.typing.Optional[_coconut_typevar_A_2]',  #98 (line in Coconut source)
            env: '_coconut_typevar_E_0',  #99 (line in Coconut source)
            run: '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]'):  #100 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def label(self) -> 'str':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def one(self) -> '_coconut_typevar_A_2':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def several(self) -> '_coconut.typing.Iterable[_coconut_typevar_A_2]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def nested(self) -> 'T.Dict[str, T.List[_coconut_typevar_A_2]]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def pairs(self) -> 'Pairs[_coconut_typevar_A_2]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def maybe(self) -> '_coconut.typing.Optional[_coconut_typevar_A_2]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def env(self) -> '_coconut_typevar_E_0':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
        @_coconut.property  #92 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]':  #92 (line in Coconut source)
            raise _coconut.NotImplementedError()  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.NamedTuple("Many", [("label", 'str'), ("one", '_coconut_typevar_A_2'), ("several", '_coconut.typing.Iterable[_coconut_typevar_A_2]'), ("nested", 'T.Dict[str, T.List[_coconut_typevar_A_2]]'), ("pairs", 'Pairs[_coconut_typevar_A_2]'), ("maybe", '_coconut.typing.Optional[_coconut_typevar_A_2]'), ("env", '_coconut_typevar_E_0'), ("run", '_coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_2]):  #92 (line in Coconut source)
        __slots__ = ()  #92 (line in Coconut source)
@deriving(Functor, Foldable)  #91 (line in Coconut source)
class Many(_coconut_data_fields_Many[_coconut_typevar_E_0, _coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_2]):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('label', 'one', 'several', 'nested', 'pairs', 'maybe', 'env', 'run')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        label: str  #92 (line in Coconut source)
        one: _coconut_typevar_A_2  #92 (line in Coconut source)
        several: _coconut.typing.Iterable[_coconut_typevar_A_2]  #92 (line in Coconut source)
        nested: T.Dict[str, T.List[_coconut_typevar_A_2]]  #92 (line in Coconut source)
        pairs: Pairs[_coconut_typevar_A_2]  #92 (line in Coconut source)
        maybe: _coconut.typing.Optional[_coconut_typevar_A_2]  #92 (line in Coconut source)
        env: _coconut_typevar_E_0  #92 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut.typing.Sequence[_coconut_typevar_A_2]]  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, one, several, nested, pairs, maybe, env, run,) = _coconut.data_field_getters(8)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'one', 'several', 'nested', 'pairs', 'maybe', 'env', 'run'))  #92 (line in Coconut source)


@deriving(Functor)  #104 (line in Coconut source)
class Loose(_coconut.collections.namedtuple("Loose", ('x',))):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('x',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_fields_Backwards(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_3], int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #109 (line in Coconut source)
        __match_args__ = ('takes',)  #109 (line in Coconut source)
        def __new__(cls, takes: '_coconut.typing.Callable[[_coconut_typevar_A_3], int]'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def takes(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_3], int]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields_Backwards(_coconut.NamedTuple("Backwards", [("takes", '_coconut.typing.Callable[[_coconut_typevar_A_3], int]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
@deriving(Functor)  #108 (line in Coconut source)
class Backwards(_coconut_data_fields_Backwards[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('takes',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        takes: _coconut.typing.Callable[[_coconut_typevar_A_3], int]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (takes,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('takes',))  #109 (line in Coconut source)


def test_deriving_functor() -> None:  #112 (line in Coconut source)
    tree: T.Any = Branch(Branch(Leaf(), 1, Leaf()), 2, Leaf())  #113 (line in Coconut source)
    assert fmap(str, tree) == Branch(Branch(Leaf(), "1", Leaf()), "2", Leaf())  #114 (line in Coconut source)
    assert (list)(toList(tree)) == [1, 2]  #115 (line in Coconut source)
    assert sum(toList(tree)) == 3  #116 (line in Coconut source)
    assert traverse((lambda x: Just(x + 1) if x < 5 else nothing), tree) == Just(  #117 (line in Coconut source)
        fmap(_coconut_partial((_coconut.operator.add), 1), tree))  #118 (line in Coconut source)
    assert traverse((lambda x: Just(x) if x < 2 else nothing), tree) == nothing  #120 (line in Coconut source)
    assert (asTypeOf)(traverse(Just, Leaf()), nothing) == Just(Leaf())  #121 (line in Coconut source)

    many: T.Any = Many("a", 1, [2, 3], {"k": [4,]}, [(5, "five"),], None, 10, lambda e: [e, 6])  #123 (line in Coconut source)
    more = fmap(_coconut_partial((_coconut.operator.mul), 2), many)  #124 (line in Coconut source)
    assert more[:7] == ("a", 2, [4, 6], {"k": [8,]}, [(10, "five"),], None, 10)  #125 (line in Coconut source)
    assert more.run(1) == [2, 12]  #126 (line in Coconut source)
    assert (list)(toList(many)) == [1, 2, 3, 4, 5]  #127 (line in Coconut source)
    assert fmap(str, many._replace(maybe=7)).maybe == "7"  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_functor)  #112 (line in Coconut source)


def test_deriving_errors() -> None:  #131 (line in Coconut source)
    assert "needs a type parameter" in str(raised(lambda: fmap(str, Loose(1))))  #132 (line in Coconut source)
    assert "can't derive" in str(raised(lambda: fmap(str, Backwards(lambda x: x))))  #133 (line in Coconut source)


# makeFree:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving_errors)  #131 (line in Coconut source)


_coconut_typevar_Next_0 = _coconut.typing.TypeVar("_coconut_typevar_Next_0", infer_variance=True)  #139 (line in Coconut source)
class _coconut_union_Teletype(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_Next_0]):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Teletype[_coconut.typing.Any]], ...]]'  #139 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Teletype[_coconut.typing.Any]]]'  #139 (line in Coconut source)
    else:  #139 (line in Coconut source)
        _coconut_union_variants = ('GetLine', 'PutLine', 'Exit')  #139 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Teletype = _coconut.class_named(_coconut_py_str('Teletype'))(_coconut_union_Teletype)  #139 (line in Coconut source)
if TYPE_CHECKING:  #140 (line in Coconut source)
    class _coconut_data_fields_GetLine(_coconut.typing.Tuple['_coconut.typing.Callable[[str], _coconut_typevar_Next_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_0]):  #140 (line in Coconut source)
        __match_args__ = ('cont',)  #140 (line in Coconut source)
        def __new__(cls, cont: '_coconut.typing.Callable[[str], _coconut_typevar_Next_0]'):  #140 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #140 (line in Coconut source)
        @_coconut.property  #140 (line in Coconut source)
        def cont(self) -> '_coconut.typing.Callable[[str], _coconut_typevar_Next_0]':  #140 (line in Coconut source)
            raise _coconut.NotImplementedError()  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    class _coconut_data_fields_GetLine(_coconut.NamedTuple("GetLine", [("cont", '_coconut.typing.Callable[[str], _coconut_typevar_Next_0]')]), _coconut.typing.Generic[_coconut_typevar_Next_0]):  #140 (line in Coconut source)
        __slots__ = ()  #140 (line in Coconut source)
class GetLine(_coconut_union_Teletype[_coconut_typevar_Next_0], _coconut_data_fields_GetLine[_coconut_typevar_Next_0], _coconut.union_variant):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('cont',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        cont: _coconut.typing.Callable[[str], _coconut_typevar_Next_0]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cont',))  #140 (line in Coconut source)
if TYPE_CHECKING:  #141 (line in Coconut source)
    class _coconut_data_fields_PutLine(_coconut.typing.Tuple['str', '_coconut_typevar_Next_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_0]):  #141 (line in Coconut source)
        __match_args__ = ('line', 'next')  #141 (line in Coconut source)
        def __new__(cls, line: 'str', next: '_coconut_typevar_Next_0'):  #141 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #141 (line in Coconut source)
        @_coconut.property  #141 (line in Coconut source)
        def line(self) -> 'str':  #141 (line in Coconut source)
            raise _coconut.NotImplementedError()  #141 (line in Coconut source)
        @_coconut.property  #141 (line in Coconut source)
        def next(self) -> '_coconut_typevar_Next_0':  #141 (line in Coconut source)
            raise _coconut.NotImplementedError()  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    class _coconut_data_fields_PutLine(_coconut.NamedTuple("PutLine", [("line", 'str'), ("next", '_coconut_typevar_Next_0')]), _coconut.typing.Generic[_coconut_typevar_Next_0]):  #141 (line in Coconut source)
        __slots__ = ()  #141 (line in Coconut source)
class PutLine(_coconut_union_Teletype[_coconut_typevar_Next_0], _coconut_data_fields_PutLine[_coconut_typevar_Next_0], _coconut.union_variant):  #141 (line in Coconut source)
    __slots__ = ()  #141 (line in Coconut source)
    _coconut_is_data = True  #141 (line in Coconut source)
    __match_args__ = ('line', 'next')  #141 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #141 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #141 (line in Coconut source)
    def __eq__(self, other):  #141 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #141 (line in Coconut source)
    def __hash__(self):  #141 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #141 (line in Coconut source)
    if not TYPE_CHECKING:  #141 (line in Coconut source)
        line: str  #141 (line in Coconut source)
        next: _coconut_typevar_Next_0  #141 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #141 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #141 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #141 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #141 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #141 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, next,) = _coconut.data_field_getters(2)  #141 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #141 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'next'))  #141 (line in Coconut source)
class Exit(_coconut_union_Teletype[_coconut_typevar_Next_0], _coconut.collections.namedtuple("Exit", ()), _coconut.union_variant):  #142 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ()  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)



if TYPE_CHECKING:  #139 (line in Coconut source)
    Teletype: _coconut.typing.TypeAlias = _coconut.typing.Union[GetLine[_coconut_typevar_Next_0], PutLine[_coconut_typevar_Next_0], Exit[_coconut_typevar_Next_0]]  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    _coconut_union_Teletype.__union_variants__ = (GetLine, PutLine, Exit)  #139 (line in Coconut source)
    _coconut_union_Teletype.__union__ = _coconut_union_Teletype  #139 (line in Coconut source)
    Teletype = _coconut_union_Teletype  #139 (line in Coconut source)

getLine, putLine, exit_ = makeFree(Teletype)  #145 (line in Coconut source)


_coconut_typevar_Next_1 = _coconut.typing.TypeVar("_coconut_typevar_Next_1", infer_variance=True)  #148 (line in Coconut source)
if TYPE_CHECKING:  #148 (line in Coconut source)
    class _coconut_data_fields_Ask(_coconut.typing.Tuple['str', '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_1]):  #148 (line in Coconut source)
        __match_args__ = ('question', 'both')  #148 (line in Coconut source)
        def __new__(cls, question: 'str', both: '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]'):  #148 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #148 (line in Coconut source)
        @_coconut.property  #148 (line in Coconut source)
        def question(self) -> 'str':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
        @_coconut.property  #148 (line in Coconut source)
        def both(self) -> '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    class _coconut_data_fields_Ask(_coconut.NamedTuple("Ask", [("question", 'str'), ("both", '_coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]')]), _coconut.typing.Generic[_coconut_typevar_Next_1]):  #148 (line in Coconut source)
        __slots__ = ()  #148 (line in Coconut source)
class Ask(_coconut_data_fields_Ask[_coconut_typevar_Next_1], _coconut.typing.Generic[_coconut_typevar_Next_1]):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('question', 'both')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        question: str  #148 (line in Coconut source)
        both: _coconut.typing.Callable[[str, int], _coconut_typevar_Next_1]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (question, both,) = _coconut.data_field_getters(2)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('question', 'both'))  #148 (line in Coconut source)


_coconut_typevar_Next_2 = _coconut.typing.TypeVar("_coconut_typevar_Next_2", infer_variance=True)  #151 (line in Coconut source)
if TYPE_CHECKING:  #151 (line in Coconut source)
    class _coconut_data_fields_Twice(_coconut.typing.Tuple['_coconut_typevar_Next_2', '_coconut_typevar_Next_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Next_2]):  #151 (line in Coconut source)
        __match_args__ = ('x', 'y')  #151 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_Next_2', y: '_coconut_typevar_Next_2'):  #151 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def x(self) -> '_coconut_typevar_Next_2':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
        @_coconut.property  #151 (line in Coconut source)
        def y(self) -> '_coconut_typevar_Next_2':  #151 (line in Coconut source)
            raise _coconut.NotImplementedError()  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    class _coconut_data_fields_Twice(_coconut.NamedTuple("Twice", [("x", '_coconut_typevar_Next_2'), ("y", '_coconut_typevar_Next_2')]), _coconut.typing.Generic[_coconut_typevar_Next_2]):  #151 (line in Coconut source)
        __slots__ = ()  #151 (line in Coconut source)
class Twice(_coconut_data_fields_Twice[_coconut_typevar_Next_2], _coconut.typing.Generic[_coconut_typevar_Next_2]):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('x', 'y')  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        x: _coconut_typevar_Next_2  #151 (line in Coconut source)
        y: _coconut_typevar_Next_2  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #151 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def on_state(fx: Teletype[T.Any]) -> T.Any:  #154 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #154 (line in Coconut source)
            if _coconut.isinstance(fx, GetLine) or _coconut.isinstance(fx, PutLine) or _coconut.isinstance(fx, Exit):  #154 (line in Coconut source)
                pass  #154 (line in Coconut source)
            else:  #154 (line in Coconut source)
                _coconut.match_must_be_total(fx)  #154 (line in Coconut source)
        if _coconut.isinstance(fx, GetLine):  #156 (line in Coconut source)
            cont = fx.cont  #156 (line in Coconut source)
            @_coconut_tco  #157 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #157 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
                if TYPE_CHECKING:  #157 (line in Coconut source)
                    _coconut_match_set_name_given = _coconut_sentinel  #157 (line in Coconut source)
                    _coconut_match_set_name_said = _coconut_sentinel  #157 (line in Coconut source)
                    given = _coconut_sentinel  #157 (line in Coconut source)
                    said = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #157 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #157 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #157 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
                _coconut_match_set_name_given = _coconut_match_temp_0[0]  #157 (line in Coconut source)
                _coconut_match_set_name_said = _coconut_match_temp_0[1]  #157 (line in Coconut source)
                if _coconut_match_kwargs:  #157 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
                given = _coconut_match_set_name_given  #157 (line in Coconut source)
                said = _coconut_match_set_name_said  #157 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #157 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((given, said))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)
                return _coconut_tail_call_of((bind))(put((given[1:], said)),  #159 (line in Coconut source)
                            (lambda _: pure(cont(given[0]))))  #160 (line in Coconut source)

            return (bind)(get, ((_coconut_lambda_0)))  #157 (line in Coconut source)
        if _coconut.isinstance(fx, PutLine):  #164 (line in Coconut source)
            line = fx.line  #164 (line in Coconut source)
            rest = fx.next  #164 (line in Coconut source)
            @_coconut_tco  #164 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #164 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_match_set_name_given = _coconut_sentinel  #164 (line in Coconut source)
                    _coconut_match_set_name_said = _coconut_sentinel  #164 (line in Coconut source)
                    given = _coconut_sentinel  #164 (line in Coconut source)
                    said = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #164 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #164 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #164 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                _coconut_match_set_name_given = _coconut_match_temp_1[0]  #164 (line in Coconut source)
                _coconut_match_set_name_said = _coconut_match_temp_1[1]  #164 (line in Coconut source)
                if _coconut_match_kwargs:  #164 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                given = _coconut_match_set_name_given  #164 (line in Coconut source)
                said = _coconut_match_set_name_said  #164 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #164 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((given, said))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
                return _coconut_tail_call_of((bind))(put((given, said + [line,])), (lambda _: pure(rest)))  #165 (line in Coconut source)

            return (bind)(get, ((_coconut_lambda_1)))  #164 (line in Coconut source)
        if _coconut.isinstance(fx, Exit):  #167 (line in Coconut source)
            return pure(())  #167 (line in Coconut source)


        raise _coconut.NotImplementedError  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('1 fx', {"fx": 'Teletype[T.Any]', "return": 'T.Any'})  #154 (line in Coconut source)
    def on_state(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        if not _coconut_match_check_0:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, GetLine):  #156 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is GetLine and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, GetLine, 'GetLine', 1)  #156 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_3[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #156 (line in Coconut source)

                @_coconut_tco  #157 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #157 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_sentinel  #157 (line in Coconut source)
                        _coconut_match_set_name_said = _coconut_sentinel  #157 (line in Coconut source)
                        given = _coconut_sentinel  #157 (line in Coconut source)
                        said = _coconut_sentinel  #157 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #157 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #157 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #157 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
                    _coconut_match_set_name_given = _coconut_match_temp_0[0]  #157 (line in Coconut source)
                    _coconut_match_set_name_said = _coconut_match_temp_0[1]  #157 (line in Coconut source)
                    if _coconut_match_kwargs:  #157 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
                    given = _coconut_match_set_name_given  #157 (line in Coconut source)
                    said = _coconut_match_set_name_said  #157 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #157 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((given, said))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)
                    return _coconut_tail_call_of((bind))(put((given[1:], said)),  #159 (line in Coconut source)
                                (lambda _: pure(cont(given[0]))))  #160 (line in Coconut source)

                return _coconut_tail_call_of((bind))(get, ((_coconut_lambda_0)))  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PutLine):  #164 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is PutLine and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, PutLine, 'PutLine', 2)  #164 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_5[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                line = _coconut_match_set_name_line  #164 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #164 (line in Coconut source)

                @_coconut_tco  #164 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #164 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
                    if TYPE_CHECKING:  #164 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_sentinel  #164 (line in Coconut source)
                        _coconut_match_set_name_said = _coconut_sentinel  #164 (line in Coconut source)
                        given = _coconut_sentinel  #164 (line in Coconut source)
                        said = _coconut_sentinel  #164 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #164 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #164 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #164 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                    _coconut_match_set_name_given = _coconut_match_temp_1[0]  #164 (line in Coconut source)
                    _coconut_match_set_name_said = _coconut_match_temp_1[1]  #164 (line in Coconut source)
                    if _coconut_match_kwargs:  #164 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((given, said))', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
                    given = _coconut_match_set_name_given  #164 (line in Coconut source)
                    said = _coconut_match_set_name_said  #164 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #164 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((given, said))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
                    return _coconut_tail_call_of((bind))(put((given, said + [line,])), (lambda _: pure(rest)))  #165 (line in Coconut source)

                return _coconut_tail_call_of((bind))(get, ((_coconut_lambda_1)))  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Exit):  #167 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Exit and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Exit, 'Exit', 0)  #167 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #167 (line in Coconut source)



        if _coconut_match_check_0 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def on_state', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




def test_makeFree() -> None:  #170 (line in Coconut source)
    @do  #171 (line in Coconut source)
    async def greet() -> FreeMonad[T.Any]:  #172 (line in Coconut source)
        name = await getLine  #173 (line in Coconut source)
        await putLine(f"Hi, {name}!")  #174 (line in Coconut source)
        again = await getLine  #175 (line in Coconut source)
        return putLine(line=again)  #176 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(greet, None, lambda: {"FreeMonad": lambda: FreeMonad, "T": lambda: T})  #171 (line in Coconut source)


    program: T.Any = (bind)(foldFree(on_state, greet()), (lambda _: get))  #178 (line in Coconut source)
    assert evalState(program, (["Ann", "bye"], []))[1] == ["Hi, Ann!", "bye"]  #179 (line in Coconut source)
    assert "takes line" in str(raised(lambda: putLine()))  #180 (line in Coconut source)
    assert "takes line" in str(raised(lambda: putLine("a", "b")))  #181 (line in Coconut source)

    question = makeFree(Ask)  #183 (line in Coconut source)
    assert (  #184 (line in Coconut source)
        foldFree((lambda fx: Identity(fx.both(fx.question, 1))), question("?"))  #185 (line in Coconut source)
        == Identity(("?", 1)))  #186 (line in Coconut source)

    assert "more than one field" in str(raised(lambda: makeFreeCon(Twice)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_makeFree)  #170 (line in Coconut source)


def test_makeFree_in_FreeT() -> None:  #192 (line in Coconut source)
    _, say, _ = makeFree(Teletype, FreeT.liftF)  #193 (line in Coconut source)
    twice: T.Any = (bind)(say("a"), (lambda _: say("b")))  #194 (line in Coconut source)
    assert FreeT.iter((lambda fx: [fx.line, *fx.next]), fmap(const([]), twice)) == ["a", "b"]  #195 (line in Coconut source)


# The other free monads and applicatives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_makeFree_in_FreeT)  #192 (line in Coconut source)


class Fetch(_coconut.collections.namedtuple("Fetch", ('keys', 'cont'))):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('keys', 'cont')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys, cont,) = _coconut.data_field_getters(2)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Fetch:  #202 (line in Coconut source)
        return Fetch(self.keys, _coconut_base_compose(self.cont, (func, 0, False)))  #202 (line in Coconut source)


    def __ap__(self, other: Fetch) -> Fetch:  #204 (line in Coconut source)
        return Fetch(self.keys + other.keys, lambda found: self.cont(found)(other.cont(found)))  #205 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys', 'cont'))  #205 (line in Coconut source)

def _logged(keys: T.Any, others: T.Any, x: T.Any) -> T.Any:  #208 (line in Coconut source)
    return ([keys, *others], x)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #208 (line in Coconut source)


def test_free_ap() -> None:  #211 (line in Coconut source)
    fetch: T.Any = lambda key: FreeAp.liftF(Fetch([key,], lambda found: found[key]))  #212 (line in Coconut source)
    db = {"a": "b", "b": "c", "c": "d"}  #213 (line in Coconut source)
    rounds: T.Any = lambda m: FreeAp.iter(  #214 (line in Coconut source)
        (lambda fx: _logged(fx.keys, *fx.cont(db))), fmap((lambda x: ([], x)), m))  #215 (line in Coconut source)
    assert rounds(liftA2((_coconut.operator.add), fetch("a"), fetch("b"))) == ([["a", "b"],], "bc")  #217 (line in Coconut source)
    assert rounds(sequenceA([fetch("a"), fetch("b"), pure("x"), fetch("c")])) == (  #218 (line in Coconut source)
        [["a", "b", "c"],], ["b", "c", "x", "d"])  #219 (line in Coconut source)

    @do  #222 (line in Coconut source)
    async def later() -> FreeAp.FreeAp[T.Any]:  #223 (line in Coconut source)
        key, other = await liftA2((lambda x, y: (x, y)), fetch("a"), fetch("a"))  #224 (line in Coconut source)
        return liftA2((_coconut.operator.add), fetch(key), fetch(other))  #225 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(later, None, lambda: {"FreeAp": lambda: FreeAp, "T": lambda: T})  #222 (line in Coconut source)


    assert rounds(later()) == ([["a", "a"], ["b", "b"]], "cc")  #227 (line in Coconut source)
    assert FreeAp.foldFree((lambda fx: Identity(fx.cont(db))), later()) == Identity("cc")  #228 (line in Coconut source)
    assert FreeAp.retract(FreeAp.wrap([FreeAp.liftF([1, 2]), FreeAp.liftF([3,])])) == [  #229 (line in Coconut source)
        1, 2, 3]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_free_ap)  #211 (line in Coconut source)


def test_church() -> None:  #234 (line in Coconut source)
    program: T.Any = Church.F(lambda done, step: step(PutLine("hi", done(5))))  #235 (line in Coconut source)
    shown: T.Any = lambda fx: [fx.line, *fx.next]  #236 (line in Coconut source)
    assert Church.runF(program, (lambda x: [x,]), shown) == ["hi", 5]  #237 (line in Coconut source)
    both = (bind)(program, (lambda x: Church.liftF(PutLine("bye", x + 1))))  #238 (line in Coconut source)
    assert Church.iter(shown, fmap((lambda x: [x,]), both)) == ["hi", "bye", 6]  #239 (line in Coconut source)
    assert Church.runF(Church.toF(Church.fromF(both)), (lambda x: [x,]), shown) == [  #240 (line in Coconut source)
        "hi", "bye", 6]  #241 (line in Coconut source)
    assert Church.foldF((lambda fx: Just(fx.next)), both) == Just(6)  #243 (line in Coconut source)
    assert Church.retract((bind)(Church.liftF([1, 2]), (lambda x: Church.liftF([x, x])))) == [  #244 (line in Coconut source)
        1, 1, 2, 2]  #245 (line in Coconut source)
    assert Church.runF(Church.cutoff(1, both), (lambda x: [x,]), shown) == ["hi", nothing]  #247 (line in Coconut source)
    louder: T.Any = lambda fx: PutLine(fx.line + "!", fx.next)  #248 (line in Coconut source)
    assert Church.runF(Church.hoistF(louder, both), (lambda x: [x,]), shown) == [  #249 (line in Coconut source)
        "hi!", "bye!", 6]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_church)  #234 (line in Coconut source)


def test_alternative() -> None:  #254 (line in Coconut source)
    given = {"v": 1, "name": "x"}  #255 (line in Coconut source)
    find: T.Any = lambda key: Just(given[key]) if key in given else nothing  #256 (line in Coconut source)
    verbose = (alt)((alt)(Alt.liftAlt("verbose"), Alt.liftAlt("v")), pure(0))  #257 (line in Coconut source)
    assert Alt.runAlt(find, verbose) == Just(1)  #258 (line in Coconut source)
    assert Alt.runAlt(find, (alt)(Alt.liftAlt("z"), pure(0))) == Just(0)  #259 (line in Coconut source)
    pair = (ap)(fmap((lambda x: lambda y: (x, y)), Alt.liftAlt("name")), verbose)  #260 (line in Coconut source)
    assert Alt.runAlt(find, pair) == Just(("x", 1))  #261 (line in Coconut source)
    assert Alt.runAlt(_coconut_base_compose(Alt.liftAlt, (const([1, 2]), 0, False)), pair) == [  #262 (line in Coconut source)
        (1, 1), (1, 2), (1, 1), (1, 2), (1, 0), (2, 1), (2, 2), (2, 1), (2, 2), (2, 0)]  #263 (line in Coconut source)
    assert (  #265 (line in Coconut source)
        Alt.runAlt(  #266 (line in Coconut source)
            find, Alt.hoistAlt((lambda s: "name" if s == "a" else s), Alt.liftAlt("a")))  #267 (line in Coconut source)
        == Just("x"))  #269 (line in Coconut source)
    assert (asTypeOf)(Alt.runAlt(find, (asTypeOf)(empty, verbose)), nothing) == nothing  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternative)  #254 (line in Coconut source)


def test_applicative_transformer() -> None:  #274 (line in Coconut source)
    step: T.Any = (ap)(fmap((lambda x: lambda y: x + y), ApT.liftApT([1, 2])), ApT.liftApT([10,]))  #275 (line in Coconut source)
    assert ApT.runApT(ident, (((lambda _coconut_obj: _coconut_obj.runIdentity) if TYPE_CHECKING else _coconut.operator.attrgetter("runIdentity"))), step) == [11, 12]  #276 (line in Coconut source)
    around: T.Any = (ap)(fmap((lambda x: lambda y: x + y), ApT.liftApO(Just(1))), ApT.liftApT(  #277 (line in Coconut source)
        [10, 20]))  #278 (line in Coconut source)
    assert ApT.runApT(ident, ((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), around) == [11, 21]  #280 (line in Coconut source)
    assert ApT.runApT_((lambda xs: [len(xs),]), ((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), around) == [2,]  #281 (line in Coconut source)
    assert ApT.runApT(ident, ((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), ApT.hoistApT((_coconut.operator.itemgetter((_coconut.slice(None, 1)))), around)) == [11,]  #282 (line in Coconut source)
    joined = ApT.joinApT(around)  #283 (line in Coconut source)
    assert fmap((lambda m: runAp_((lambda xs: [xs,]), m)), joined) == Just([[10, 20],])  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative_transformer)  #274 (line in Coconut source)


def test_trans_free() -> None:  #287 (line in Coconut source)
    program: T.Any = (bind)(FreeT.liftF(PutLine("a", 1)),  #288 (line in Coconut source)
        (lambda x: FreeT.liftF(PutLine("b", x + 1))))  #289 (line in Coconut source)
    assert FreeT.iter((lambda fx: [fx.line, *fx.next]), fmap((lambda x: [x,]), program)) == [  #291 (line in Coconut source)
        "a", "b", 2]  #292 (line in Coconut source)
    assert FreeT.retract((bind)(FreeT.liftF([1, 2]), (lambda x: FreeT.liftF([x, x])))) == [  #294 (line in Coconut source)
        1, 1, 2, 2]  #295 (line in Coconut source)
    assert (asTypeOf)(FreeT.iterM(((lambda _coconut_obj: _coconut_obj.next) if TYPE_CHECKING else _coconut.operator.attrgetter("next")), program), Just(0)) == Just(2)  #297 (line in Coconut source)
    again = FreeT.free(FreeT.runFree(program))  #298 (line in Coconut source)
    assert FreeT.iter((lambda fx: [fx.line, *fx.next]), fmap((lambda x: [x,]), again)) == [  #299 (line in Coconut source)
        "a", "b", 2]  #300 (line in Coconut source)
    assert runIter(iterOnce(Left(5))) == Left(5)  #302 (line in Coconut source)
    assert (either_later)(runIter(iterOnce(Right(iterOnce(Left(5)))))) == Left(5)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trans_free)  #287 (line in Coconut source)


if TYPE_CHECKING:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    def either_later(step: T.Any) -> T.Any:  #306 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        if _coconut.isinstance(step, Right):  #308 (line in Coconut source)
            m = _coconut.data_fields_tuple(_coconut.fields_of(Right)(step))[0]  #308 (line in Coconut source)
            return runIter(m)  #308 (line in Coconut source)
        return step  #309 (line in Coconut source)


else:  #306 (line in Coconut source)
    @_coconut_tco  #306 (line in Coconut source)
    @_coconut_match_params('0 step', {"step": 'T.Any', "return": 'T.Any'})  #306 (line in Coconut source)
    def either_later(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        if not _coconut_match_check_1:  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right):  #308 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_9[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_1 = True  #308 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #308 (line in Coconut source)
                        _coconut_match_check_1 = None  #308 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #308 (line in Coconut source)
            if _coconut_match_check_1:  #308 (line in Coconut source)
                m = _coconut_match_set_name_m  #308 (line in Coconut source)

                return _coconut_tail_call_of(runIter)(m)  #308 (line in Coconut source)

        if not _coconut_match_check_1:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("step" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("step")  #309 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_temp_10  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_1 = True  #309 (line in Coconut source)
            if _coconut_match_check_1:  #309 (line in Coconut source)
                step = _coconut_match_set_name_step  #309 (line in Coconut source)

                return step  #309 (line in Coconut source)



        if not _coconut_match_check_1:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def either_later', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #306 (line in Coconut source)




def test_wrapT() -> None:  #312 (line in Coconut source)
    @do  #313 (line in Coconut source)
    async def program() -> StateT[int, FreeMonad, int]:  #314 (line in Coconut source)
        n = await get  #315 (line in Coconut source)
        await put(n + 1)  #316 (line in Coconut source)
        return wrapT(PutLine("next", get))  #317 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"StateT": lambda: StateT, "int": lambda: int, "FreeMonad": lambda: FreeMonad})  #313 (line in Coconut source)


    assert (foldFree)(lambda fx: Just(fx.next), evalStateT(program(), 1)) == Just(2)  #319 (line in Coconut source)


# Comonads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrapT)  #312 (line in Coconut source)


nats: T.Any = coiter((lambda n: Just(n + 1) if n < 3 else nothing), 0)  #325 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #325 (line in Coconut source)


def test_cofree() -> None:  #328 (line in Coconut source)
    assert unwrap(nats).x.head == 1  #329 (line in Coconut source)
    assert unwrap(NonEmpty(1, [2, 3])) == Just(NonEmpty(2, [3,]))  #330 (line in Coconut source)
    assert unwrap(NonEmpty(1, [])) == nothing  #331 (line in Coconut source)
    assert unwrap(Node(1, [Node(2, []),])) == [Node(2, []),]  #332 (line in Coconut source)
    assert unwrap(EnvT("e", NonEmpty(1, [2,]))) == Just(EnvT("e", NonEmpty(2, [])))  #333 (line in Coconut source)
    assert lower(nats) == Just(1)  #334 (line in Coconut source)

    tree: T.Any = Cofree("a", [Cofree("b", []), Cofree("c", [Cofree("d", []),])])  #336 (line in Coconut source)
    assert view(telescoped([ix(1), ix(0)]), tree) == "d"  #337 (line in Coconut source)
    assert view(telescoped([]), tree) == "a"  #338 (line in Coconut source)
    assert (list)(toList(over(telescoped([ix(1),]), str.upper, tree))) == [  #339 (line in Coconut source)
        "a", "b", "C", "d"]  #340 (line in Coconut source)
    assert (list)(toList(over(telescoped_([ix(1),]), _coconut_partial(fmap, str.upper), tree))) == [  #342 (line in Coconut source)
        "a", "b", "C", "D"]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofree)  #328 (line in Coconut source)


def test_cofreeT() -> None:  #347 (line in Coconut source)
    w: T.Any = cofree(CofreeF(1, [cofree(CofreeF(2, [])),]))  #348 (line in Coconut source)
    assert extract(w) == 1  #349 (line in Coconut source)
    assert headF(runCofree(w)) == 1  #350 (line in Coconut source)
    assert [extract(v) for v in tailF(runCofree(w))] == [2,]  #351 (line in Coconut source)
    assert [extract(v) for v in unwrap(w)] == [2,]  #352 (line in Coconut source)
    assert (list)(toList(fmap(_coconut_partial((_coconut.operator.mul), 10), w))) == [10, 20]  #353 (line in Coconut source)
    assert (list)((toList)(extend((lambda v: sum(toList(v))), w))) == [3, 2]  #354 (line in Coconut source)
    assert (fmap)(_coconut_base_compose(toList, (list, 0, False)), traverse((lambda x: Just(x + 1)), w)) == Just([2, 3])  #355 (line in Coconut source)
    assert lower(w) == Identity(1)  #356 (line in Coconut source)
    assert (list)(toList(transCofreeT((lambda ws: ws * 2), w))) == [1, 2, 2]  #357 (line in Coconut source)
    assert (list)(toList(cohoist(ident, w))) == [1, 2]  #358 (line in Coconut source)
    branching: T.Any = (bind)(w, (lambda x: cofree(CofreeF(x, [cofree(CofreeF(-x, [])),]))))  #359 (line in Coconut source)
    assert (list)(toList(branching)) == [1, -1, 2, -2]  #360 (line in Coconut source)
    counting: T.Any = coiterT(  #361 (line in Coconut source)
        (lambda v: [fmap(_coconut_complex_partial((_coconut_minus), {1: 1}, 2, ()), v),] if extract(v) > 0 else []), Env("e", 2))  #362 (line in Coconut source)
    assert isinstance(counting, CofreeT)  #364 (line in Coconut source)
    assert ask(counting) == "e"  #365 (line in Coconut source)
    assert extract(unwrap(unwrap(counting)[0])[0]) == 0  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cofreeT)  #347 (line in Coconut source)


def test_coiterT() -> None:  #369 (line in Coconut source)
    doubling: T.Any = unfoldT((lambda v: extract(v) * 2), Identity(1))  #370 (line in Coconut source)
    assert extract(doubling) == 1  #371 (line in Coconut source)
    x, rest = runCoiter(doubling)  #372 (line in Coconut source)
    assert (x, extract(rest), extract(unwrap(rest).runIdentity)) == (1, 2, 4)  #373 (line in Coconut source)
    assert extract(unwrap(fmap(str, doubling)).runIdentity) == "2"  #374 (line in Coconut source)
    assert lower(doubling) == Identity(1)  #375 (line in Coconut source)
    assert extract(unwrap(extend((lambda v: extract(v) + 1), doubling)).runIdentity) == 3  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coiterT)  #369 (line in Coconut source)


def test_comonad_classes() -> None:  #379 (line in Coconut source)
    inner = EnvT("env", Store(_coconut_partial((_coconut.operator.mul), 2), 5))  #380 (line in Coconut source)
    assert ask(inner) == "env"  #381 (line in Coconut source)
    assert asks(len, inner) == 3  #382 (line in Coconut source)
    assert pos(inner) == 5  #383 (line in Coconut source)
    assert peek(3, inner) == 6  #384 (line in Coconut source)
    assert peeks(_coconut_partial((_coconut.operator.add), 1), inner) == 12  #385 (line in Coconut source)
    assert experiment((lambda s: [s, s + 1]), inner) == [10, 12]  #386 (line in Coconut source)
    assert lowerPos(inner) == 5  #387 (line in Coconut source)
    assert lowerPeek(1, inner) == 2  #388 (line in Coconut source)
    assert pos(lowerEnvT(inner)) == 5  #389 (line in Coconut source)
    assert ask(StoreT(Env("e", _coconut_partial((_coconut.operator.mul), 2)), 1)) == "e"  #390 (line in Coconut source)
    traced: T.Any = EnvT("env", Traced(lambda m: len((asTypeOf)(m, ""))))  #391 (line in Coconut source)
    assert trace("abc", traced) == 3  #392 (line in Coconut source)
    assert traces((lambda n: "x" * (n + 1)), traced) == 1  #393 (line in Coconut source)
    assert "Comonad" in str(raised(lambda: ask(5)))  #394 (line in Coconut source)
    assert extract(IdentityT(Env("e", 1))) == 1  #395 (line in Coconut source)
    assert ask(IdentityT(Env("e", 1))) == "e"  #396 (line in Coconut source)
    assert extend(ask, IdentityT(Env("e", 1))) == IdentityT(Env("e", "e"))  #397 (line in Coconut source)
    assert decompose(compose([Just(1),])) == [Just(1),]  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comonad_classes)  #379 (line in Coconut source)


def test_fixes() -> None:  #401 (line in Coconut source)
    # a spreadsheet, where each cell is computed from others:
    factorial: T.Any = Store((lambda n: lambda w: n * peeks(_coconut_complex_partial((_coconut_minus), {1: 1}, 2, ()), w) if n > 0 else 1), 5)  #403 (line in Coconut source)
    assert extract(kfix(factorial)) == 120  #404 (line in Coconut source)
    assert peek(3, kfix(factorial)) == 6  #405 (line in Coconut source)
    evens: T.Any = lambda w: 0 if pos(w) == 0 else peeks(_coconut_complex_partial((_coconut_minus), {1: 1}, 2, ()), w) + 2  #406 (line in Coconut source)
    assert peek(4, cfix(evens, Store(ident, 0))) == 8  #407 (line in Coconut source)
    assert show(CofreeF(1, [2,])) == "1 :< [2]"  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fixes)  #401 (line in Coconut source)
