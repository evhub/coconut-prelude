#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28e70525

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Core: rules, and how a build decides which to run.

Everything that can be built has a key, whose type says what kind of rule is
for it (a FileQ for a file, an OracleQ for a question). Its result is kept
with the keys that its rule needed, and when it changed. In the next build,
it's enough to check those: if none has changed since, the result is still
right.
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



import itertools as _itertools  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.foldable import mapM_  #15 (line in Coconut source)
from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.io import unIO  #16 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #16 (line in Coconut source)
from prelude.base.show import show  #17 (line in Coconut source)
from prelude.base.trampoline import Bind  #18 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import Bool  #19 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Right  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import either  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.GHC.Stack import _called_from  #33 (line in Coconut source)
from prelude.GHC.Stack import prettySrcLoc  #33 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #34 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #35 (line in Coconut source)
from prelude.Data.IORef import IORef  #36 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #36 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #36 (line in Coconut source)
from prelude.Data.IORef import newIORef  #36 (line in Coconut source)
from prelude.Data.IORef import readIORef  #36 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #37 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import ShakeException  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorMultipleRulesMatch  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorNoApply  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorNoRuleToBuildType  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorRuleDefinedMultipleTimes  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorRuleRecursion  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import capture  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import runAction  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import tryAction  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import withEnv  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import within  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Error  #55 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #55 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #55 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import Pool  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolException  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolResume  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolStart  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import addPool  #56 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import Record  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import Storage  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import writeRecord  #63 (line in Coconut source)


# Results:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #69 (line in Coconut source)
class RuleResult(_coconut.typing.Generic[_coconut_typevar_A_0]):  #69 (line in Coconut source)
    """
    type family RuleResult key
    -- a base class of keys, and of oracles' questions, whose type parameter is
    --  the type of the result: data GhcVersion() from RuleResult[str]
    """  #74 (line in Coconut source)


class _coconut_union_RunMode(_coconut.union_base):  #77 (line in Coconut source)
    """
    data RunMode = RunDependenciesSame | RunDependenciesChanged
    -- whether anything that a rule needed the last time has changed since
    """  #81 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RunDependenciesSame], _coconut.typing.Type[RunDependenciesChanged]], ...]]'  #77 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RunMode]]'  #77 (line in Coconut source)
    else:  #77 (line in Coconut source)
        _coconut_union_variants = ('RunDependenciesSame', 'RunDependenciesChanged')  #77 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RunMode = _coconut.class_named(_coconut_py_str('RunMode'))(_coconut_union_RunMode)  #77 (line in Coconut source)
class RunDependenciesSame(_coconut_union_RunMode, _coconut.collections.namedtuple("RunDependenciesSame", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class RunDependenciesChanged(_coconut_union_RunMode, _coconut.collections.namedtuple("RunDependenciesChanged", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)



if TYPE_CHECKING:  #77 (line in Coconut source)
    RunMode: _coconut.typing.TypeAlias = RunDependenciesSame | RunDependenciesChanged  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _coconut_union_RunMode.__union_variants__ = (RunDependenciesSame, RunDependenciesChanged)  #77 (line in Coconut source)
    _coconut_union_RunMode.__union__ = _coconut_union_RunMode  #77 (line in Coconut source)
    RunMode = _coconut_union_RunMode  #77 (line in Coconut source)

class _coconut_union_RunChanged(_coconut.union_base):  #86 (line in Coconut source)
    """
    data RunChanged
    -- what a rule did: nothing, only changed what's kept, or ran again, with
    --  the same result or another one
    """  #91 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChangedNothing], _coconut.typing.Type[ChangedStore], _coconut.typing.Type[ChangedRecomputeSame], _coconut.typing.Type[ChangedRecomputeDiff]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RunChanged]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('ChangedNothing', 'ChangedStore', 'ChangedRecomputeSame', 'ChangedRecomputeDiff')  #86 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RunChanged = _coconut.class_named(_coconut_py_str('RunChanged'))(_coconut_union_RunChanged)  #86 (line in Coconut source)
class ChangedNothing(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedNothing", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class ChangedStore(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedStore", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

class ChangedRecomputeSame(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedRecomputeSame", ()), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ()  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)

class ChangedRecomputeDiff(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedRecomputeDiff", ()), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)



if TYPE_CHECKING:  #86 (line in Coconut source)
    RunChanged: _coconut.typing.TypeAlias = ChangedNothing | ChangedStore | ChangedRecomputeSame | ChangedRecomputeDiff  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_RunChanged.__union_variants__ = (ChangedNothing, ChangedStore, ChangedRecomputeSame, ChangedRecomputeDiff)  #86 (line in Coconut source)
    _coconut_union_RunChanged.__union__ = _coconut_union_RunChanged  #86 (line in Coconut source)
    RunChanged = _coconut_union_RunChanged  #86 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #104 (line in Coconut source)
if TYPE_CHECKING:  #98 (line in Coconut source)
    class _coconut_data_fields_RunResult(_coconut.typing.Tuple['RunChanged', 'bytes', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #98 (line in Coconut source)
        __match_args__ = ('runChanged', 'runStore', 'runValue')  #98 (line in Coconut source)
        def __new__(cls, runChanged: 'RunChanged', runStore: 'bytes', runValue: '_coconut_typevar_A_1'):  #98 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #98 (line in Coconut source)
        @_coconut.property  #98 (line in Coconut source)
        def runChanged(self) -> 'RunChanged':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
        @_coconut.property  #98 (line in Coconut source)
        def runStore(self) -> 'bytes':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
        @_coconut.property  #98 (line in Coconut source)
        def runValue(self) -> '_coconut_typevar_A_1':  #98 (line in Coconut source)
            raise _coconut.NotImplementedError()  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    class _coconut_data_fields_RunResult(_coconut.NamedTuple("RunResult", [("runChanged", 'RunChanged'), ("runStore", 'bytes'), ("runValue", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #98 (line in Coconut source)
        __slots__ = ()  #98 (line in Coconut source)
class RunResult(_coconut_data_fields_RunResult[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #98 (line in Coconut source)
    """
    data RunResult value
    -- runStore is kept for the next build
    """  #102 (line in Coconut source)

    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('runChanged', 'runStore', 'runValue')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        runChanged: RunChanged  #98 (line in Coconut source)
        runStore: bytes  #98 (line in Coconut source)
        runValue: _coconut_typevar_A_1  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runChanged, runStore, runValue,) = _coconut.data_field_getters(3)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

    def __fmap__(  #104 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> RunResult[_coconut_typevar_B_0]:  #105 (line in Coconut source)
        return RunResult(  #104 (line in Coconut source)
            self.runChanged, self.runStore, func(self.runValue))  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runChanged', 'runStore', 'runValue'))  #104 (line in Coconut source)

class Trace(_coconut.NamedTuple("Trace", [("traceMessage", 'str'), ("traceStart", 'float'), ("traceEnd", 'float')])):  #109 (line in Coconut source)
    """
    data Trace
    -- something that a rule did, from and until when (in seconds since the
    --  build started)
    """  #114 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('traceMessage', 'traceStart', 'traceEnd')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        traceMessage: str  #109 (line in Coconut source)
        traceStart: float  #109 (line in Coconut source)
        traceEnd: float  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (traceMessage, traceStart, traceEnd,) = _coconut.data_field_getters(3)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('traceMessage', 'traceStart', 'traceEnd'))  #109 (line in Coconut source)

class Entry(_coconut.NamedTuple("Entry", [("number", 'int'), ("key", 'T.Any'), ("status", 'IORef[Status]')])):  #117 (line in Coconut source)
    """A key that has been needed. There's one for each key."""  #118 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('number', 'key', 'status')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        number: int  #117 (line in Coconut source)
        key: T.Any  #117 (line in Coconut source)
        status: IORef[Status]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, key, status,) = _coconut.data_field_getters(3)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #119 (line in Coconut source)
        return self is other  #119 (line in Coconut source)


    def __hash__(self) -> int:  #121 (line in Coconut source)
        return id(self)  #121 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'key', 'status'))  #121 (line in Coconut source)

class Result(_coconut.NamedTuple("Result", [("value", 'T.Any'), ("store", 'bytes'), ("built", 'int'), ("changed", 'int'), ("depends", 'T.Tuple[T.Tuple[Entry, ...], ...]'), ("execution", 'float'), ("traces", 'T.Tuple[Trace, ...]')])):  #124 (line in Coconut source)
    """
    What a rule gave: in which build it ran, in which one the value was last
    different, and what it needed, as groups that were needed together.
    """  #136 (line in Coconut source)


    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('value', 'store', 'built', 'changed', 'depends', 'execution', 'traces')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        value: T.Any  #124 (line in Coconut source)
        store: bytes  #124 (line in Coconut source)
        built: int  #124 (line in Coconut source)
        changed: int  #124 (line in Coconut source)
        depends: T.Tuple[T.Tuple[Entry, ...], ...]  #124 (line in Coconut source)
        execution: float  #124 (line in Coconut source)
        traces: T.Tuple[Trace, ...]  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, store, built, changed, depends, execution, traces,) = _coconut.data_field_getters(7)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'store', 'built', 'changed', 'depends', 'execution', 'traces'))  #124 (line in Coconut source)

if TYPE_CHECKING:  #139 (line in Coconut source)
    Waiting = _coconut.TypeAliasType("Waiting", 'T.Tuple[_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], ...]')  # type: _coconut.typing.TypeAlias  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    Waiting = _coconut_type_alias('Waiting', 'T.Tuple[_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], ...]', _coconut.globals())  #139 (line in Coconut source)



class _coconut_union_Status(_coconut.union_base):  #142 (line in Coconut source)
    """What's known about a key in this build."""  #143 (line in Coconut source)
    # it has never been built, or it was in an earlier build (so there's no value yet)
    __slots__ = ()  #142 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Missing], _coconut.typing.Type[Loaded], _coconut.typing.Type[Running], _coconut.typing.Type[Ready], _coconut.typing.Type[Failed]], ...]]'  #142 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Status]]'  #142 (line in Coconut source)
    else:  #142 (line in Coconut source)
        _coconut_union_variants = ('Missing', 'Loaded', 'Running', 'Ready', 'Failed')  #142 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Status = _coconut.class_named(_coconut_py_str('Status'))(_coconut_union_Status)  #142 (line in Coconut source)
class Missing(_coconut_union_Status, _coconut.collections.namedtuple("Missing", ()), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ()  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)

class Loaded(_coconut_union_Status, _coconut.NamedTuple("Loaded", [("old", 'Result')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('old',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        old: Result  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (old,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('old',))  #146 (line in Coconut source)
# it's being built or checked, and this is what goes on when it's done
class Running(_coconut_union_Status, _coconut.NamedTuple("Running", [("waiting", 'Waiting'), ("before", '_coconut.typing.Optional[Result]')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('waiting', 'before')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        waiting: Waiting  #148 (line in Coconut source)
        before: _coconut.typing.Optional[Result]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (waiting, before,) = _coconut.data_field_getters(2)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('waiting', 'before'))  #148 (line in Coconut source)
class Ready(_coconut_union_Status, _coconut.NamedTuple("Ready", [("result", 'Result')]), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('result',)  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        result: Result  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #149 (line in Coconut source)
class Failed(_coconut_union_Status, _coconut.NamedTuple("Failed", [("error", 'BaseException'), ("before", '_coconut.typing.Optional[Result]')]), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('error', 'before')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        error: BaseException  #150 (line in Coconut source)
        before: _coconut.typing.Optional[Result]  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error, before,) = _coconut.data_field_getters(2)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error', 'before'))  #150 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    Status: _coconut.typing.TypeAlias = Missing | Loaded | Running | Ready | Failed  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    _coconut_union_Status.__union_variants__ = (Missing, Loaded, Running, Ready, Failed)  #142 (line in Coconut source)
    _coconut_union_Status.__union__ = _coconut_union_Status  #142 (line in Coconut source)
    Status = _coconut_union_Status  #142 (line in Coconut source)

class BinaryOp(_coconut.NamedTuple("BinaryOp", [("putOp", '_coconut.typing.Callable[[T.Any], bytes]'), ("getOp", '_coconut.typing.Callable[[bytes], T.Any]')])):  #153 (line in Coconut source)
    """How keys are kept."""  #154 (line in Coconut source)


    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('putOp', 'getOp')  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        putOp: _coconut.typing.Callable[[T.Any], bytes]  #153 (line in Coconut source)
        getOp: _coconut.typing.Callable[[bytes], T.Any]  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (putOp, getOp,) = _coconut.data_field_getters(2)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('putOp', 'getOp'))  #153 (line in Coconut source)

class BuiltinRule(_coconut.NamedTuple("BuiltinRule", [("lint", '_coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]'), ("identity", '_coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]'), ("run", '_coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]'), ("binary", 'BinaryOp'), ("version", 'int'), ("location", 'str')])):  #157 (line in Coconut source)
    """
    data BuiltinRule
    -- a kind of rule: what to do for a key, given what was kept of its last
    --  result, whether a value is still right, and a value's identity (for
    --  sharing results)
    """  #170 (line in Coconut source)


    # Defining rules:


    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('lint', 'identity', 'run', 'binary', 'version', 'location')  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]  #157 (line in Coconut source)
        identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]  #157 (line in Coconut source)
        run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]  #157 (line in Coconut source)
        binary: BinaryOp  #157 (line in Coconut source)
        version: int  #157 (line in Coconut source)
        location: str  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lint, identity, run, binary, version, location,) = _coconut.data_field_getters(6)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lint', 'identity', 'run', 'binary', 'version', 'location'))  #157 (line in Coconut source)

class _coconut_union_UserRule(_coconut.union_base):  #176 (line in Coconut source)
    """
    data UserRule a
    -- the rules of a type that were added, and how to choose among them
    """  #180 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    if TYPE_CHECKING:  #176 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[One], _coconut.typing.Type[Unordered], _coconut.typing.Type[Priority], _coconut.typing.Type[Alternative], _coconut.typing.Type[Versioned]], ...]]'  #176 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UserRule]]'  #176 (line in Coconut source)
    else:  #176 (line in Coconut source)
        _coconut_union_variants = ('One', 'Unordered', 'Priority', 'Alternative', 'Versioned')  #176 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UserRule = _coconut.class_named(_coconut_py_str('UserRule'))(_coconut_union_UserRule)  #176 (line in Coconut source)
class One(_coconut_union_UserRule, _coconut.NamedTuple("One", [("rule", 'T.Any')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('rule',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        rule: T.Any  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rule,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rule',))  #181 (line in Coconut source)
class Unordered(_coconut_union_UserRule, _coconut.NamedTuple("Unordered", [("rules", 'T.Tuple[UserRule, ...]')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('rules',)  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        rules: T.Tuple[UserRule, ...]  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rules,) = _coconut.data_field_getters(1)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rules',))  #182 (line in Coconut source)
class Priority(_coconut_union_UserRule, _coconut.NamedTuple("Priority", [("level", 'float'), ("inside", 'UserRule')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('level', 'inside')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        level: float  #183 (line in Coconut source)
        inside: UserRule  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, inside,) = _coconut.data_field_getters(2)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'inside'))  #183 (line in Coconut source)
class Alternative(_coconut_union_UserRule, _coconut.NamedTuple("Alternative", [("inside", 'UserRule')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('inside',)  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        inside: UserRule  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inside,) = _coconut.data_field_getters(1)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inside',))  #184 (line in Coconut source)
class Versioned(_coconut_union_UserRule, _coconut.NamedTuple("Versioned", [("version", 'int'), ("inside", 'UserRule')]), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('version', 'inside')  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        version: int  #185 (line in Coconut source)
        inside: UserRule  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, inside,) = _coconut.data_field_getters(2)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'inside'))  #185 (line in Coconut source)


if TYPE_CHECKING:  #176 (line in Coconut source)
    UserRule: _coconut.typing.TypeAlias = One | Unordered | Priority | Alternative | Versioned  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    _coconut_union_UserRule.__union_variants__ = (One, Unordered, Priority, Alternative, Versioned)  #176 (line in Coconut source)
    _coconut_union_UserRule.__union__ = _coconut_union_UserRule  #176 (line in Coconut source)
    UserRule = _coconut_union_UserRule  #176 (line in Coconut source)

class Target(_coconut.NamedTuple("Target", [("name", 'str'), ("documentation", 'Maybe[str]')])):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('name', 'documentation')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        name: str  #188 (line in Coconut source)
        documentation: Maybe[str]  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, documentation,) = _coconut.data_field_getters(2)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    def __new__(cls, name: str, documentation: Maybe[str]=nothing):  #188 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, documentation))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #188 (line in Coconut source)
        _field_defaults = {"documentation": __new__.__defaults__[0]}  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'documentation'))  #188 (line in Coconut source)


class SRules(_coconut.NamedTuple("SRules", [("actions", 'T.Tuple[Action[T.Any], ...]'), ("builtinRules", 'frozendict[type, BuiltinRule]'), ("userRules", 'frozendict[type, T.Tuple[UserRule, ...]]'), ("targets", 'T.Tuple[Target, ...]'), ("helpSuffix", 'T.Tuple[str, ...]')])):  #191 (line in Coconut source)
    """All of the rules."""  #198 (line in Coconut source)


    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('actions', 'builtinRules', 'userRules', 'targets', 'helpSuffix')  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        actions: T.Tuple[Action[T.Any], ...]  #191 (line in Coconut source)
        builtinRules: frozendict[type, BuiltinRule]  #191 (line in Coconut source)
        userRules: frozendict[type, T.Tuple[UserRule, ...]]  #191 (line in Coconut source)
        targets: T.Tuple[Target, ...]  #191 (line in Coconut source)
        helpSuffix: T.Tuple[str, ...]  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actions, builtinRules, userRules, targets, helpSuffix,) = _coconut.data_field_getters(5)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)
    def __new__(cls,  #191 (line in Coconut source)
        actions: T.Tuple[Action[T.Any], ...]=(),  #192 (line in Coconut source)
        builtinRules: frozendict[type, BuiltinRule]=frozendict(),  #193 (line in Coconut source)
        userRules: frozendict[type, T.Tuple[UserRule, ...]]=frozendict(),  #194 (line in Coconut source)
        targets: T.Tuple[Target, ...]=(),  #195 (line in Coconut source)
        helpSuffix: T.Tuple[str, ...]=()):  #196 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (actions, builtinRules, userRules, targets, helpSuffix))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #191 (line in Coconut source)
        _field_defaults = {"actions": __new__.__defaults__[0], "builtinRules": __new__.__defaults__[1], "userRules": __new__.__defaults__[2], "targets": __new__.__defaults__[3], "helpSuffix": __new__.__defaults__[4]}  #191 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actions', 'builtinRules', 'userRules', 'targets', 'helpSuffix'))  #191 (line in Coconut source)

class RulesEnv(_coconut.NamedTuple("RulesEnv", [("opts", 'ShakeOptions'), ("rules", 'IORef[SRules]')])):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('opts', 'rules')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        opts: ShakeOptions  #201 (line in Coconut source)
        rules: IORef[SRules]  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, rules,) = _coconut.data_field_getters(2)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'rules'))  #201 (line in Coconut source)


#: type Rules a
#: -- defines rules
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #206 (line in Coconut source)
if TYPE_CHECKING:  #206 (line in Coconut source)
    Rules = _coconut.TypeAliasType("Rules", 'ReaderT[RulesEnv, IO, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    Rules = _coconut_type_alias('Rules', 'ReaderT[RulesEnv, IO, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #206 (line in Coconut source)



def _add_builtin(  #209 (line in Coconut source)
    allow: bool,  #210 (line in Coconut source)
    old: frozendict[type, BuiltinRule],  #211 (line in Coconut source)
    new: frozendict[type, BuiltinRule]  #212 (line in Coconut source)
    ) -> frozendict:  #213 (line in Coconut source)
    twice = [] if allow else [tp for tp in new if tp in old]  #214 (line in Coconut source)
    if twice:  #215 (line in Coconut source)
        tp = twice[0]  #216 (line in Coconut source)
        raise errorRuleDefinedMultipleTimes(  #217 (line in Coconut source)
            tp.__name__, [old[tp].location, new[tp].location])  #218 (line in Coconut source)
    return old | new  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_builtin)  #209 (line in Coconut source)


def _joined(opts: ShakeOptions, a: SRules, b: SRules) -> SRules:  #223 (line in Coconut source)
    return SRules(  #223 (line in Coconut source)
        a.actions + b.actions,  #224 (line in Coconut source)
        _add_builtin(  #225 (line in Coconut source)
            opts.shakeAllowRedefineRules, a.builtinRules, b.builtinRules  #226 (line in Coconut source)
        ) if b.builtinRules else a.builtinRules,  #227 (line in Coconut source)
        a.userRules | {  #228 (line in Coconut source)
            tp: a.userRules.get(tp, ()) + rules for tp, rules in b.userRules.items()},  #229 (line in Coconut source)
        a.targets + b.targets,  #231 (line in Coconut source)
        a.helpSuffix + b.helpSuffix)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #223 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def newRules(rules: SRules) -> Rules[Unit]:  #236 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: modifyIORef(env.rules, lambda old: _joined(env.opts, old, rules)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newRules)  #236 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def modifyRulesScoped(func: _coconut.typing.Callable[[SRules], SRules], rules: Rules[_coconut_typevar_A_3]) -> Rules[_coconut_typevar_A_3]:  #240 (line in Coconut source)
    """rules, with everything that they add changed by func."""  #241 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: (bind)(newIORef(SRules()), (lambda added: (bind)(rules.__local__(lambda e: e._replace(rules=added)).action(env),  #242 (line in Coconut source)
        (lambda x:  #243 (line in Coconut source)
        (seqM)(  #245 (line in Coconut source)
        (bind)(readIORef(added),  #243 (line in Coconut source)
            (lambda new: modifyIORef(env.rules, lambda old: _joined(env.opts, old, func(new))))),  #244 (line in Coconut source)
        pure(x)))))))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyRulesScoped)  #240 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def runRules(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[SRules]:  #249 (line in Coconut source)
    """
    runRules :: ShakeOptions -> Rules () -> IO (SRules [])
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(SRules())  #253 (line in Coconut source)
        , (lambda ref: (seqM)(runReaderT(rules, RulesEnv(opts, ref)), readIORef(ref))))  #254 (line in Coconut source)


#: getShakeOptionsRules :: Rules ShakeOptions
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRules)  #249 (line in Coconut source)


getShakeOptionsRules: Rules[ShakeOptions] = asks(((lambda _coconut_obj: _coconut_obj.opts) if TYPE_CHECKING else _coconut.operator.attrgetter("opts")))  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def ruleLocation() -> str:  #262 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #262 (line in Coconut source)
        "<unknown>", prettySrcLoc, _called_from("prelude.Development.Shake"))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ruleLocation)  #262 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def addBuiltinRuleEx(  #267 (line in Coconut source)
    tp: type,  #268 (line in Coconut source)
    binary: BinaryOp,  #269 (line in Coconut source)
    lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]],  #270 (line in Coconut source)
    identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]],  #271 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]  #272 (line in Coconut source)
    ) -> Rules[Unit]:  #273 (line in Coconut source)
    """
    addBuiltinRuleEx :: (RuleResult key ~ value, ...) => BuiltinLint key value -> BuiltinIdentity key value -> BuiltinRun key value -> Rules ()
    -- addBuiltinRule, given how to keep keys of type tp
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(addBuiltinRuleAt)(ruleLocation(), tp, binary, lint, identity, run)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuiltinRuleEx)  #267 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def addBuiltinRuleAt(  #281 (line in Coconut source)
    location: str,  #282 (line in Coconut source)
    tp: type,  #283 (line in Coconut source)
    binary: BinaryOp,  #284 (line in Coconut source)
    lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]],  #285 (line in Coconut source)
    identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]],  #286 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]  #287 (line in Coconut source)
    ) -> Rules[Unit]:  #288 (line in Coconut source)
    """addBuiltinRuleEx, for a rule that something else defines."""  #289 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(  #290 (line in Coconut source)
        SRules(  #291 (line in Coconut source)
            builtinRules=frozendict(  #292 (line in Coconut source)
                {tp: BuiltinRule(lint, identity, run, binary, 0, location)})))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuiltinRuleAt)  #281 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def noLint(key: T.Any, value: T.Any) -> IO[Maybe[str]]:  #299 (line in Coconut source)
    """
    noLint :: BuiltinLint key value
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLint)  #299 (line in Coconut source)


def noIdentity(key: T.Any, value: T.Any) -> Maybe[bytes]:  #306 (line in Coconut source)
    """
    noIdentity :: BuiltinIdentity key value
    """  #309 (line in Coconut source)
    return nothing  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noIdentity)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def addUserRule(rule: T.Any) -> Rules[Unit]:  #313 (line in Coconut source)
    """
    addUserRule :: Typeable a => a -> Rules ()
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(userRules=frozendict({type(rule): (One(rule),)})))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUserRule)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _wrapping(wrap: _coconut.typing.Callable[[UserRule], UserRule], rules: SRules) -> SRules:  #320 (line in Coconut source)
    return _coconut_tail_call_of(rules._replace)(  #320 (line in Coconut source)
        userRules=frozendict(  #321 (line in Coconut source)
            {tp: (wrap(Unordered(inside)),) for tp, inside in rules.userRules.items()}))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #320 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def priority(level: float, rules: Rules[_coconut_typevar_A_4]) -> Rules[_coconut_typevar_A_4]:  #327 (line in Coconut source)
    """
    priority :: Double -> Rules a -> Rules a
    -- when more than one rule matches, the ones with the greatest priority
    --  count. It's 1 by default, and 0.5 for patterns that aren't just names.
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut_partial(_wrapping, _coconut_partial(Priority, level)), rules)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(priority)  #327 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def alternatives(rules: Rules[_coconut_typevar_A_5]) -> Rules[_coconut_typevar_A_5]:  #336 (line in Coconut source)
    """
    alternatives :: Rules a -> Rules a
    -- when more than one of rules matches, the first counts
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut_partial(_wrapping, Alternative), rules)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternatives)  #336 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def versioned(version: int, rules: Rules[_coconut_typevar_A_6]) -> Rules[_coconut_typevar_A_6]:  #344 (line in Coconut source)
    """
    versioned :: Int -> Rules a -> Rules a
    -- changing the version is a way to run rules again after changing what
    --  they do
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)((lambda new: _wrapping(_coconut_partial(Versioned, version), new)._replace(builtinRules=frozendict({  #350 (line in Coconut source)
        tp: rule._replace(version=version) for tp, rule in new.builtinRules.items()})))  #351 (line in Coconut source)
        , rules)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versioned)  #344 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def action(act: Action[T.Any]) -> Rules[Unit]:  #355 (line in Coconut source)
    """
    action :: Action a -> Rules ()
    -- something to do in every build
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(actions=(act,)))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(action)  #355 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #363 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def withoutActions(rules: Rules[_coconut_typevar_A_7]) -> Rules[_coconut_typevar_A_7]:  #363 (line in Coconut source)
    """
    withoutActions :: Rules a -> Rules a
    -- rules without what they want (or any other action)
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(((lambda _coconut_obj: _coconut_obj._replace(actions=())) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", actions=())), rules)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutActions)  #363 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def addTarget(name: str) -> Rules[Unit]:  #371 (line in Coconut source)
    """
    addTarget :: String -> Rules ()
    -- adds a name to the targets that --help lists
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(targets=(Target(name),)))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTarget)  #371 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def withTargetDocs(docs: str, rules: Rules[Unit]) -> Rules[Unit]:  #379 (line in Coconut source)
    """
    withTargetDocs :: String -> Rules () -> Rules ()
    -- says what the targets in rules are, for --help
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(lambda new: new._replace(targets=tuple(  #384 (line in Coconut source)
        (Target(target.name, Just(maybe(docs, ident, target.documentation)))  #385 (line in Coconut source)
        for target in new.targets)))  #386 (line in Coconut source)
        , rules)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTargetDocs)  #379 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def withoutTargets(rules: Rules[_coconut_typevar_A_8]) -> Rules[_coconut_typevar_A_8]:  #390 (line in Coconut source)
    """
    withoutTargets :: Rules a -> Rules a
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(((lambda _coconut_obj: _coconut_obj._replace(targets=())) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", targets=())), rules)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutTargets)  #390 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def addHelpSuffix(text: str) -> Rules[Unit]:  #397 (line in Coconut source)
    """
    addHelpSuffix :: String -> Rules ()
    -- a line for the end of --help
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(helpSuffix=(text,)))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHelpSuffix)  #397 (line in Coconut source)


if TYPE_CHECKING:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    def _matches(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], version: int, level: Maybe[float], rule: UserRule) -> T.List[T.Any]:  #405 (line in Coconut source)
        # (each match with its priority and its version, and the rule itself)
        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #405 (line in Coconut source)
            if _coconut.isinstance(rule, One) or _coconut.isinstance(rule, Unordered) or _coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative) or _coconut.isinstance(rule, Versioned):  #405 (line in Coconut source)
                pass  #405 (line in Coconut source)
            else:  #405 (line in Coconut source)
                _coconut.match_must_be_total(rule)  #405 (line in Coconut source)
        if _coconut.isinstance(rule, One):  #413 (line in Coconut source)
            _coconut_case_rule_0 = rule.rule  #413 (line in Coconut source)
            return [(fromMaybe(1.0, level), version, _coconut_case_rule_0, x) for x in maybeToList(test(_coconut_case_rule_0))]  #414 (line in Coconut source)
        if _coconut.isinstance(rule, Unordered):  #415 (line in Coconut source)
            rules = rule.rules  #415 (line in Coconut source)
            return [found for rule in rules for found in _matches(test, version, level, rule)]  #416 (line in Coconut source)
        if _coconut.isinstance(rule, Priority):  #417 (line in Coconut source)
            own = rule.level  #417 (line in Coconut source)
            _coconut_case_inside_0 = rule.inside  #417 (line in Coconut source)
            return _matches(  #417 (line in Coconut source)
                test, version, Just(fromMaybe(own, level)), _coconut_case_inside_0)  #418 (line in Coconut source)
        if _coconut.isinstance(rule, Alternative):  #420 (line in Coconut source)
            _coconut_case_inside_1 = rule.inside  #420 (line in Coconut source)
            return _matches(  #420 (line in Coconut source)
                test, version, level, _coconut_case_inside_1)[:1]  #421 (line in Coconut source)
        if _coconut.isinstance(rule, Versioned):  #427 (line in Coconut source)
            _coconut_case_version_0 = rule.version  #428 (line in Coconut source)
            _coconut_case_inside_2 = rule.inside  #428 (line in Coconut source)
            return _matches(test, _coconut_case_version_0, level, _coconut_case_inside_2)  #428 (line in Coconut source)


        raise _coconut.NotImplementedError  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    @_coconut_match_params('4 test, version, level, rule', {"test": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "version": 'int', "level": 'Maybe[float]', "rule": 'UserRule', "return": 'T.List[T.Any]'})  #405 (line in Coconut source)
    def _matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #405 (line in Coconut source)

        while True:  #405 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #405 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #405 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #405 (line in Coconut source)
            if not _coconut_match_check_0:  #413 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #413 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #413 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #413 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #413 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3]  #413 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, One):  #413 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is One and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, One, 'One', 1)  #413 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #413 (line in Coconut source)
                            _coconut_match_set_name_rule = _coconut_match_temp_1[0]  #413 (line in Coconut source)
                            if not _coconut_match_kwargs:  #413 (line in Coconut source)
                                _coconut_match_check_0 = True  #413 (line in Coconut source)
                if _coconut_match_check_0:  #413 (line in Coconut source)
                    test = _coconut_match_set_name_test  #413 (line in Coconut source)
                    version = _coconut_match_set_name_version  #413 (line in Coconut source)
                    level = _coconut_match_set_name_level  #413 (line in Coconut source)
                    rule = _coconut_match_set_name_rule  #413 (line in Coconut source)

                    return [(fromMaybe(1.0, level), version, rule, x) for x in maybeToList(test(rule))]  #414 (line in Coconut source)

            if not _coconut_match_check_0:  #415 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #415 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #415 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #415 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #415 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3]  #415 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Unordered):  #415 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Unordered and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Unordered, 'Unordered', 1)  #415 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #415 (line in Coconut source)
                            _coconut_match_set_name_rules = _coconut_match_temp_3[0]  #415 (line in Coconut source)
                            if not _coconut_match_kwargs:  #415 (line in Coconut source)
                                _coconut_match_check_0 = True  #415 (line in Coconut source)
                if _coconut_match_check_0:  #415 (line in Coconut source)
                    test = _coconut_match_set_name_test  #415 (line in Coconut source)
                    version = _coconut_match_set_name_version  #415 (line in Coconut source)
                    level = _coconut_match_set_name_level  #415 (line in Coconut source)
                    rules = _coconut_match_set_name_rules  #415 (line in Coconut source)

                    return [found for rule in rules for found in _matches(test, version, level, rule)]  #416 (line in Coconut source)

            if not _coconut_match_check_0:  #417 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #417 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #417 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #417 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #417 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #417 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Priority):  #417 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Priority and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Priority, 'Priority', 2)  #417 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #417 (line in Coconut source)
                            _coconut_match_set_name_own = _coconut_match_temp_5[0]  #417 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_5[1]  #417 (line in Coconut source)
                            if not _coconut_match_kwargs:  #417 (line in Coconut source)
                                _coconut_match_check_0 = True  #417 (line in Coconut source)
                if _coconut_match_check_0:  #417 (line in Coconut source)
                    test = _coconut_match_set_name_test  #417 (line in Coconut source)
                    version = _coconut_match_set_name_version  #417 (line in Coconut source)
                    level = _coconut_match_set_name_level  #417 (line in Coconut source)
                    own = _coconut_match_set_name_own  #417 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #417 (line in Coconut source)

                    try:  #417 (line in Coconut source)
                        _coconut_tre_check_0 = _matches is _coconut_recursive_func_0  #417 (line in Coconut source)
                    except _coconut.NameError:  #417 (line in Coconut source)
                        _coconut_tre_check_0 = False  #417 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #417 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #417 (line in Coconut source)
                            test, version, Just(fromMaybe(own, level)), inside,), {}  #418 (line in Coconut source)
                        continue  #417 (line in Coconut source)
                    else:  #417 (line in Coconut source)
                        return _coconut_tail_call_of(_matches)(  #417 (line in Coconut source)
                            test, version, Just(fromMaybe(own, level)), inside)  #418 (line in Coconut source)


            if not _coconut_match_check_0:  #420 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #420 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #420 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #420 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #420 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3]  #420 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Alternative):  #420 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Alternative and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Alternative, 'Alternative', 1)  #420 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #420 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_7[0]  #420 (line in Coconut source)
                            if not _coconut_match_kwargs:  #420 (line in Coconut source)
                                _coconut_match_check_0 = True  #420 (line in Coconut source)
                if _coconut_match_check_0:  #420 (line in Coconut source)
                    test = _coconut_match_set_name_test  #420 (line in Coconut source)
                    version = _coconut_match_set_name_version  #420 (line in Coconut source)
                    level = _coconut_match_set_name_level  #420 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #420 (line in Coconut source)

                    return _matches(  #420 (line in Coconut source)
                        test, version, level, inside  #421 (line in Coconut source)
                        )[:1]  #422 (line in Coconut source)

            if not _coconut_match_check_0:  #423 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #423 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #423 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #423 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3]  #423 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Versioned):  #423 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Versioned and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Versioned, 'Versioned', 2)  #423 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #423 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_9[0]  #423 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_9[1]  #423 (line in Coconut source)
                            if not _coconut_match_kwargs:  #423 (line in Coconut source)
                                _coconut_match_check_0 = True  #423 (line in Coconut source)
                if _coconut_match_check_0:  #423 (line in Coconut source)
                    test = _coconut_match_set_name_test  #423 (line in Coconut source)
                    level = _coconut_match_set_name_level  #423 (line in Coconut source)
                    version = _coconut_match_set_name_version  #423 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #423 (line in Coconut source)

                    try:  #428 (line in Coconut source)
                        _coconut_tre_check_0 = _matches is _coconut_recursive_func_0  #428 (line in Coconut source)
                    except _coconut.NameError:  #428 (line in Coconut source)
                        _coconut_tre_check_0 = False  #428 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #428 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (test, version, level, inside,), {}  #423 (line in Coconut source)
                        continue  #423 (line in Coconut source)
                    else:  #428 (line in Coconut source)
                        return _coconut_tail_call_of(_matches)(test, version, level, inside)  #428 (line in Coconut source)




            if _coconut_match_check_0 is False:  #405 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _matches', _coconut_match_args, _coconut_match_kwargs)  #405 (line in Coconut source)
            return None  #405 (line in Coconut source)

    _coconut_recursive_func_0 = _matches  #405 (line in Coconut source)



if TYPE_CHECKING:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    def _is_versioned(rule: UserRule) -> bool:  #431 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #431 (line in Coconut source)
            if _coconut.isinstance(rule, Versioned) or _coconut.isinstance(rule, Unordered) or _coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative) or _coconut.isinstance(rule, One):  #431 (line in Coconut source)
                pass  #431 (line in Coconut source)
            else:  #431 (line in Coconut source)
                _coconut.match_must_be_total(rule)  #431 (line in Coconut source)
        if _coconut.isinstance(rule, Versioned):  #433 (line in Coconut source)
            version = rule.version  #433 (line in Coconut source)
            _coconut_case_inside_3 = rule.inside  #433 (line in Coconut source)
            return version != 0 or _is_versioned(_coconut_case_inside_3)  #433 (line in Coconut source)
        if _coconut.isinstance(rule, Unordered):  #434 (line in Coconut source)
            rules = rule.rules  #434 (line in Coconut source)
            return any(map(_is_versioned, rules))  #434 (line in Coconut source)
        if (_coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative)):  #435 (line in Coconut source)
            _coconut_case_inside_4 = _coconut_sentinel  #435 (line in Coconut source)
            return _is_versioned(_coconut_case_inside_4)  #435 (line in Coconut source)
        if _coconut.isinstance(rule, One):  #436 (line in Coconut source)
            return False  #436 (line in Coconut source)


        raise _coconut.NotImplementedError  #431 (line in Coconut source)
else:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    @_coconut_match_params('1 rule', {"rule": 'UserRule', "return": 'bool'})  #431 (line in Coconut source)
    def _is_versioned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #431 (line in Coconut source)

        while True:  #431 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #431 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #431 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #431 (line in Coconut source)
            if not _coconut_match_check_1:  #433 (line in Coconut source)
                if _coconut_match_args_len == 1:  #433 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #433 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Versioned):  #433 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Versioned and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Versioned, 'Versioned', 2)  #433 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #433 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_11[0]  #433 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_11[1]  #433 (line in Coconut source)
                            if not _coconut_match_kwargs:  #433 (line in Coconut source)
                                _coconut_match_check_1 = True  #433 (line in Coconut source)
                if _coconut_match_check_1:  #433 (line in Coconut source)
                    version = _coconut_match_set_name_version  #433 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #433 (line in Coconut source)

                    if TYPE_CHECKING:  #433 (line in Coconut source)
                        return version != 0 or _is_versioned(inside)  #433 (line in Coconut source)
                    else:  #433 (line in Coconut source)
                        _coconut_tail_operand_0 = version != 0  #433 (line in Coconut source)
                        if _coconut_tail_operand_0:  #433 (line in Coconut source)
                            return _coconut_tail_operand_0  #433 (line in Coconut source)
                        try:  #433 (line in Coconut source)
                            _coconut_tre_check_0 = _is_versioned is _coconut_recursive_func_1  #433 (line in Coconut source)
                        except _coconut.NameError:  #433 (line in Coconut source)
                            _coconut_tre_check_0 = False  #433 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #433 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (inside,), {}  #433 (line in Coconut source)
                            continue  #433 (line in Coconut source)
                        else:  #433 (line in Coconut source)
                            return _coconut_tail_call_of(_is_versioned)(inside)  #433 (line in Coconut source)


            if not _coconut_match_check_1:  #434 (line in Coconut source)
                if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #434 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Unordered):  #434 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Unordered and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Unordered, 'Unordered', 1)  #434 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #434 (line in Coconut source)
                            _coconut_match_set_name_rules = _coconut_match_temp_13[0]  #434 (line in Coconut source)
                            if not _coconut_match_kwargs:  #434 (line in Coconut source)
                                _coconut_match_check_1 = True  #434 (line in Coconut source)
                if _coconut_match_check_1:  #434 (line in Coconut source)
                    rules = _coconut_match_set_name_rules  #434 (line in Coconut source)

                    return any(map(_is_versioned, rules))  #434 (line in Coconut source)

            if not _coconut_match_check_1:  #435 (line in Coconut source)
                if _coconut_match_args_len == 1:  #435 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #435 (line in Coconut source)
                    if not _coconut_match_kwargs:  #435 (line in Coconut source)
                        _coconut_match_check_1 = True  #435 (line in Coconut source)
                if _coconut_match_check_1:  #435 (line in Coconut source)
                    _coconut_match_check_1 = False  #435 (line in Coconut source)
                    if not _coconut_match_check_1:  #435 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Priority):  #435 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Priority and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, Priority, 'Priority', 2)  #435 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #435 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut_match_temp_15[1]  #435 (line in Coconut source)
                                _coconut_match_check_1 = True  #435 (line in Coconut source)
                        if _coconut_match_check_1:  #435 (line in Coconut source)
                            inside = _coconut_match_set_name_inside  #435 (line in Coconut source)

                    if not _coconut_match_check_1:  #435 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14  #435 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Alternative):  #435 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Alternative and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, Alternative, 'Alternative', 1)  #435 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #435 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut_match_temp_17[0]  #435 (line in Coconut source)
                                _coconut_match_check_1 = True  #435 (line in Coconut source)
                        if _coconut_match_check_1:  #435 (line in Coconut source)
                            inside = _coconut_match_set_name_inside  #435 (line in Coconut source)

                if _coconut_match_check_1:  #435 (line in Coconut source)

                    try:  #435 (line in Coconut source)
                        _coconut_tre_check_0 = _is_versioned is _coconut_recursive_func_1  #435 (line in Coconut source)
                    except _coconut.NameError:  #435 (line in Coconut source)
                        _coconut_tre_check_0 = False  #435 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #435 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (inside,), {}  #435 (line in Coconut source)
                        continue  #435 (line in Coconut source)
                    else:  #435 (line in Coconut source)
                        return _coconut_tail_call_of(_is_versioned)(inside)  #435 (line in Coconut source)


            if not _coconut_match_check_1:  #436 (line in Coconut source)
                if _coconut_match_args_len == 1:  #436 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #436 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, One):  #436 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is One and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, One, 'One', 1)  #436 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #436 (line in Coconut source)
                            if not _coconut_match_kwargs:  #436 (line in Coconut source)
                                _coconut_match_check_1 = True  #436 (line in Coconut source)
                if _coconut_match_check_1:  #436 (line in Coconut source)

                    return False  #436 (line in Coconut source)



            if _coconut_match_check_1 is False:  #431 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _is_versioned', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
            return None  #431 (line in Coconut source)

    _coconut_recursive_func_1 = _is_versioned  #431 (line in Coconut source)



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #439 (line in Coconut source)
if TYPE_CHECKING:  #439 (line in Coconut source)
    class _coconut_data_fields_UserRules(_coconut.typing.Tuple['T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]', 'bool', 'BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #439 (line in Coconut source)
        __match_args__ = ('matches', 'versioned', 'problem')  #439 (line in Coconut source)
        def __new__(cls, matches: 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]', versioned: 'bool', problem: 'BaseException'):  #439 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #439 (line in Coconut source)
        @_coconut.property  #439 (line in Coconut source)
        def matches(self) -> 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]':  #439 (line in Coconut source)
            raise _coconut.NotImplementedError()  #439 (line in Coconut source)
        @_coconut.property  #439 (line in Coconut source)
        def versioned(self) -> 'bool':  #439 (line in Coconut source)
            raise _coconut.NotImplementedError()  #439 (line in Coconut source)
        @_coconut.property  #439 (line in Coconut source)
        def problem(self) -> 'BaseException':  #439 (line in Coconut source)
            raise _coconut.NotImplementedError()  #439 (line in Coconut source)
else:  #439 (line in Coconut source)
    class _coconut_data_fields_UserRules(_coconut.NamedTuple("UserRules", [("matches", 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]'), ("versioned", 'bool'), ("problem", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #439 (line in Coconut source)
        __slots__ = ()  #439 (line in Coconut source)
class UserRules(_coconut_data_fields_UserRules[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #439 (line in Coconut source)
    """What the rules that match a key give, with their versions, and an exception for if that isn't just one."""  #440 (line in Coconut source)

    __slots__ = ()  #439 (line in Coconut source)
    _coconut_is_data = True  #439 (line in Coconut source)
    __match_args__ = ('matches', 'versioned', 'problem')  #439 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #439 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #439 (line in Coconut source)
    def __eq__(self, other):  #439 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #439 (line in Coconut source)
    def __hash__(self):  #439 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #439 (line in Coconut source)
    if not TYPE_CHECKING:  #439 (line in Coconut source)
        matches: T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]  #439 (line in Coconut source)
        versioned: bool  #439 (line in Coconut source)
        problem: BaseException  #439 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #439 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #439 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #439 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #439 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #439 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #439 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, versioned, problem,) = _coconut.data_field_getters(3)  #439 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #439 (line in Coconut source)

    def isVersion(self, version: int) -> bool:  #442 (line in Coconut source)
        """Whether something that was made by a rule with this version is still right."""  #443 (line in Coconut source)
        return (version == 0 and not (self.versioned and self.matches)) or [version,] == [  #444 (line in Coconut source)
            v for v, _ in self.matches]  #445 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'versioned', 'problem'))  #444 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #449 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def getUserRules(  #449 (line in Coconut source)
    tp: type,  #450 (line in Coconut source)
    key: T.Any,  #451 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #452 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_10]]  #453 (line in Coconut source)
    ) -> Action[UserRules[_coconut_typevar_A_10]]:  #454 (line in Coconut source)
    """
    getUserRuleInternal :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Maybe Ver, [(Int, b)], SomeException)
    -- the rules of type tp with the greatest priority for which test gives
    --  something
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #460 (line in Coconut source)
        (lambda env: pure(  #461 (line in Coconut source)
            _best_rules(env.shared.rules.userRules.get(tp, ()), key, name, test))))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRules)  #449 (line in Coconut source)


def _best_rules(  #467 (line in Coconut source)
    rules: T.Tuple[UserRule, ...],  #468 (line in Coconut source)
    key: T.Any,  #469 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #470 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]  #471 (line in Coconut source)
    ) -> UserRules:  #472 (line in Coconut source)
    _coconut_where_found_0 = _matches(test, 0, nothing, Unordered(rules))  #482 (line in Coconut source)
    _coconut_where_level_0 = max((found_level for found_level, _, _, _ in _coconut_where_found_0), default=1.0)  #483 (line in Coconut source)
    _coconut_where_best_0 = [match_ for match_ in _coconut_where_found_0 if match_[0] == _coconut_where_level_0]  #484 (line in Coconut source)


    return UserRules(  #473 (line in Coconut source)
        [(version, x) for _, version, _, x in _coconut_where_best_0],  #474 (line in Coconut source)
        any(map(_is_versioned, rules)),  #475 (line in Coconut source)
        errorMultipleRulesMatch(  #476 (line in Coconut source)
            type(key).__name__,  #477 (line in Coconut source)
            showKey(key),  #478 (line in Coconut source)
            [Just(name(rule)) for _, _, rule, _ in _coconut_where_best_0]))  #479 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_rules)  #467 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #487 (line in Coconut source)

@_coconut_tco  #491 (line in Coconut source)
def getUserRuleList(tp: type, test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_11]]) -> Action[T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_11])]]:  #487 (line in Coconut source)
    """
    getUserRuleList :: Typeable a => (a -> Maybe b) -> Action [(Int, b)]
    -- what the rules of type tp give, with their versions
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.matches) if TYPE_CHECKING else _coconut.operator.attrgetter("matches")), getUserRules(tp, (), (lambda _: ""), test))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleList)  #487 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #504 (line in Coconut source)
def getUserRuleMaybe(  #495 (line in Coconut source)
    tp: type,  #496 (line in Coconut source)
    key: T.Any,  #497 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #498 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_12]]  #499 (line in Coconut source)
    ) -> Action[Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_A_12])]]:  #500 (line in Coconut source)
    """
    getUserRuleMaybe :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Maybe (Int, b))
    -- the one that matches, if any does; it's an error if more do
    """  #504 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(tp, key, name, test),  #505 (line in Coconut source)
        (lambda rules: _at_most_one(rules.problem, rules.matches)))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleMaybe)  #495 (line in Coconut source)


if TYPE_CHECKING:  #510 (line in Coconut source)
    @_coconut_tco  #510 (line in Coconut source)
    def _at_most_one(problem: BaseException, matches: T.List[(_coconut.typing.Tuple[int, T.Any])]) -> Action[Maybe[(_coconut.typing.Tuple[int, T.Any])]]:  #510 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((matches,)))  #515 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 0:  #515 (line in Coconut source)
            return pure(nothing)  #515 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((matches,)))  #516 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1:  #516 (line in Coconut source)
            found = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #516 (line in Coconut source)
            return pure(Just(found))  #516 (line in Coconut source)
        return throwAction(problem)  #517 (line in Coconut source)


else:  #510 (line in Coconut source)
    @_coconut_tco  #510 (line in Coconut source)
    @_coconut_match_params('2 problem, matches', {"problem": 'BaseException', "matches": 'T.List[(_coconut.typing.Tuple[int, T.Any])]', "return": 'Action[Maybe[(_coconut.typing.Tuple[int, T.Any])]]'})  #510 (line in Coconut source)
    def _at_most_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #510 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #510 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #510 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #510 (line in Coconut source)
        if not _coconut_match_check_2:  #515 (line in Coconut source)
            if not TYPE_CHECKING:  #515 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #515 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #515 (line in Coconut source)
                if _coconut_match_args_len == 2:  #515 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #515 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 0):  #515 (line in Coconut source)
                        if not _coconut_match_kwargs:  #515 (line in Coconut source)
                            _coconut_match_check_2 = True  #515 (line in Coconut source)
                if _coconut_match_check_2:  #515 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #515 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #515 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(nothing)  #515 (line in Coconut source)

        if not _coconut_match_check_2:  #516 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #516 (line in Coconut source)
                if _coconut_match_args_len == 2:  #516 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #516 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 1):  #516 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_21[0]  #516 (line in Coconut source)
                        if not _coconut_match_kwargs:  #516 (line in Coconut source)
                            _coconut_match_check_2 = True  #516 (line in Coconut source)
                if _coconut_match_check_2:  #516 (line in Coconut source)
                    found = _coconut_match_set_name_found  #516 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #516 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [found])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #516 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(Just(found))  #516 (line in Coconut source)

        if not _coconut_match_check_2:  #517 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("problem" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_args[0]  #517 (line in Coconut source)
                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                    _coconut_match_check_2 = True  #517 (line in Coconut source)
            if _coconut_match_check_2:  #517 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #517 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(problem)  #517 (line in Coconut source)



        if _coconut_match_check_2 is False:  #510 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _at_most_one', _coconut_match_args, _coconut_match_kwargs)  #510 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #520 (line in Coconut source)

@_coconut_tco  #529 (line in Coconut source)
def getUserRuleOne(  #520 (line in Coconut source)
    tp: type,  #521 (line in Coconut source)
    key: T.Any,  #522 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #523 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]]  #524 (line in Coconut source)
    ) -> Action[(_coconut.typing.Tuple[int, _coconut_typevar_A_13])]:  #525 (line in Coconut source)
    """
    getUserRuleOne :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Int, b)
    -- the one that matches; it's an error if none or more do
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(tp, key, name, test),  #530 (line in Coconut source)
        (lambda rules: pure(rules.matches[0]) if len(rules.matches) == 1 else throwAction(  #531 (line in Coconut source)
            rules.problem)))  #532 (line in Coconut source)


# The environment of an action:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleOne)  #520 (line in Coconut source)


class Local(_coconut.NamedTuple("Local", [("depends", 'T.Any'), ("discount", 'float'), ("traces", 'T.Tuple[Trace, ...]'), ("allows", 'T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]'), ("reads", 'T.Tuple[T.Any, ...]'), ("writes", 'T.Tuple[T.Any, ...]'), ("produces", 'T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]'), ("history", 'bool')])):  #540 (line in Coconut source)
    """What an action has done."""  #555 (line in Coconut source)


    __slots__ = ()  #540 (line in Coconut source)
    _coconut_is_data = True  #540 (line in Coconut source)
    __match_args__ = ('depends', 'discount', 'traces', 'allows', 'reads', 'writes', 'produces', 'history')  #540 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #540 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #540 (line in Coconut source)
    def __eq__(self, other):  #540 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #540 (line in Coconut source)
    def __hash__(self):  #540 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #540 (line in Coconut source)
    if not TYPE_CHECKING:  #540 (line in Coconut source)
        depends: T.Any  #540 (line in Coconut source)
        discount: float  #540 (line in Coconut source)
        traces: T.Tuple[Trace, ...]  #540 (line in Coconut source)
        allows: T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]  #540 (line in Coconut source)
        reads: T.Tuple[T.Any, ...]  #540 (line in Coconut source)
        writes: T.Tuple[T.Any, ...]  #540 (line in Coconut source)
        produces: T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]  #540 (line in Coconut source)
        history: bool  #540 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #540 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #540 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #540 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #540 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #540 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (depends, discount, traces, allows, reads, writes, produces, history,) = _coconut.data_field_getters(8)  #540 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #540 (line in Coconut source)
    def __new__(cls,  #540 (line in Coconut source)
        # what has been needed so far, as a list whose first is the last
        depends: T.Any=(),  #542 (line in Coconut source)
        # how long was spent on other rules
        discount: float=0.0,  #544 (line in Coconut source)
        traces: T.Tuple[Trace, ...]=(),  #545 (line in Coconut source)
        # for lint: what may be used, and what was
        allows: T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]=(),  #547 (line in Coconut source)
        reads: T.Tuple[T.Any, ...]=(),  #548 (line in Coconut source)
        writes: T.Tuple[T.Any, ...]=(),  #549 (line in Coconut source)
        # the files that a rule says it makes besides its own, and whether to check
        produces: T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]=(),  #551 (line in Coconut source)
        # whether the result can be shared
        history: bool=True):  #553 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (depends, discount, traces, allows, reads, writes, produces, history))  #540 (line in Coconut source)
    if not TYPE_CHECKING:  #540 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #540 (line in Coconut source)
        _field_defaults = {"depends": __new__.__defaults__[0], "discount": __new__.__defaults__[1], "traces": __new__.__defaults__[2], "allows": __new__.__defaults__[3], "reads": __new__.__defaults__[4], "writes": __new__.__defaults__[5], "produces": __new__.__defaults__[6], "history": __new__.__defaults__[7]}  #540 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('depends', 'discount', 'traces', 'allows', 'reads', 'writes', 'produces', 'history'))  #540 (line in Coconut source)

class Stack(_coconut.NamedTuple("Stack", [("entry", 'Entry'), ("parent", '_coconut.typing.Optional[Stack]')])):  #558 (line in Coconut source)
    """What's being built, and what for."""  #559 (line in Coconut source)


    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ('entry', 'parent')  #558 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        entry: Entry  #558 (line in Coconut source)
        parent: _coconut.typing.Optional[Stack]  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entry, parent,) = _coconut.data_field_getters(2)  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entry', 'parent'))  #558 (line in Coconut source)

class Database(_coconut.NamedTuple("Database", [("entries", 'T.Dict[T.Any, Entry]'), ("numbers", 'T.Iterator[int]'), ("kinds", 'T.Dict[type, int]'), ("storage", 'Storage')])):  #562 (line in Coconut source)
    """Every key that was ever needed."""  #568 (line in Coconut source)


    __slots__ = ()  #562 (line in Coconut source)
    _coconut_is_data = True  #562 (line in Coconut source)
    __match_args__ = ('entries', 'numbers', 'kinds', 'storage')  #562 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #562 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #562 (line in Coconut source)
    def __eq__(self, other):  #562 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #562 (line in Coconut source)
    def __hash__(self):  #562 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #562 (line in Coconut source)
    if not TYPE_CHECKING:  #562 (line in Coconut source)
        entries: T.Dict[T.Any, Entry]  #562 (line in Coconut source)
        numbers: T.Iterator[int]  #562 (line in Coconut source)
        kinds: T.Dict[type, int]  #562 (line in Coconut source)
        storage: Storage  #562 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #562 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #562 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #562 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #562 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #562 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, numbers, kinds, storage,) = _coconut.data_field_getters(4)  #562 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #562 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'numbers', 'kinds', 'storage'))  #562 (line in Coconut source)

# seconds since the start
# what to do after each rule, what to do when everything is done, and
#  what to do even if something fails
# the number of this build
class Global(_coconut.NamedTuple("Global", [("opts", 'ShakeOptions'), ("database", 'Database'), ("pool", 'Pool'), ("rules", 'SRules'), ("output", '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]'), ("diagnostic", '_coconut.typing.Callable[[_coconut.typing.Callable[[], str]], IO[Unit]]'), ("time", '_coconut.typing.Callable[[], float]'), ("finished", '_coconut.typing.Callable[[T.Any], Action[Unit]]'), ("after", 'IORef[T.Tuple[IO[T.Any], ...]]'), ("absent", 'IORef[T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]]'), ("cleanup", 'InternalState'), ("progress", 'IO[T.Any]'), ("step", 'int'), ("oneShot", 'bool')])):  #571 (line in Coconut source)
    """What all of the actions in a build share."""  #591 (line in Coconut source)


    __slots__ = ()  #571 (line in Coconut source)
    _coconut_is_data = True  #571 (line in Coconut source)
    __match_args__ = ('opts', 'database', 'pool', 'rules', 'output', 'diagnostic', 'time', 'finished', 'after', 'absent', 'cleanup', 'progress', 'step', 'oneShot')  #571 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #571 (line in Coconut source)
    def __eq__(self, other):  #571 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #571 (line in Coconut source)
    def __hash__(self):  #571 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #571 (line in Coconut source)
    if not TYPE_CHECKING:  #571 (line in Coconut source)
        opts: ShakeOptions  #571 (line in Coconut source)
        database: Database  #571 (line in Coconut source)
        pool: Pool  #571 (line in Coconut source)
        rules: SRules  #571 (line in Coconut source)
        output: _coconut.typing.Callable[[Verbosity, str], IO[Unit]]  #571 (line in Coconut source)
        diagnostic: _coconut.typing.Callable[[_coconut.typing.Callable[[], str]], IO[Unit]]  #571 (line in Coconut source)
        time: _coconut.typing.Callable[[], float]  #571 (line in Coconut source)
        finished: _coconut.typing.Callable[[T.Any], Action[Unit]]  #571 (line in Coconut source)
        after: IORef[T.Tuple[IO[T.Any], ...]]  #571 (line in Coconut source)
        absent: IORef[T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]]  #571 (line in Coconut source)
        cleanup: InternalState  #571 (line in Coconut source)
        progress: IO[T.Any]  #571 (line in Coconut source)
        step: int  #571 (line in Coconut source)
        oneShot: bool  #571 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #571 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #571 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #571 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #571 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #571 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, database, pool, rules, output, diagnostic, time, finished, after, absent, cleanup, progress, step, oneShot,) = _coconut.data_field_getters(14)  #571 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #571 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'database', 'pool', 'rules', 'output', 'diagnostic', 'time', 'finished', 'after', 'absent', 'cleanup', 'progress', 'step', 'oneShot'))  #571 (line in Coconut source)

# of the kind of rule that's running
# why nothing can be needed now, if so
class Env(_coconut.NamedTuple("Env", [("shared", 'Global'), ("stack", '_coconut.typing.Optional[Stack]'), ("version", 'int'), ("verbosity", 'Verbosity'), ("blocked", 'Maybe[str]'), ("local", 'IORef[Local]')])):  #594 (line in Coconut source)
    """The environment of an action."""  #604 (line in Coconut source)


    #: getEnv :: Action Env
    __slots__ = ()  #594 (line in Coconut source)
    _coconut_is_data = True  #594 (line in Coconut source)
    __match_args__ = ('shared', 'stack', 'version', 'verbosity', 'blocked', 'local')  #594 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #594 (line in Coconut source)
    def __eq__(self, other):  #594 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #594 (line in Coconut source)
    def __hash__(self):  #594 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #594 (line in Coconut source)
    if not TYPE_CHECKING:  #594 (line in Coconut source)
        shared: Global  #594 (line in Coconut source)
        stack: _coconut.typing.Optional[Stack]  #594 (line in Coconut source)
        version: int  #594 (line in Coconut source)
        verbosity: Verbosity  #594 (line in Coconut source)
        blocked: Maybe[str]  #594 (line in Coconut source)
        local: IORef[Local]  #594 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #594 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #594 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #594 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #594 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #594 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shared, stack, version, verbosity, blocked, local,) = _coconut.data_field_getters(6)  #594 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #594 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shared', 'stack', 'version', 'verbosity', 'blocked', 'local'))  #594 (line in Coconut source)

getEnv: Action[Env] = withEnv(pure)  #608 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #608 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def getLocal(func: _coconut.typing.Callable[[Local], _coconut_typevar_A_14]) -> Action[_coconut_typevar_A_14]:  #611 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(  #611 (line in Coconut source)
        lambda env: (fmap)(func, readIORef(env.local)))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLocal)  #611 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def modifyLocal(func: _coconut.typing.Callable[[Local], Local]) -> Action[Unit]:  #616 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(  #616 (line in Coconut source)
        lambda env: modifyIORef(env.local, func))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyLocal)  #616 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def addDiscount(seconds: float) -> Action[Unit]:  #621 (line in Coconut source)
    return _coconut_tail_call_of(modifyLocal)(lambda local: local._replace(discount=local.discount + seconds))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDiscount)  #621 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def newLocal(env: Env) -> Env:  #625 (line in Coconut source)
    # (every action has its own, so nothing else can see it being made)
    return _coconut_tail_call_of(env._replace)(local=unsafePerformIO(newIORef(Local())))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLocal)  #625 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def mergeLocals(root: Local, others: _coconut.typing.Sequence[Local]) -> Local:  #630 (line in Coconut source)
    """root, after what others did, all at the same time."""  #631 (line in Coconut source)
    # (the first things that each of them needed were needed together, and so on)
    _coconut_where_groups_0 = (map)(  #643 (line in Coconut source)
        _coconut_base_compose(flatten, (tuple, 0, False)),  #644 (line in Coconut source)
        zip_longest(*map(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends")), (_in_order, 0, False)), others), fillvalue=()))  #643 (line in Coconut source)


    return _coconut_tail_call_of(root._replace)(  #632 (line in Coconut source)
        depends=reduce(lambda rest, group: (group, rest), _coconut_where_groups_0, root.depends),  #633 (line in Coconut source)
        discount=root.discount + sum(_coconut_obj.discount for _coconut_obj in others),  #634 (line in Coconut source)
        traces=root.traces + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.traces) if TYPE_CHECKING else _coconut.operator.attrgetter("traces")), others))),  #635 (line in Coconut source)
        allows=root.allows + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.allows) if TYPE_CHECKING else _coconut.operator.attrgetter("allows")), others))),  #636 (line in Coconut source)
        reads=root.reads + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.reads) if TYPE_CHECKING else _coconut.operator.attrgetter("reads")), others))),  #637 (line in Coconut source)
        writes=root.writes + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.writes) if TYPE_CHECKING else _coconut.operator.attrgetter("writes")), others))),  #638 (line in Coconut source)
        produces=root.produces + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.produces) if TYPE_CHECKING else _coconut.operator.attrgetter("produces")), others))),  #639 (line in Coconut source)
        history=root.history and all(_coconut_obj.history for _coconut_obj in others))  #640 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeLocals)  #630 (line in Coconut source)


def flattenDepends(depends: T.Any) -> T.Tuple[T.Tuple[Entry, ...], ...]:  #648 (line in Coconut source)
    """The groups in order, without anything that was in an earlier one."""  #649 (line in Coconut source)
    return tuple((group for group in map(_coconut_partial(_unseen, set()), _in_order(depends)) if group))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenDepends)  #648 (line in Coconut source)


def _in_order(depends: T.Any) -> T.List[T.Tuple[Entry, ...]]:  #653 (line in Coconut source)
    return (((list)(  #655 (line in Coconut source)
        unfold((lambda rest: (rest[0], rest[1]) if rest else None), depends)))[_coconut.slice(None, None, -1)])  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #653 (line in Coconut source)


def _unseen(seen: T.Set[Entry], group: T.Tuple[Entry, ...]) -> T.Tuple[Entry, ...]:  #660 (line in Coconut source)
    return tuple((entry for entry in group if entry not in seen and seen.add(entry) is None))  #661 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unseen)  #660 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def showKey(key: T.Any) -> str:  #667 (line in Coconut source)
    return _coconut_tail_call_of(show)(key)  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showKey)  #667 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def _above(stack: _coconut.typing.Optional[Stack]) -> _coconut.typing.Iterable[Entry]:  #670 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(  #670 (line in Coconut source)
        (lambda s: (s.entry, s.parent) if s is not None else None), stack)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_above)  #670 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def topKey(env: Env) -> Maybe[T.Any]:  #675 (line in Coconut source)
    """The key that's being built, unless it's an action of the rules themselves."""  #676 (line in Coconut source)
    if env.stack is None:  #677 (line in Coconut source)
        return nothing  #677 (line in Coconut source)
    return _coconut_tail_call_of(Just)(env.stack.entry.key)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topKey)  #675 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def exceptionStack(stack: _coconut.typing.Optional[Stack], exc: BaseException) -> ShakeException:  #680 (line in Coconut source)
    """
    exceptionStack :: Stack -> SomeException -> ShakeException
    """  #683 (line in Coconut source)
    _coconut_where_keys_0 = [showKey(entry.key) for entry in _above(stack)][::-1]  #691 (line in Coconut source)


    # Building. Whatever first needs a key builds it, on the pool's thread that it's
    #  on, and anything else that needs it then goes on when it's done:


    if (isinstance)(exc, ShakeException):  #684 (line in Coconut source)
        return exc  #684 (line in Coconut source)
    return _coconut_tail_call_of(ShakeException)(  #684 (line in Coconut source)
        _coconut_where_keys_0[-1] if _coconut_where_keys_0 else "<unknown>",  #685 (line in Coconut source)
        [f"* Depends on: {key}" for key in _coconut_where_keys_0] + (  #686 (line in Coconut source)
            ["* Raised the exception:",] if _coconut_where_keys_0 else []),  #687 (line in Coconut source)
        exc)  #689 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionStack)  #680 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def entryOf(database: Database, key: T.Any) -> Entry:  #698 (line in Coconut source)
    # (if two threads get here at once, setdefault gives both of them the same one)
    if TYPE_CHECKING:  #700 (line in Coconut source)
        return database.entries.get(key) or database.entries.setdefault(  #700 (line in Coconut source)
            key, Entry(next(database.numbers), key, unsafePerformIO(newIORef(Missing()))))  #701 (line in Coconut source)
    else:  #700 (line in Coconut source)
        _coconut_tail_operand_1 = database.entries.get(key)  #700 (line in Coconut source)
        if _coconut_tail_operand_1:  #700 (line in Coconut source)
            return _coconut_tail_operand_1  #700 (line in Coconut source)
        return _coconut_tail_call_of(database.entries.setdefault)(  #700 (line in Coconut source)
            key, Entry(next(database.numbers), key, unsafePerformIO(newIORef(Missing()))))  #701 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryOf)  #698 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def statusOf(entry: Entry) -> Status:  #705 (line in Coconut source)
    return _coconut_tail_call_of(unsafePerformIO)(readIORef(entry.status))  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusOf)  #705 (line in Coconut source)


if TYPE_CHECKING:  #708 (line in Coconut source)
    def _claim(status: Status) -> (_coconut.typing.Tuple[Status, Status]):  #708 (line in Coconut source)
        # (anything that's waiting for the result adds itself with _wait)
        if _coconut.isinstance(status, Loaded):  #711 (line in Coconut source)
            old = status.old  #711 (line in Coconut source)
            _coconut_case_s_0 = status  #711 (line in Coconut source)
            return (Running((), old), _coconut_case_s_0)  #711 (line in Coconut source)
        if _coconut.isinstance(status, Missing):  #712 (line in Coconut source)
            _coconut_case_s_1 = status  #712 (line in Coconut source)
            return (Running((), None), _coconut_case_s_1)  #712 (line in Coconut source)
        _coconut_case_s_2 = status  #713 (line in Coconut source)
        return (_coconut_case_s_2, _coconut_case_s_2)  #713 (line in Coconut source)


else:  #708 (line in Coconut source)
    @_coconut_match_params('1 status', {"status": 'Status', "return": '(_coconut.typing.Tuple[Status, Status])'})  #708 (line in Coconut source)
    def _claim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #708 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #708 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #708 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #708 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #708 (line in Coconut source)
        if not _coconut_match_check_3:  #711 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #711 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #711 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #711 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Loaded):  #711 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_22  #711 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Loaded and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Loaded, 'Loaded', 1)  #711 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #711 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_23[0]  #711 (line in Coconut source)
                        if not _coconut_match_kwargs:  #711 (line in Coconut source)
                            _coconut_match_check_3 = True  #711 (line in Coconut source)
            if _coconut_match_check_3:  #711 (line in Coconut source)
                s = _coconut_match_set_name_s  #711 (line in Coconut source)
                old = _coconut_match_set_name_old  #711 (line in Coconut source)

                return (Running((), old), s)  #711 (line in Coconut source)

        if not _coconut_match_check_3:  #712 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #712 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #712 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #712 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Missing):  #712 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_24  #712 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Missing and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Missing, 'Missing', 0)  #712 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #712 (line in Coconut source)
                        if not _coconut_match_kwargs:  #712 (line in Coconut source)
                            _coconut_match_check_3 = True  #712 (line in Coconut source)
            if _coconut_match_check_3:  #712 (line in Coconut source)
                s = _coconut_match_set_name_s  #712 (line in Coconut source)

                return (Running((), None), s)  #712 (line in Coconut source)

        if not _coconut_match_check_3:  #713 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #713 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #713 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #713 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_26  #713 (line in Coconut source)
                if not _coconut_match_kwargs:  #713 (line in Coconut source)
                    _coconut_match_check_3 = True  #713 (line in Coconut source)
            if _coconut_match_check_3:  #713 (line in Coconut source)
                s = _coconut_match_set_name_s  #713 (line in Coconut source)

                return (s, s)  #713 (line in Coconut source)



        if _coconut_match_check_3 is False:  #708 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _claim', _coconut_match_args, _coconut_match_kwargs)  #708 (line in Coconut source)




@_coconut_tco  #716 (line in Coconut source)
def _demand(entry: Entry) -> Action[Either[BaseException, Result]]:  #716 (line in Coconut source)
    """The result of entry's key, which this builds or checks if nothing has yet."""  #717 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda _: atomicModifyIORef(entry.status, _claim)), _coconut_partial(_claimed, entry))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_demand)  #716 (line in Coconut source)


if TYPE_CHECKING:  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    def _claimed(entry: Entry, before: Status) -> Action[Either[BaseException, Result]]:  #721 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #721 (line in Coconut source)
            if _coconut.isinstance(before, Ready) or _coconut.isinstance(before, Failed) or _coconut.isinstance(before, Loaded) or _coconut.isinstance(before, Missing) or _coconut.isinstance(before, Running):  #721 (line in Coconut source)
                pass  #721 (line in Coconut source)
            else:  #721 (line in Coconut source)
                _coconut.match_must_be_total(before)  #721 (line in Coconut source)
        if _coconut.isinstance(before, Ready):  #723 (line in Coconut source)
            result = before.result  #723 (line in Coconut source)
            return pure(Right(result))  #723 (line in Coconut source)
        if _coconut.isinstance(before, Failed):  #724 (line in Coconut source)
            exc = before.error  #724 (line in Coconut source)
            return pure(Left(exc))  #724 (line in Coconut source)
        if _coconut.isinstance(before, Loaded):  #725 (line in Coconut source)
            old = before.old  #725 (line in Coconut source)
            return _build(entry, old)  #725 (line in Coconut source)
        if _coconut.isinstance(before, Missing):  #726 (line in Coconut source)
            return _build(entry, None)  #726 (line in Coconut source)
        if _coconut.isinstance(before, Running):  #727 (line in Coconut source)
            return (bind)(getEnv, (lambda env:  #727 (line in Coconut source)
                pure(Left(_recursion(env, entry)))  #728 (line in Coconut source)
                if any((above is entry for above in _above(env.stack)))  #729 (line in Coconut source)
                else capture(_coconut_partial(_wait, entry))))  #730 (line in Coconut source)


        raise _coconut.NotImplementedError  #721 (line in Coconut source)
else:  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    @_coconut_match_params('2 entry, before', {"entry": 'Entry', "before": 'Status', "return": 'Action[Either[BaseException, Result]]'})  #721 (line in Coconut source)
    def _claimed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #721 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #721 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #721 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #721 (line in Coconut source)
        if not _coconut_match_check_4:  #723 (line in Coconut source)
            if _coconut_match_args_len == 2:  #723 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Ready):  #723 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Ready and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Ready, 'Ready', 1)  #723 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #723 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_28[0]  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_4 = True  #723 (line in Coconut source)
            if _coconut_match_check_4:  #723 (line in Coconut source)
                result = _coconut_match_set_name_result  #723 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #723 (line in Coconut source)

        if not _coconut_match_check_4:  #724 (line in Coconut source)
            if _coconut_match_args_len == 2:  #724 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #724 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Failed):  #724 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Failed and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Failed, 'Failed', 2)  #724 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #724 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_30[0]  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_4 = True  #724 (line in Coconut source)
            if _coconut_match_check_4:  #724 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #724 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Left(exc))  #724 (line in Coconut source)

        if not _coconut_match_check_4:  #725 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #725 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #725 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #725 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Loaded):  #725 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Loaded and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Loaded, 'Loaded', 1)  #725 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #725 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_32[0]  #725 (line in Coconut source)
                        if not _coconut_match_kwargs:  #725 (line in Coconut source)
                            _coconut_match_check_4 = True  #725 (line in Coconut source)
            if _coconut_match_check_4:  #725 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #725 (line in Coconut source)
                old = _coconut_match_set_name_old  #725 (line in Coconut source)

                return _coconut_tail_call_of(_build)(entry, old)  #725 (line in Coconut source)

        if not _coconut_match_check_4:  #726 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #726 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #726 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #726 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Missing):  #726 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Missing and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, Missing, 'Missing', 0)  #726 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #726 (line in Coconut source)
                        if not _coconut_match_kwargs:  #726 (line in Coconut source)
                            _coconut_match_check_4 = True  #726 (line in Coconut source)
            if _coconut_match_check_4:  #726 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #726 (line in Coconut source)

                return _coconut_tail_call_of(_build)(entry, None)  #726 (line in Coconut source)

        if not _coconut_match_check_4:  #727 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #727 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #727 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #727 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Running):  #727 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Running and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, Running, 'Running', 2)  #727 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #727 (line in Coconut source)
                        if not _coconut_match_kwargs:  #727 (line in Coconut source)
                            _coconut_match_check_4 = True  #727 (line in Coconut source)
            if _coconut_match_check_4:  #727 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #727 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env:  #727 (line in Coconut source)
                    pure(Left(_recursion(env, entry)))  #728 (line in Coconut source)
                    if any((above is entry for above in _above(env.stack)))  #729 (line in Coconut source)
                    else capture(_coconut_partial(_wait, entry))))  #730 (line in Coconut source)



        if _coconut_match_check_4 is False:  #721 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _claimed', _coconut_match_args, _coconut_match_kwargs)  #721 (line in Coconut source)




@_coconut_tco  #734 (line in Coconut source)
def _recursion(env: Env, entry: Entry) -> BaseException:  #734 (line in Coconut source)
    return _coconut_tail_call_of(exceptionStack)(  #735 (line in Coconut source)
        Stack(entry, env.stack),  #736 (line in Coconut source)
        errorRuleRecursion(type(entry.key).__name__, showKey(entry.key)))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recursion)  #734 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def _wait(  #741 (line in Coconut source)
    entry: Entry,  #742 (line in Coconut source)
    env: Env,  #743 (line in Coconut source)
    resume: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]  #744 (line in Coconut source)
    ) -> IO[Unit]:  #745 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomicModifyIORef(entry.status, _coconut_lambda_partial(_waiting,  #746 (line in Coconut source)
        lambda result: addPool(  #747 (line in Coconut source)
            PoolResume if result else PoolException,  #748 (line in Coconut source)
            env.shared.pool,  #749 (line in Coconut source)
            resume(Right(result))))),  #750 (line in Coconut source)
        ident)  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #741 (line in Coconut source)


if TYPE_CHECKING:  #755 (line in Coconut source)
    @_coconut_tco  #755 (line in Coconut source)
    def _waiting(go_on: _coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], status: Status) -> (_coconut.typing.Tuple[Status, IO[Unit]]):  #755 (line in Coconut source)

        if _coconut.isinstance(status, Running):  #760 (line in Coconut source)
            waiting = status.waiting  #760 (line in Coconut source)
            before = status.before  #760 (line in Coconut source)
            return (Running((*waiting, go_on), before), pure(()))  #761 (line in Coconut source)
        # (it has been finished since)
        if _coconut.isinstance(status, Ready):  #764 (line in Coconut source)
            result = status.result  #764 (line in Coconut source)
            _coconut_case_s_3 = status  #764 (line in Coconut source)
            return (_coconut_case_s_3, go_on(Right(result)))  #764 (line in Coconut source)
        if _coconut.isinstance(status, Failed):  #765 (line in Coconut source)
            exc = status.error  #765 (line in Coconut source)
            _coconut_case_s_4 = status  #765 (line in Coconut source)
            return (_coconut_case_s_4, go_on(Left(exc)))  #765 (line in Coconut source)
        _coconut_case_s_5 = status  #766 (line in Coconut source)
        return error(  #766 (line in Coconut source)
            f"Internal error: waiting for something that nothing is building ({_coconut_case_s_5})")  #767 (line in Coconut source)


else:  #755 (line in Coconut source)
    @_coconut_tco  #755 (line in Coconut source)
    @_coconut_match_params('2 go_on, status', {"go_on": '_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]]', "status": 'Status', "return": '(_coconut.typing.Tuple[Status, IO[Unit]])'})  #755 (line in Coconut source)
    def _waiting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #755 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #755 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #755 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #755 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #755 (line in Coconut source)
        if not _coconut_match_check_5:  #760 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("go_on" not in _coconut_match_kwargs):  #760 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_args[0]  #760 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #760 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Running):  #760 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Running and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Running, 'Running', 2)  #760 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #760 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_38[0]  #760 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_38[1]  #760 (line in Coconut source)
                        if not _coconut_match_kwargs:  #760 (line in Coconut source)
                            _coconut_match_check_5 = True  #760 (line in Coconut source)
            if _coconut_match_check_5:  #760 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #760 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #760 (line in Coconut source)
                before = _coconut_match_set_name_before  #760 (line in Coconut source)

                return (Running((*waiting, go_on), before), pure(()))  #761 (line in Coconut source)


        if not _coconut_match_check_5:  #764 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #764 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #764 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #764 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #764 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Ready):  #764 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_39  #764 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_40  #764 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Ready and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Ready, 'Ready', 1)  #764 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #764 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_41[0]  #764 (line in Coconut source)
                        if not _coconut_match_kwargs:  #764 (line in Coconut source)
                            _coconut_match_check_5 = True  #764 (line in Coconut source)
            if _coconut_match_check_5:  #764 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #764 (line in Coconut source)
                s = _coconut_match_set_name_s  #764 (line in Coconut source)
                result = _coconut_match_set_name_result  #764 (line in Coconut source)

                return (s, go_on(Right(result)))  #764 (line in Coconut source)

        if not _coconut_match_check_5:  #765 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #765 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #765 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #765 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #765 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Failed):  #765 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_42  #765 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_43  #765 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Failed and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Failed, 'Failed', 2)  #765 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #765 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_44[0]  #765 (line in Coconut source)
                        if not _coconut_match_kwargs:  #765 (line in Coconut source)
                            _coconut_match_check_5 = True  #765 (line in Coconut source)
            if _coconut_match_check_5:  #765 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #765 (line in Coconut source)
                s = _coconut_match_set_name_s  #765 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #765 (line in Coconut source)

                return (s, go_on(Left(exc)))  #765 (line in Coconut source)

        if not _coconut_match_check_5:  #766 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #766 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #766 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #766 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_45  #766 (line in Coconut source)
                if not _coconut_match_kwargs:  #766 (line in Coconut source)
                    _coconut_match_check_5 = True  #766 (line in Coconut source)
            if _coconut_match_check_5:  #766 (line in Coconut source)
                s = _coconut_match_set_name_s  #766 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #766 (line in Coconut source)
                    f"Internal error: waiting for something that nothing is building ({s})")  #767 (line in Coconut source)



        if _coconut_match_check_5 is False:  #755 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _waiting', _coconut_match_args, _coconut_match_kwargs)  #755 (line in Coconut source)




@_coconut_tco  #771 (line in Coconut source)
def _build(entry: Entry, old: _coconut.typing.Optional[Result]) -> Action[Either[BaseException, Result]]:  #771 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryAction(within(  #772 (line in Coconut source)
        (lambda env: newLocal(env)._replace(  #773 (line in Coconut source)
            stack=Stack(entry, env.stack),  #774 (line in Coconut source)
            verbosity=env.shared.opts.shakeVerbosity,  #775 (line in Coconut source)
            blocked=nothing)),  #776 (line in Coconut source)
        (bind)(_mode(old), _coconut_partial(_run_rule, entry, old)))),  #778 (line in Coconut source)
        (lambda outcome: withEnv(_coconut_partial(_finish, entry, old, outcome))))  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #771 (line in Coconut source)


@_coconut_tco  #782 (line in Coconut source)
def shakeException(  #782 (line in Coconut source)
    shared: Global,  #783 (line in Coconut source)
    stack: _coconut.typing.Optional[Stack],  #784 (line in Coconut source)
    exc: BaseException  #785 (line in Coconut source)
    ) -> IO[ShakeException]:  #786 (line in Coconut source)
    """
    shakeException :: Global -> Stack -> SomeException -> IO ShakeException
    -- says what went wrong now if the build goes on
    """  #790 (line in Coconut source)
    _coconut_where_wrapped_0 = exceptionStack(stack, exc)  #797 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda _: _coconut_where_wrapped_0, (  #791 (line in Coconut source)
        shared.output(Error(), f"{_coconut_where_wrapped_0}\nContinuing due to staunch mode")  #792 (line in Coconut source)
        if shared.opts.shakeStaunch and shared.opts.shakeVerbosity >= Error() and _coconut_where_wrapped_0 is not exc else pure(())))  #793 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeException)  #782 (line in Coconut source)


@_coconut_tco  #800 (line in Coconut source)
def _finish(  #800 (line in Coconut source)
    entry: Entry,  #801 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #802 (line in Coconut source)
    outcome: Either[BaseException, Result],  #803 (line in Coconut source)
    env: Env  #804 (line in Coconut source)
    ) -> IO[Either]:  #805 (line in Coconut source)
    return _coconut_tail_call_of((bind))(either((lambda exc: (fmap)(Left, shakeException(env.shared, Stack(entry, env.stack), exc))), _coconut_base_compose(Right, (pure, 0, False)), outcome)  #806 (line in Coconut source)
        , (lambda result: (seqM)(env.shared.diagnostic(lambda: _described_result(env.shared, entry, result)), _settle(  #807 (line in Coconut source)
            entry,  #808 (line in Coconut source)
            result,  #809 (line in Coconut source)
            either(_coconut_complex_partial(Failed, {1: None if env.shared.oneShot else old}, 2, ()), Ready, result)))))  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #800 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def _settle(  #815 (line in Coconut source)
    entry: Entry,  #816 (line in Coconut source)
    result: Either[BaseException, Result],  #817 (line in Coconut source)
    done: Status  #818 (line in Coconut source)
    ) -> IO[Either]:  #819 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(atomicModifyIORef(entry.status, lambda status: (done, T.cast(T.Any, status).waiting)),  #820 (line in Coconut source)
        (lambda waiting: mapM_((lambda go_on: go_on(result)), waiting))),  #821 (line in Coconut source)
        pure(result))  #822 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settle)  #815 (line in Coconut source)


if TYPE_CHECKING:  #825 (line in Coconut source)
    def _described_result(shared: Global, entry: Entry, result: Either[BaseException, Result]) -> str:  #825 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #825 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #825 (line in Coconut source)
                pass  #825 (line in Coconut source)
            else:  #825 (line in Coconut source)
                _coconut.match_must_be_total(result)  #825 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #827 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #828 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #827 (line in Coconut source)
            return f"Running -> Failed, {showKey(entry.key)}"  #827 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #828 (line in Coconut source)
            _coconut_case_result_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #828 (line in Coconut source)
            _coconut_where_how_0 = (  #831 (line in Coconut source)
                "(changed)" if _coconut_case_result_0.changed == shared.step  #832 (line in Coconut source)
                else "(unchanged)" if _coconut_case_result_0.built == shared.step  #833 (line in Coconut source)
                else "(didn't run)")  #834 (line in Coconut source)


            return (f"Running -> Ready, {showKey(entry.key)}\n    = {show(_coconut_case_result_0.value)} {_coconut_where_how_0}")  #829 (line in Coconut source)

        raise _coconut.NotImplementedError  #825 (line in Coconut source)
else:  #825 (line in Coconut source)
    @_coconut_match_params('3 shared, entry, result', {"shared": 'Global', "entry": 'Entry', "result": 'Either[BaseException, Result]', "return": 'str'})  #825 (line in Coconut source)
    def _described_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #825 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #825 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #825 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #825 (line in Coconut source)
        if not _coconut_match_check_6:  #827 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("entry" not in _coconut_match_kwargs):  #827 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[1]  #827 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #827 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #827 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Left, 'Left', 1)  # type: _coconut_matched_fields  #827 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #827 (line in Coconut source)
                        if not _coconut_match_kwargs:  #827 (line in Coconut source)
                            _coconut_match_check_6 = True  #827 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #827 (line in Coconut source)
                        _coconut_match_check_6 = None  #827 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_46, Left, 'Left', 1, ())  #827 (line in Coconut source)
            if _coconut_match_check_6:  #827 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #827 (line in Coconut source)

                return f"Running -> Failed, {showKey(entry.key)}"  #827 (line in Coconut source)

        if not _coconut_match_check_6:  #828 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("shared" not in _coconut_match_kwargs) and ("entry" not in _coconut_match_kwargs):  #828 (line in Coconut source)
                _coconut_match_set_name_shared = _coconut_match_args[0]  #828 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[1]  #828 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #828 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #828 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Right, 'Right', 1)  # type: _coconut_matched_fields  #828 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #828 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_49[0]  #828 (line in Coconut source)
                        if not _coconut_match_kwargs:  #828 (line in Coconut source)
                            _coconut_match_check_6 = True  #828 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #828 (line in Coconut source)
                        _coconut_match_check_6 = None  #828 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_48, Right, 'Right', 1, ())  #828 (line in Coconut source)
            if _coconut_match_check_6:  #828 (line in Coconut source)
                shared = _coconut_match_set_name_shared  #828 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #828 (line in Coconut source)
                result = _coconut_match_set_name_result  #828 (line in Coconut source)

                _coconut_where_how_0 = ("(changed)" if result.changed == shared.step  #832 (line in Coconut source)
                    else "(unchanged)" if result.built == shared.step  #833 (line in Coconut source)
                    else "(didn't run)")  #834 (line in Coconut source)


                return (f"Running -> Ready, {showKey(entry.key)}\n    = {show(result.value)} {_coconut_where_how_0}")  #829 (line in Coconut source)


        if not _coconut_match_check_6:  #825 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _described_result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_0)  #825 (line in Coconut source)




@_coconut_tco  #838 (line in Coconut source)
def _mode(old: _coconut.typing.Optional[Result]) -> Action[RunMode]:  #838 (line in Coconut source)
    if old is None:  #839 (line in Coconut source)
        return _coconut_tail_call_of(pure)(RunDependenciesChanged())  #839 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #840 (line in Coconut source)
            lambda changed: RunDependenciesChanged() if changed else RunDependenciesSame(),  #841 (line in Coconut source)
        _any_changed(old.built, iter(old.depends)))  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mode)  #838 (line in Coconut source)


@_coconut_tco  #846 (line in Coconut source)
def _any_changed(since: int, groups: T.Iterator[T.Tuple[Entry, ...]]) -> Action[Bool]:  #846 (line in Coconut source)
    # (whatever the rule needed later might depend on what it got earlier, so this goes in order)
    if (group := next(groups, None)) is None:  #848 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #848 (line in Coconut source)
    return _coconut_tail_call_of((bind))(demandAll(group, _coconut_partial(_is_newer, since), False),  #849 (line in Coconut source)
            (lambda found: pure(True) if (isinstance)(found, Just) else _any_changed(  #850 (line in Coconut source)
                since, groups)))  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_changed)  #846 (line in Coconut source)


if TYPE_CHECKING:  #857 (line in Coconut source)
    def _is_newer(since: int, result: Either[BaseException, Result]) -> bool:  #857 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #857 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #857 (line in Coconut source)
                pass  #857 (line in Coconut source)
            else:  #857 (line in Coconut source)
                _coconut.match_must_be_total(result)  #857 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #859 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #860 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #859 (line in Coconut source)
            _coconut_case_result_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #859 (line in Coconut source)
            return _coconut_case_result_1.changed > since  #859 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #860 (line in Coconut source)
            return True  #860 (line in Coconut source)


        raise _coconut.NotImplementedError  #857 (line in Coconut source)
else:  #857 (line in Coconut source)
    @_coconut_match_params('2 since, result', {"since": 'int', "result": 'Either[BaseException, Result]', "return": 'bool'})  #857 (line in Coconut source)
    def _is_newer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #857 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #857 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #857 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #857 (line in Coconut source)
        if not _coconut_match_check_7:  #859 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("since" not in _coconut_match_kwargs):  #859 (line in Coconut source)
                _coconut_match_set_name_since = _coconut_match_args[0]  #859 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #859 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #859 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Right, 'Right', 1)  # type: _coconut_matched_fields  #859 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #859 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_51[0]  #859 (line in Coconut source)
                        if not _coconut_match_kwargs:  #859 (line in Coconut source)
                            _coconut_match_check_7 = True  #859 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #859 (line in Coconut source)
                        _coconut_match_check_7 = None  #859 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_50, Right, 'Right', 1, ())  #859 (line in Coconut source)
            if _coconut_match_check_7:  #859 (line in Coconut source)
                since = _coconut_match_set_name_since  #859 (line in Coconut source)
                result = _coconut_match_set_name_result  #859 (line in Coconut source)

                return result.changed > since  #859 (line in Coconut source)

        if not _coconut_match_check_7:  #860 (line in Coconut source)
            if _coconut_match_args_len == 2:  #860 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #860 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #860 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Left, 'Left', 1)  # type: _coconut_matched_fields  #860 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #860 (line in Coconut source)
                        if not _coconut_match_kwargs:  #860 (line in Coconut source)
                            _coconut_match_check_7 = True  #860 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #860 (line in Coconut source)
                        _coconut_match_check_7 = None  #860 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_52, Left, 'Left', 1, ())  #860 (line in Coconut source)
            if _coconut_match_check_7:  #860 (line in Coconut source)

                return True  #860 (line in Coconut source)



        if not _coconut_match_check_7:  #857 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_newer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_1)  #857 (line in Coconut source)




def ruleFor(rules: SRules, key: T.Any) -> BuiltinRule:  #863 (line in Coconut source)
    if (rule := rules.builtinRules.get(type(key))) is None:  #864 (line in Coconut source)
        raise errorNoRuleToBuildType(type(key).__name__, showKey(key))  #865 (line in Coconut source)
    return rule  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ruleFor)  #863 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def _run_rule(  #869 (line in Coconut source)
    entry: Entry,  #870 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #871 (line in Coconut source)
    mode: RunMode  #872 (line in Coconut source)
    ) -> Action[Result]:  #873 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #873 (line in Coconut source)
        (lambda env: _running(  #874 (line in Coconut source)
            entry, old, mode, ruleFor(env.shared.rules, entry.key), env.shared.time())))  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_rule)  #869 (line in Coconut source)


@_coconut_tco  #880 (line in Coconut source)
def _running(  #880 (line in Coconut source)
    entry: Entry,  #881 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #882 (line in Coconut source)
    mode: RunMode,  #883 (line in Coconut source)
    rule: BuiltinRule,  #884 (line in Coconut source)
    start: float  #885 (line in Coconut source)
    ) -> Action[Result]:  #886 (line in Coconut source)
    return _coconut_tail_call_of(within)(  #886 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", version=rule.version),  #887 (line in Coconut source)
        (bind)(rule.run(entry.key, nothing if old is None else Just(old.store), mode),  #888 (line in Coconut source)
            (lambda result: (seqM)(_after_rule(entry.key, result.runChanged), withEnv(  #889 (line in Coconut source)
                _coconut_partial(_record, entry, old, rule, start, result))))))  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #880 (line in Coconut source)


if TYPE_CHECKING:  #896 (line in Coconut source)
    @_coconut_tco  #896 (line in Coconut source)
    def _after_rule(key: T.Any, changed: RunChanged) -> Action[Unit]:  #896 (line in Coconut source)

        if (_coconut.isinstance(changed, ChangedRecomputeSame) or _coconut.isinstance(changed, ChangedRecomputeDiff)):  #900 (line in Coconut source)
            return (bind)(getEnv, (lambda env: env.shared.finished(key)))  #901 (line in Coconut source)
        return pure(())  #902 (line in Coconut source)


else:  #896 (line in Coconut source)
    @_coconut_tco  #896 (line in Coconut source)
    @_coconut_match_params('2 key, changed', {"key": 'T.Any', "changed": 'RunChanged', "return": 'Action[Unit]'})  #896 (line in Coconut source)
    def _after_rule(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #896 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #896 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #896 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #896 (line in Coconut source)
        if not _coconut_match_check_8:  #898 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #898 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #898 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #898 (line in Coconut source)
                if not _coconut_match_kwargs:  #898 (line in Coconut source)
                    _coconut_match_check_8 = True  #898 (line in Coconut source)
            if _coconut_match_check_8:  #898 (line in Coconut source)
                _coconut_match_check_8 = False  #898 (line in Coconut source)
                if not _coconut_match_check_8:  #898 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, ChangedRecomputeSame):  #898 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is ChangedRecomputeSame and _coconut.len(_coconut_match_temp_54) == 0 else _coconut_match_data_fields(_coconut_match_temp_54, ChangedRecomputeSame, 'ChangedRecomputeSame', 0)  #898 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #898 (line in Coconut source)
                            _coconut_match_check_8 = True  #898 (line in Coconut source)

                if not _coconut_match_check_8:  #898 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54  #898 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, ChangedRecomputeDiff):  #898 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is ChangedRecomputeDiff and _coconut.len(_coconut_match_temp_56) == 0 else _coconut_match_data_fields(_coconut_match_temp_56, ChangedRecomputeDiff, 'ChangedRecomputeDiff', 0)  #898 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #898 (line in Coconut source)
                            _coconut_match_check_8 = True  #898 (line in Coconut source)

            if _coconut_match_check_8:  #898 (line in Coconut source)
                key = _coconut_match_set_name_key  #898 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env: env.shared.finished(key)))  #901 (line in Coconut source)

        if not _coconut_match_check_8:  #902 (line in Coconut source)
            if _coconut_match_args_len == 2:  #902 (line in Coconut source)
                if not _coconut_match_kwargs:  #902 (line in Coconut source)
                    _coconut_match_check_8 = True  #902 (line in Coconut source)
            if _coconut_match_check_8:  #902 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #902 (line in Coconut source)



        if _coconut_match_check_8 is False:  #896 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_rule', _coconut_match_args, _coconut_match_kwargs)  #896 (line in Coconut source)




@_coconut_tco  #905 (line in Coconut source)
def _record(  #905 (line in Coconut source)
    entry: Entry,  #906 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #907 (line in Coconut source)
    rule: BuiltinRule,  #908 (line in Coconut source)
    start: float,  #909 (line in Coconut source)
    run: RunResult[T.Any],  #910 (line in Coconut source)
    env: Env  #911 (line in Coconut source)
    ) -> IO[Result]:  #912 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #913 (line in Coconut source)
        lambda result: ident(result, side_effect=_coconut_partial(_keep, env.shared.database, entry, rule))  #914 (line in Coconut source)
        if run.runChanged != ChangedNothing()  #915 (line in Coconut source)
        else result,  #916 (line in Coconut source)
        (fmap)(_coconut_partial(_result, old, start, run, env), readIORef(env.local)))  #913 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #905 (line in Coconut source)


@_coconut_tco  #920 (line in Coconut source)
def _result(  #920 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #921 (line in Coconut source)
    start: float,  #922 (line in Coconut source)
    run: RunResult[T.Any],  #923 (line in Coconut source)
    env: Env,  #924 (line in Coconut source)
    local: Local  #925 (line in Coconut source)
    ) -> Result:  #926 (line in Coconut source)
    if old is not None and (_coconut.isinstance)(run.runChanged, (ChangedNothing, ChangedStore)):  #929 (line in Coconut source)
        return _coconut_tail_call_of(old._replace)(value=run.runValue, store=run.runStore)  #928 (line in Coconut source)
    return Result(  #929 (line in Coconut source)
            run.runValue,  #930 (line in Coconut source)
            run.runStore,  #931 (line in Coconut source)
            env.shared.step,  #932 (line in Coconut source)
            old.changed if old is not None and run.runChanged == ChangedRecomputeSame() else env.shared.step,  #933 (line in Coconut source)
            flattenDepends(local.depends),  #934 (line in Coconut source)
            env.shared.time() - start - local.discount,  #935 (line in Coconut source)
            local.traces)  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #920 (line in Coconut source)


@_coconut_tco  #941 (line in Coconut source)
def _keep(database: Database, entry: Entry, rule: BuiltinRule, result: Result) -> Unit:  #941 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(writeRecord(database.storage, Record(  #942 (line in Coconut source)
        entry.number,  #943 (line in Coconut source)
        database.kinds[type(entry.key)],  #944 (line in Coconut source)
        rule.binary.putOp(entry.key),  #945 (line in Coconut source)
        result.store,  #946 (line in Coconut source)
        result.built,  #947 (line in Coconut source)
        result.changed,  #948 (line in Coconut source)
        result.execution,  #949 (line in Coconut source)
        tuple((tuple([_coconut_obj.number for _coconut_obj in group]) for group in result.depends)),  #950 (line in Coconut source)
        tuple(((t.traceMessage, t.traceStart, t.traceEnd) for t in result.traces)))))  #951 (line in Coconut source)


# Building many things at once. Whatever thread is free takes the next one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #941 (line in Coconut source)


class _Group(_coconut.NamedTuple("_Group", [("left", 'int'), ("found", 'Maybe[T.Any]'), ("resume", '_coconut.typing.Callable[[Maybe[T.Any]], IO[Unit]]')])):  #958 (line in Coconut source)
    """How many haven't finished, and the first result that was looked for."""  #959 (line in Coconut source)


    __slots__ = ()  #958 (line in Coconut source)
    _coconut_is_data = True  #958 (line in Coconut source)
    __match_args__ = ('left', 'found', 'resume')  #958 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #958 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #958 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #958 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #958 (line in Coconut source)
    def __eq__(self, other):  #958 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #958 (line in Coconut source)
    def __hash__(self):  #958 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #958 (line in Coconut source)
    if not TYPE_CHECKING:  #958 (line in Coconut source)
        left: int  #958 (line in Coconut source)
        found: Maybe[T.Any]  #958 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[T.Any]], IO[Unit]]  #958 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #958 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #958 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #958 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #958 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #958 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, found, resume,) = _coconut.data_field_getters(3)  #958 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #958 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'found', 'resume'))  #958 (line in Coconut source)

@_coconut_tco  #962 (line in Coconut source)
def demandAll(  #962 (line in Coconut source)
    entries: T.Tuple[Entry, ...],  #963 (line in Coconut source)
    wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool],  #964 (line in Coconut source)
    on_and_on: bool  #965 (line in Coconut source)
    ) -> Action[Maybe[Either[BaseException, Result]]]:  #966 (line in Coconut source)
    """
    Builds all of entries, and gives the first result that's wanted (such as an
    exception), if there is one; then, what hasn't been started is only built
    if it should go on.
    """  #971 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #972 (line in Coconut source)
        (lambda env: _demand_all(  #973 (line in Coconut source)
            env,  #974 (line in Coconut source)
            [entry for entry in entries if not _settled(wanted, statusOf(entry))],  #975 (line in Coconut source)
            wanted,  #976 (line in Coconut source)
            on_and_on)))  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(demandAll)  #962 (line in Coconut source)


def _settled(wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], status: Status) -> bool:  #982 (line in Coconut source)
    return (_coconut.isinstance)(status, Ready) and not wanted(Right(status.result))  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settled)  #982 (line in Coconut source)


if TYPE_CHECKING:  #986 (line in Coconut source)
    @_coconut_tco  #986 (line in Coconut source)
    def _demand_all(env: Env, entries: T.List[Entry], wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], on_and_on: bool) -> Action[Maybe[Either[BaseException, Result]]]:  #986 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((entries,)))  #993 (line in Coconut source)
        if _coconut.isinstance(entries, _coconut.abc.Sequence) and _coconut.len(entries) == 0:  #993 (line in Coconut source)
            return pure(nothing)  #993 (line in Coconut source)
        if len(entries) == 1:  #994 (line in Coconut source)
            return _one_by_one(iter(entries), wanted, on_and_on, nothing)  #995 (line in Coconut source)
        return capture(lambda env, resume:  #996 (line in Coconut source)
            (bind)(  #1007 (line in Coconut source)
            newIORef(_Group(len(entries), nothing, (  #1001 (line in Coconut source)
            lambda found: addPool(  #1002 (line in Coconut source)
                PoolException if (isinstance)(found, Just) else PoolResume,  #1003 (line in Coconut source)
                env.shared.pool,  #1004 (line in Coconut source)
                resume(Right(found)))))),  #1005 (line in Coconut source)
            (lambda group: _share(env, _Shared(entries, _itertools.count(), wanted, on_and_on, group)))))  #1007 (line in Coconut source)


else:  #986 (line in Coconut source)
    @_coconut_tco  #986 (line in Coconut source)
    @_coconut_match_params('0 env, entries, wanted, on_and_on', {"env": 'Env', "entries": 'T.List[Entry]', "wanted": '_coconut.typing.Callable[[Either[BaseException, Result]], bool]', "on_and_on": 'bool', "return": 'Action[Maybe[Either[BaseException, Result]]]'})  #986 (line in Coconut source)
    def _demand_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #986 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #986 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #986 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #986 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #986 (line in Coconut source)
        if not _coconut_match_check_9:  #993 (line in Coconut source)
            if _coconut_match_args_len == 4:  #993 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #993 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 0):  #993 (line in Coconut source)
                    if not _coconut_match_kwargs:  #993 (line in Coconut source)
                        _coconut_match_check_9 = True  #993 (line in Coconut source)
            if _coconut_match_check_9:  #993 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #993 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #993 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #993 (line in Coconut source)

        if not _coconut_match_check_9:  #994 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #994 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("entries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("on_and_on" in _coconut_match_kwargs)):  #994 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #994 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entries")  #994 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wanted")  #994 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("on_and_on")  #994 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_59  #994 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_match_temp_60  #994 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_61  #994 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_match_temp_62  #994 (line in Coconut source)
                if not _coconut_match_kwargs:  #994 (line in Coconut source)
                    _coconut_match_check_9 = True  #994 (line in Coconut source)
            if _coconut_match_check_9:  #994 (line in Coconut source)
                env = _coconut_match_set_name_env  #994 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #994 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #994 (line in Coconut source)
                on_and_on = _coconut_match_set_name_on_and_on  #994 (line in Coconut source)
                if len(entries) == 1:  #994 (line in Coconut source)

                    return _coconut_tail_call_of(_one_by_one)(iter(entries), wanted, on_and_on, nothing)  #995 (line in Coconut source)
                else:  #994 (line in Coconut source)
                    _coconut_match_check_9 = False  #994 (line in Coconut source)

        if not _coconut_match_check_9:  #996 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #996 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("entries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("on_and_on" in _coconut_match_kwargs)):  #996 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entries")  #996 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wanted")  #996 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("on_and_on")  #996 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_match_temp_63  #996 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_64  #996 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_match_temp_65  #996 (line in Coconut source)
                if not _coconut_match_kwargs:  #996 (line in Coconut source)
                    _coconut_match_check_9 = True  #996 (line in Coconut source)
            if _coconut_match_check_9:  #996 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #996 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #996 (line in Coconut source)
                on_and_on = _coconut_match_set_name_on_and_on  #996 (line in Coconut source)

                return _coconut_tail_call_of(capture)(lambda env, resume:  #1001 (line in Coconut source)
                    (bind)(  #1007 (line in Coconut source)
                    newIORef(_Group(len(entries), nothing, (  #1001 (line in Coconut source)
                    lambda found: addPool(  #1002 (line in Coconut source)
                        PoolException if (isinstance)(found, Just) else PoolResume,  #1003 (line in Coconut source)
                        env.shared.pool,  #1004 (line in Coconut source)
                        resume(Right(found)))))),  #1005 (line in Coconut source)
                    (lambda group: _share(env, _Shared(entries, _itertools.count(), wanted, on_and_on, group)))))  #1007 (line in Coconut source)



        if _coconut_match_check_9 is False:  #986 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _demand_all', _coconut_match_args, _coconut_match_kwargs)  #986 (line in Coconut source)




@_coconut_tco  #1010 (line in Coconut source)
def _one_by_one(  #1010 (line in Coconut source)
    entries: T.Iterator[Entry],  #1011 (line in Coconut source)
    wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool],  #1012 (line in Coconut source)
    on_and_on: bool,  #1013 (line in Coconut source)
    found: Maybe[T.Any]  #1014 (line in Coconut source)
    ) -> Action[Maybe[T.Any]]:  #1015 (line in Coconut source)
    if (found != nothing and not on_and_on) or (entry := next(entries, None)) is None:  #1018 (line in Coconut source)
        return _coconut_tail_call_of(pure)(found)  #1017 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_demand(entry),  #1019 (line in Coconut source)
            (lambda result: _one_by_one(  #1020 (line in Coconut source)
                entries,  #1021 (line in Coconut source)
                wanted,  #1022 (line in Coconut source)
                on_and_on,  #1023 (line in Coconut source)
                Just(result) if (isinstance)(found, Nothing) and wanted(result) else found)))  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_by_one)  #1010 (line in Coconut source)


class _Shared(_coconut.NamedTuple("_Shared", [("entries", 'T.List[Entry]'), ("numbers", 'T.Iterator[int]'), ("wanted", '_coconut.typing.Callable[[Either[BaseException, Result]], bool]'), ("on_and_on", 'bool'), ("group", 'IORef[_Group]')])):  #1030 (line in Coconut source)
    """What the jobs that build a group take the next one from."""  #1037 (line in Coconut source)


    __slots__ = ()  #1030 (line in Coconut source)
    _coconut_is_data = True  #1030 (line in Coconut source)
    __match_args__ = ('entries', 'numbers', 'wanted', 'on_and_on', 'group')  #1030 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1030 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1030 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1030 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1030 (line in Coconut source)
    def __eq__(self, other):  #1030 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1030 (line in Coconut source)
    def __hash__(self):  #1030 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1030 (line in Coconut source)
    if not TYPE_CHECKING:  #1030 (line in Coconut source)
        entries: T.List[Entry]  #1030 (line in Coconut source)
        numbers: T.Iterator[int]  #1030 (line in Coconut source)
        wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool]  #1030 (line in Coconut source)
        on_and_on: bool  #1030 (line in Coconut source)
        group: IORef[_Group]  #1030 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1030 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1030 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1030 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1030 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1030 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, numbers, wanted, on_and_on, group,) = _coconut.data_field_getters(5)  #1030 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1030 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'numbers', 'wanted', 'on_and_on', 'group'))  #1030 (line in Coconut source)

@_coconut_tco  #1040 (line in Coconut source)
def _share(env: Env, shared: _Shared) -> IO[Unit]:  #1040 (line in Coconut source)
    # (whichever thread takes this job adds it again, for any other that's free)
    return _coconut_tail_call_of(addPool)(PoolStart, env.shared.pool, (bind)(IO(lambda: next(shared.numbers)),  #1042 (line in Coconut source)
        (lambda i: pure(()) if i >= len(shared.entries)  #1043 (line in Coconut source)
        else (  #1044 (line in Coconut source)
        seqM)(  #1045 (line in Coconut source)
        (_share(env, shared) if i + 1 < len(shared.entries) else pure(())),  #1044 (line in Coconut source)
        runAction(env, _build_next(shared, i), const(pure(())))))))  #1045 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_share)  #1040 (line in Coconut source)


@_coconut_tco  #1049 (line in Coconut source)
def _build_next(shared: _Shared, i: int) -> Action[Unit]:  #1049 (line in Coconut source)
    if i >= len(shared.entries):  #1050 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #1050 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_demand(shared.entries[i]), (lambda result: withEnv(  #1051 (line in Coconut source)
            lambda _: (seqM)((bind)(atomicModifyIORef(shared.group, _coconut_partial(_found, shared.wanted, result)), ident), readIORef(  #1052 (line in Coconut source)
                shared.group))))),  #1053 (line in Coconut source)
            (lambda group: pure(()) if (isinstance)(group.found, Just) and not shared.on_and_on  #1056 (line in Coconut source)
            else _build_next(shared, next(shared.numbers))))  #1057 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build_next)  #1049 (line in Coconut source)


if TYPE_CHECKING:  #1062 (line in Coconut source)
    def _found(wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], result: Either[BaseException, Result], g: _Group) -> (_coconut.typing.Tuple[_Group, IO[Unit]]):  #1062 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1068 (line in Coconut source)
        if _coconut.isinstance(g, _Group) and _coconut.isinstance(g.found, Just) and _coconut.bool():  #1068 (line in Coconut source)
            _coconut_case_left_0 = g.left  #1068 (line in Coconut source)
            _coconut_case_g_0 = g  #1068 (line in Coconut source)
            return (_coconut_case_g_0._replace(left=_coconut_case_left_0 - 1), pure(()))  #1068 (line in Coconut source)
        _coconut_case_g_1 = _coconut_sentinel  #1069 (line in Coconut source)
        if wanted(result):  #1069 (line in Coconut source)
            return (_coconut_case_g_1._replace(left=_coconut_case_g_1.left - 1, found=Just(result)), _coconut_case_g_1.resume(Just(result)))  #1070 (line in Coconut source)
        _coconut_case_g_2 = _coconut_sentinel  #1072 (line in Coconut source)
        return (  #1072 (line in Coconut source)
            _coconut_case_g_2._replace(left=_coconut_case_g_2.left - 1), _coconut_case_g_2.resume(nothing) if _coconut_case_g_2.left == 1 else pure(()))  #1073 (line in Coconut source)


# What rules use to need things:


else:  #1062 (line in Coconut source)
    @_coconut_match_params('0 wanted, result, g', {"wanted": '_coconut.typing.Callable[[Either[BaseException, Result]], bool]', "result": 'Either[BaseException, Result]', "g": '_Group', "return": '(_coconut.typing.Tuple[_Group, IO[Unit]])'})  #1062 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1062 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1062 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1062 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1062 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1062 (line in Coconut source)
        if not _coconut_match_check_10:  #1068 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1068 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #1068 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #1068 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _Group):  #1068 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_66  #1068 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is _Group and _coconut.len(_coconut_match_temp_66) == 3 else _coconut_match_data_fields(_coconut_match_temp_66, _Group, '_Group', 3)  #1068 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #1068 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_67[0]  #1068 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67[1]  #1068 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_68, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1068 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Just, 'Just', 1)  # type: _coconut_matched_fields  #1068 (line in Coconut source)
                            if _coconut_match_temp_69 is not None:  #1068 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1068 (line in Coconut source)
                                    _coconut_match_check_10 = True  #1068 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #1068 (line in Coconut source)
                                _coconut_match_check_10 = None  #1068 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_68, Just, 'Just', 1, ())  #1068 (line in Coconut source)
            if _coconut_match_check_10:  #1068 (line in Coconut source)
                g = _coconut_match_set_name_g  #1068 (line in Coconut source)
                left = _coconut_match_set_name_left  #1068 (line in Coconut source)

                return (g._replace(left=left - 1), pure(()))  #1068 (line in Coconut source)

        if not _coconut_match_check_10:  #1069 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1069 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #1069 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #1069 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #1069 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #1069 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_70  #1069 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_71  #1069 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_72  #1069 (line in Coconut source)
                if not _coconut_match_kwargs:  #1069 (line in Coconut source)
                    _coconut_match_check_10 = True  #1069 (line in Coconut source)
            if _coconut_match_check_10:  #1069 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #1069 (line in Coconut source)
                result = _coconut_match_set_name_result  #1069 (line in Coconut source)
                g = _coconut_match_set_name_g  #1069 (line in Coconut source)
                if wanted(result):  #1069 (line in Coconut source)

                    return (g._replace(left=g.left - 1, found=Just(result)), g.resume(Just(result)))  #1070 (line in Coconut source)
                else:  #1069 (line in Coconut source)
                    _coconut_match_check_10 = False  #1069 (line in Coconut source)

        if not _coconut_match_check_10:  #1072 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1072 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #1072 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #1072 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_73  #1072 (line in Coconut source)
                if not _coconut_match_kwargs:  #1072 (line in Coconut source)
                    _coconut_match_check_10 = True  #1072 (line in Coconut source)
            if _coconut_match_check_10:  #1072 (line in Coconut source)
                g = _coconut_match_set_name_g  #1072 (line in Coconut source)

                return (g._replace(left=g.left - 1), g.resume(nothing) if g.left == 1 else pure(()))  #1073 (line in Coconut source)






        if not _coconut_match_check_10:  #1062 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_2)  #1062 (line in Coconut source)




_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1080 (line in Coconut source)

@_coconut_tco  #1081 (line in Coconut source)
def timed(m: Action[_coconut_typevar_A_15]) -> Action[_coconut_typevar_A_15]:  #1080 (line in Coconut source)
    """m, whose time doesn't count towards the rule that's running."""  #1081 (line in Coconut source)
    return _coconut_tail_call_of(getEnv.__bind__)(lambda env: _timed(m, env.shared.time, env.shared.time()))  #1082 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timed)  #1080 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1085 (line in Coconut source)

@_coconut_tco  #1085 (line in Coconut source)
def _timed(m: Action[_coconut_typevar_A_16], time: _coconut.typing.Callable[[], float], start: float) -> Action[_coconut_typevar_A_16]:  #1085 (line in Coconut source)
    return _coconut_tail_call_of(Action)(  #1085 (line in Coconut source)
        Bind(m, lambda x: (fmap)(lambda _: x, addDiscount(time() - start))))  #1086 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #1085 (line in Coconut source)


@_coconut_tco  #1090 (line in Coconut source)
def apply(keys: _coconut.typing.Iterable[T.Any]) -> Action[T.List[T.Any]]:  #1090 (line in Coconut source)
    """
    apply :: (RuleResult key ~ value, ShakeValue key, Typeable value) => [key] -> Action [value]
    -- the results of keys, which are built at the same time if there are
    --  enough threads
    """  #1095 (line in Coconut source)
    return _coconut_tail_call_of(_apply)(tuple(keys))  #1096 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #1090 (line in Coconut source)


if TYPE_CHECKING:  #1099 (line in Coconut source)
    @_coconut_tco  #1099 (line in Coconut source)
    def _apply(keys: T.Tuple[T.Any, ...]) -> Action[T.List[T.Any]]:  #1099 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((keys,)))  #1101 (line in Coconut source)
        if _coconut.isinstance(keys, _coconut.abc.Sequence) and _coconut.len(keys) == 0:  #1101 (line in Coconut source)
            return pure([])  #1101 (line in Coconut source)
        return (bind)(getEnv, (lambda env: _need_all(env, _entries(env, keys))))  #1102 (line in Coconut source)


else:  #1099 (line in Coconut source)
    @_coconut_tco  #1099 (line in Coconut source)
    @_coconut_match_params('0 keys', {"keys": 'T.Tuple[T.Any, ...]', "return": 'Action[T.List[T.Any]]'})  #1099 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1099 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1099 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1099 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1099 (line in Coconut source)
        if not _coconut_match_check_11:  #1101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1101 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #1101 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_74, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_74) == 0):  #1101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1101 (line in Coconut source)
                        _coconut_match_check_11 = True  #1101 (line in Coconut source)
            if _coconut_match_check_11:  #1101 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #1101 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1101 (line in Coconut source)

                return _coconut_tail_call_of(pure)([])  #1101 (line in Coconut source)

        if not _coconut_match_check_11:  #1102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("keys" in _coconut_match_kwargs)):  #1102 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("keys")  #1102 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_match_temp_75  #1102 (line in Coconut source)
                if not _coconut_match_kwargs:  #1102 (line in Coconut source)
                    _coconut_match_check_11 = True  #1102 (line in Coconut source)
            if _coconut_match_check_11:  #1102 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #1102 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env: _need_all(env, _entries(env, keys))))  #1102 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1099 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply', _coconut_match_args, _coconut_match_kwargs)  #1099 (line in Coconut source)




@_coconut_tco  #1105 (line in Coconut source)
def _need_all(env: Env, entries: T.Tuple[Entry, ...]) -> Action[T.List[T.Any]]:  #1105 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(  #1109 (line in Coconut source)
        (seqM)(  #1108 (line in Coconut source)
        (bind)(  #1107 (line in Coconut source)
        timed(demandAll(entries, (lambda result: not result), env.shared.opts.shakeStaunch)),  #1106 (line in Coconut source)
        _coconut_lambda_partial(maybe, pure(()), _coconut_lambda_partial(either, throwAction, lambda _: pure(())))),  #1107 (line in Coconut source)
        modifyLocal(lambda local: local._replace(depends=(entries, local.depends)))),  #1108 (line in Coconut source)
        withEnv(  #1109 (line in Coconut source)
            lambda _: IO(  #1110 (line in Coconut source)
                lambda: [T.cast(T.Any, statusOf(entry)).result.value for entry in entries])))  #1111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_need_all)  #1105 (line in Coconut source)


def _entries(env: Env, keys: T.Tuple[T.Any, ...]) -> T.Tuple[Entry, ...]:  #1117 (line in Coconut source)
    _coconut_match_to_0 = env.blocked  #1118 (line in Coconut source)
    _coconut_match_check_12 = False  #1118 (line in Coconut source)
    if TYPE_CHECKING:  #1118 (line in Coconut source)
        _coconut_match_set_name_reason = _coconut.unmatched  #1118 (line in Coconut source)
        reason = _coconut.unmatched  #1118 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1118 (line in Coconut source)
        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #1118 (line in Coconut source)
        if _coconut_match_temp_76 is not None:  #1118 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_76[0]  #1118 (line in Coconut source)
            _coconut_match_check_12 = True  #1118 (line in Coconut source)
    if _coconut_match_check_12:  #1118 (line in Coconut source)
        reason = _coconut_match_set_name_reason  #1118 (line in Coconut source)
    if _coconut_match_check_12:  #1118 (line in Coconut source)
        raise errorNoApply(type(keys[0]).__name__, Just(showKey(keys[0])), reason)  #1119 (line in Coconut source)
    elif TYPE_CHECKING:  #1119 (line in Coconut source)
        assert not _coconut.isinstance(env.blocked, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1119 (line in Coconut source)
    return tuple(_coconut.map(_coconut_partial(entryOf, env.shared.database), keys))  #1120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #1117 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1123 (line in Coconut source)

@_coconut_tco  #1126 (line in Coconut source)
def apply1(key: RuleResult[_coconut_typevar_A_17]) -> Action[_coconut_typevar_A_17]:  #1123 (line in Coconut source)
    """
    apply1 :: (RuleResult key ~ value, ShakeValue key, Typeable value) => key -> Action value
    """  #1126 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), apply([key,]))  #1127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply1)  #1123 (line in Coconut source)


@_coconut_tco  #1130 (line in Coconut source)
def getDatabaseValue(key: T.Any) -> Action[Maybe[Result]]:  #1130 (line in Coconut source)
    """
    getDatabaseValue :: (RuleResult key ~ value, ShakeValue key, Typeable value) => key -> Action (Maybe (Result (Either ByteString value)))
    -- the last result for key, without building it (its value is None if it's
    --  from an earlier build)
    """  #1135 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: IO(  #1136 (line in Coconut source)
        lambda: nothing if (  #1137 (line in Coconut source)
            entry := env.shared.database.entries.get(key)  #1138 (line in Coconut source)
        ) is None else _last_result(statusOf(entry))))  #1139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDatabaseValue)  #1130 (line in Coconut source)


if TYPE_CHECKING:  #1143 (line in Coconut source)
    @_coconut_tco  #1143 (line in Coconut source)
    def _last_result(status: Status) -> Maybe[Result]:  #1143 (line in Coconut source)

        if _coconut.isinstance(status, Ready):  #1145 (line in Coconut source)
            result = status.result  #1145 (line in Coconut source)
            return Just(result)  #1145 (line in Coconut source)
        if _coconut.isinstance(status, Loaded):  #1146 (line in Coconut source)
            old = status.old  #1146 (line in Coconut source)
            return Just(old)  #1146 (line in Coconut source)
        if _coconut.isinstance(status, Running):  #1147 (line in Coconut source)
            before = status.before  #1147 (line in Coconut source)
            if before is not None:  #1147 (line in Coconut source)
                return Just(before)  #1147 (line in Coconut source)
        return nothing  #1148 (line in Coconut source)


else:  #1143 (line in Coconut source)
    @_coconut_tco  #1143 (line in Coconut source)
    @_coconut_match_params('1 status', {"status": 'Status', "return": 'Maybe[Result]'})  #1143 (line in Coconut source)
    def _last_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1143 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1143 (line in Coconut source)
        if not _coconut_match_check_13:  #1145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1145 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #1145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Ready):  #1145 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is Ready and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, Ready, 'Ready', 1)  #1145 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #1145 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_78[0]  #1145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1145 (line in Coconut source)
                            _coconut_match_check_13 = True  #1145 (line in Coconut source)
            if _coconut_match_check_13:  #1145 (line in Coconut source)
                result = _coconut_match_set_name_result  #1145 (line in Coconut source)

                return _coconut_tail_call_of(Just)(result)  #1145 (line in Coconut source)

        if not _coconut_match_check_13:  #1146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1146 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #1146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Loaded):  #1146 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is Loaded and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, Loaded, 'Loaded', 1)  #1146 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #1146 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_80[0]  #1146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1146 (line in Coconut source)
                            _coconut_match_check_13 = True  #1146 (line in Coconut source)
            if _coconut_match_check_13:  #1146 (line in Coconut source)
                old = _coconut_match_set_name_old  #1146 (line in Coconut source)

                return _coconut_tail_call_of(Just)(old)  #1146 (line in Coconut source)

        if not _coconut_match_check_13:  #1147 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1147 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #1147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, Running):  #1147 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is Running and _coconut.len(_coconut_match_temp_81) == 2 else _coconut_match_data_fields(_coconut_match_temp_81, Running, 'Running', 2)  #1147 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #1147 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_82[1]  #1147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1147 (line in Coconut source)
                            _coconut_match_check_13 = True  #1147 (line in Coconut source)
            if _coconut_match_check_13:  #1147 (line in Coconut source)
                before = _coconut_match_set_name_before  #1147 (line in Coconut source)
                if before is not None:  #1147 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(before)  #1147 (line in Coconut source)
                else:  #1147 (line in Coconut source)
                    _coconut_match_check_13 = False  #1147 (line in Coconut source)

        if not _coconut_match_check_13:  #1148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1148 (line in Coconut source)
                if not _coconut_match_kwargs:  #1148 (line in Coconut source)
                    _coconut_match_check_13 = True  #1148 (line in Coconut source)
            if _coconut_match_check_13:  #1148 (line in Coconut source)

                return nothing  #1148 (line in Coconut source)



        if _coconut_match_check_13 is False:  #1143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _last_result', _coconut_match_args, _coconut_match_kwargs)  #1143 (line in Coconut source)




__all__ = [  #1151 (line in Coconut source)
    "RuleResult",  #1152 (line in Coconut source)
    "RunMode",  #1153 (line in Coconut source)
    "RunChanged",  #1154 (line in Coconut source)
    "RunResult",  #1155 (line in Coconut source)
    "Trace",  #1156 (line in Coconut source)
    "Entry",  #1157 (line in Coconut source)
    "Result",  #1158 (line in Coconut source)
    "Status",  #1159 (line in Coconut source)
    "BinaryOp",  #1160 (line in Coconut source)
    "BuiltinRule",  #1161 (line in Coconut source)
    "UserRule",  #1162 (line in Coconut source)
    "Target",  #1163 (line in Coconut source)
    "SRules",  #1164 (line in Coconut source)
    "RulesEnv",  #1165 (line in Coconut source)
    "newRules",  #1166 (line in Coconut source)
    "modifyRulesScoped",  #1167 (line in Coconut source)
    "runRules",  #1168 (line in Coconut source)
    "getShakeOptionsRules",  #1169 (line in Coconut source)
    "addBuiltinRuleEx",  #1170 (line in Coconut source)
    "addBuiltinRuleAt",  #1171 (line in Coconut source)
    "ruleLocation",  #1172 (line in Coconut source)
    "noLint",  #1173 (line in Coconut source)
    "noIdentity",  #1174 (line in Coconut source)
    "addUserRule",  #1175 (line in Coconut source)
    "priority",  #1176 (line in Coconut source)
    "alternatives",  #1177 (line in Coconut source)
    "versioned",  #1178 (line in Coconut source)
    "action",  #1179 (line in Coconut source)
    "withoutActions",  #1180 (line in Coconut source)
    "addTarget",  #1181 (line in Coconut source)
    "withTargetDocs",  #1182 (line in Coconut source)
    "withoutTargets",  #1183 (line in Coconut source)
    "addHelpSuffix",  #1184 (line in Coconut source)
    "UserRules",  #1185 (line in Coconut source)
    "getUserRules",  #1186 (line in Coconut source)
    "getUserRuleList",  #1187 (line in Coconut source)
    "getUserRuleMaybe",  #1188 (line in Coconut source)
    "getUserRuleOne",  #1189 (line in Coconut source)
    "Local",  #1190 (line in Coconut source)
    "Stack",  #1191 (line in Coconut source)
    "Database",  #1192 (line in Coconut source)
    "Global",  #1193 (line in Coconut source)
    "Env",  #1194 (line in Coconut source)
    "getEnv",  #1195 (line in Coconut source)
    "getLocal",  #1196 (line in Coconut source)
    "modifyLocal",  #1197 (line in Coconut source)
    "addDiscount",  #1198 (line in Coconut source)
    "newLocal",  #1199 (line in Coconut source)
    "mergeLocals",  #1200 (line in Coconut source)
    "flattenDepends",  #1201 (line in Coconut source)
    "showKey",  #1202 (line in Coconut source)
    "topKey",  #1203 (line in Coconut source)
    "exceptionStack",  #1204 (line in Coconut source)
    "entryOf",  #1205 (line in Coconut source)
    "statusOf",  #1206 (line in Coconut source)
    "shakeException",  #1207 (line in Coconut source)
    "ruleFor",  #1208 (line in Coconut source)
    "demandAll",  #1209 (line in Coconut source)
    "timed",  #1210 (line in Coconut source)
    "apply",  #1211 (line in Coconut source)
    "apply1",  #1212 (line in Coconut source)
    "getDatabaseValue",  #1213 (line in Coconut source)
    "Waiting",  #1214 (line in Coconut source)
    "Rules",  #1215 (line in Coconut source)
    "RunDependenciesSame",  #1216 (line in Coconut source)
    "RunDependenciesChanged",  #1217 (line in Coconut source)
    "ChangedNothing",  #1218 (line in Coconut source)
    "ChangedStore",  #1219 (line in Coconut source)
    "ChangedRecomputeSame",  #1220 (line in Coconut source)
    "ChangedRecomputeDiff",  #1221 (line in Coconut source)
    "Missing",  #1222 (line in Coconut source)
    "Loaded",  #1223 (line in Coconut source)
    "Running",  #1224 (line in Coconut source)
    "Ready",  #1225 (line in Coconut source)
    "Failed",  #1226 (line in Coconut source)
    "One",  #1227 (line in Coconut source)
    "Unordered",  #1228 (line in Coconut source)
    "Priority",  #1229 (line in Coconut source)
    "Alternative",  #1230 (line in Coconut source)
    "Versioned"]  #1231 (line in Coconut source)
