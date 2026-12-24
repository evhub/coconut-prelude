#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc0bd2453

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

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
_coconut.class_named(_coconut_py_str('RunMode'))(_coconut_union_RunMode)  #77 (line in Coconut source)
class RunDependenciesSame(_coconut_union_RunMode, _coconut.collections.namedtuple("RunDependenciesSame", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)



if TYPE_CHECKING:  #77 (line in Coconut source)
    RunMode = RunDependenciesSame | RunDependenciesChanged  #77 (line in Coconut source)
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
_coconut.class_named(_coconut_py_str('RunChanged'))(_coconut_union_RunChanged)  #86 (line in Coconut source)
class ChangedNothing(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedNothing", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)



if TYPE_CHECKING:  #86 (line in Coconut source)
    RunChanged = ChangedNothing | ChangedStore | ChangedRecomputeSame | ChangedRecomputeDiff  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_RunChanged.__union_variants__ = (ChangedNothing, ChangedStore, ChangedRecomputeSame, ChangedRecomputeDiff)  #86 (line in Coconut source)
    _coconut_union_RunChanged.__union__ = _coconut_union_RunChanged  #86 (line in Coconut source)
    RunChanged = _coconut_union_RunChanged  #86 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #103 (line in Coconut source)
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
    class _coconut_data_fields_RunResult(_coconut.typing.NamedTuple("RunResult", [("runChanged", 'RunChanged'), ("runStore", 'bytes'), ("runValue", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #98 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        runChanged: RunChanged  #98 (line in Coconut source)
        runStore: bytes  #98 (line in Coconut source)
        runValue: _coconut_typevar_A_1  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runChanged, runStore, runValue,) = _coconut.data_field_getters(3)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)

    def __fmap__(  #103 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> RunResult[_coconut_typevar_B_0]:  #104 (line in Coconut source)
        return RunResult(  #103 (line in Coconut source)
            self.runChanged, self.runStore, func(self.runValue))  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runChanged', 'runStore', 'runValue'))  #103 (line in Coconut source)

class Trace(_coconut.typing.NamedTuple("Trace", [("traceMessage", 'str'), ("traceStart", 'float'), ("traceEnd", 'float')])):  #108 (line in Coconut source)
    """
    data Trace
    -- something that a rule did, from and until when (in seconds since the
    --  build started)
    """  #113 (line in Coconut source)


    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('traceMessage', 'traceStart', 'traceEnd')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        traceMessage: str  #108 (line in Coconut source)
        traceStart: float  #108 (line in Coconut source)
        traceEnd: float  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (traceMessage, traceStart, traceEnd,) = _coconut.data_field_getters(3)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('traceMessage', 'traceStart', 'traceEnd'))  #108 (line in Coconut source)

class Entry(_coconut.typing.NamedTuple("Entry", [("number", 'int'), ("key", 'T.Any'), ("status", 'IORef[Status]')])):  #116 (line in Coconut source)
    """A key that has been needed. There's one for each key."""  #117 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('number', 'key', 'status')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        number: int  #116 (line in Coconut source)
        key: T.Any  #116 (line in Coconut source)
        status: IORef[Status]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, key, status,) = _coconut.data_field_getters(3)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #118 (line in Coconut source)
        return self is other  #118 (line in Coconut source)


    def __hash__(self) -> int:  #120 (line in Coconut source)
        return id(self)  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'key', 'status'))  #120 (line in Coconut source)

class Result(_coconut.typing.NamedTuple("Result", [("value", 'T.Any'), ("store", 'bytes'), ("built", 'int'), ("changed", 'int'), ("depends", 'T.Tuple[T.Tuple[Entry, ...], ...]'), ("execution", 'float'), ("traces", 'T.Tuple[Trace, ...]')])):  #123 (line in Coconut source)
    """
    What a rule gave: in which build it ran, in which one the value was last
    different, and what it needed, as groups that were needed together.
    """  #135 (line in Coconut source)


    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('value', 'store', 'built', 'changed', 'depends', 'execution', 'traces')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        value: T.Any  #123 (line in Coconut source)
        store: bytes  #123 (line in Coconut source)
        built: int  #123 (line in Coconut source)
        changed: int  #123 (line in Coconut source)
        depends: T.Tuple[T.Tuple[Entry, ...], ...]  #123 (line in Coconut source)
        execution: float  #123 (line in Coconut source)
        traces: T.Tuple[Trace, ...]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, store, built, changed, depends, execution, traces,) = _coconut.data_field_getters(7)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'store', 'built', 'changed', 'depends', 'execution', 'traces'))  #123 (line in Coconut source)

if TYPE_CHECKING:  #138 (line in Coconut source)
    Waiting = _coconut.TypeAliasType("Waiting", 'T.Tuple[_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], ...]')  # type: _coconut.typing.TypeAlias  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    Waiting = _coconut_type_alias('Waiting', 'T.Tuple[_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], ...]', _coconut.globals())  #138 (line in Coconut source)



class _coconut_union_Status(_coconut.union_base):  #141 (line in Coconut source)
    """What's known about a key in this build."""  #142 (line in Coconut source)
# it has never been built, or it was in an earlier build (so there's no value yet)
    __slots__ = ()  #141 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Missing], _coconut.typing.Type[Loaded], _coconut.typing.Type[Running], _coconut.typing.Type[Ready], _coconut.typing.Type[Failed]], ...]]'  #141 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Status]]'  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        _coconut_union_variants = ('Missing', 'Loaded', 'Running', 'Ready', 'Failed')  #141 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Status'))(_coconut_union_Status)  #141 (line in Coconut source)
class Missing(_coconut_union_Status, _coconut.collections.namedtuple("Missing", ()), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ()  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)

class Loaded(_coconut_union_Status, _coconut.typing.NamedTuple("Loaded", [("old", 'Result')]), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('old',)  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        old: Result  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (old,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('old',))  #145 (line in Coconut source)
# it's being built or checked, and this is what goes on when it's done
class Running(_coconut_union_Status, _coconut.typing.NamedTuple("Running", [("waiting", 'Waiting'), ("before", '_coconut.typing.Optional[Result]')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('waiting', 'before')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        waiting: Waiting  #147 (line in Coconut source)
        before: _coconut.typing.Optional[Result]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (waiting, before,) = _coconut.data_field_getters(2)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('waiting', 'before'))  #147 (line in Coconut source)
class Ready(_coconut_union_Status, _coconut.typing.NamedTuple("Ready", [("result", 'Result')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('result',)  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        result: Result  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #148 (line in Coconut source)
class Failed(_coconut_union_Status, _coconut.typing.NamedTuple("Failed", [("error", 'BaseException'), ("before", '_coconut.typing.Optional[Result]')]), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('error', 'before')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        error: BaseException  #149 (line in Coconut source)
        before: _coconut.typing.Optional[Result]  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error, before,) = _coconut.data_field_getters(2)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error', 'before'))  #149 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    Status = Missing | Loaded | Running | Ready | Failed  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    _coconut_union_Status.__union_variants__ = (Missing, Loaded, Running, Ready, Failed)  #141 (line in Coconut source)
    _coconut_union_Status.__union__ = _coconut_union_Status  #141 (line in Coconut source)
    Status = _coconut_union_Status  #141 (line in Coconut source)

class BinaryOp(_coconut.typing.NamedTuple("BinaryOp", [("putOp", '_coconut.typing.Callable[[T.Any], bytes]'), ("getOp", '_coconut.typing.Callable[[bytes], T.Any]')])):  #152 (line in Coconut source)
    """How keys are kept."""  #153 (line in Coconut source)


    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('putOp', 'getOp')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        putOp: _coconut.typing.Callable[[T.Any], bytes]  #152 (line in Coconut source)
        getOp: _coconut.typing.Callable[[bytes], T.Any]  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (putOp, getOp,) = _coconut.data_field_getters(2)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('putOp', 'getOp'))  #152 (line in Coconut source)

class BuiltinRule(_coconut.typing.NamedTuple("BuiltinRule", [("lint", '_coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]'), ("identity", '_coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]'), ("run", '_coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]'), ("binary", 'BinaryOp'), ("version", 'int'), ("location", 'str')])):  #156 (line in Coconut source)
    """
    data BuiltinRule
    -- a kind of rule: what to do for a key, given what was kept of its last
    --  result, whether a value is still right, and a value's identity (for
    --  sharing results)
    """  #169 (line in Coconut source)


# Defining rules:


    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('lint', 'identity', 'run', 'binary', 'version', 'location')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]  #156 (line in Coconut source)
        identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]  #156 (line in Coconut source)
        run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]  #156 (line in Coconut source)
        binary: BinaryOp  #156 (line in Coconut source)
        version: int  #156 (line in Coconut source)
        location: str  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lint, identity, run, binary, version, location,) = _coconut.data_field_getters(6)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lint', 'identity', 'run', 'binary', 'version', 'location'))  #156 (line in Coconut source)

class _coconut_union_UserRule(_coconut.union_base):  #175 (line in Coconut source)
    """
    data UserRule a
    -- the rules of a type that were added, and how to choose among them
    """  #179 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[One], _coconut.typing.Type[Unordered], _coconut.typing.Type[Priority], _coconut.typing.Type[Alternative], _coconut.typing.Type[Versioned]], ...]]'  #175 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UserRule]]'  #175 (line in Coconut source)
    else:  #175 (line in Coconut source)
        _coconut_union_variants = ('One', 'Unordered', 'Priority', 'Alternative', 'Versioned')  #175 (line in Coconut source)
_coconut.class_named(_coconut_py_str('UserRule'))(_coconut_union_UserRule)  #175 (line in Coconut source)
class One(_coconut_union_UserRule, _coconut.typing.NamedTuple("One", [("rule", 'T.Any')]), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ('rule',)  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        rule: T.Any  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rule,) = _coconut.data_field_getters(1)  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rule',))  #180 (line in Coconut source)
class Unordered(_coconut_union_UserRule, _coconut.typing.NamedTuple("Unordered", [("rules", 'T.Tuple[UserRule, ...]')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('rules',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        rules: T.Tuple[UserRule, ...]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rules,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rules',))  #181 (line in Coconut source)
class Priority(_coconut_union_UserRule, _coconut.typing.NamedTuple("Priority", [("level", 'float'), ("inside", 'UserRule')]), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('level', 'inside')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        level: float  #182 (line in Coconut source)
        inside: UserRule  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, inside,) = _coconut.data_field_getters(2)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'inside'))  #182 (line in Coconut source)
class Alternative(_coconut_union_UserRule, _coconut.typing.NamedTuple("Alternative", [("inside", 'UserRule')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('inside',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        inside: UserRule  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inside,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inside',))  #183 (line in Coconut source)
class Versioned(_coconut_union_UserRule, _coconut.typing.NamedTuple("Versioned", [("version", 'int'), ("inside", 'UserRule')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('version', 'inside')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        version: int  #184 (line in Coconut source)
        inside: UserRule  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, inside,) = _coconut.data_field_getters(2)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'inside'))  #184 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    UserRule = One | Unordered | Priority | Alternative | Versioned  #175 (line in Coconut source)
else:  #175 (line in Coconut source)
    _coconut_union_UserRule.__union_variants__ = (One, Unordered, Priority, Alternative, Versioned)  #175 (line in Coconut source)
    _coconut_union_UserRule.__union__ = _coconut_union_UserRule  #175 (line in Coconut source)
    UserRule = _coconut_union_UserRule  #175 (line in Coconut source)

class Target(_coconut.typing.NamedTuple("Target", [("name", 'str'), ("documentation", 'Maybe[str]')])):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('name', 'documentation')  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        name: str  #187 (line in Coconut source)
        documentation: Maybe[str]  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, documentation,) = _coconut.data_field_getters(2)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    def __new__(cls, name: str, documentation: Maybe[str]=nothing):  #187 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, documentation))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #187 (line in Coconut source)
        _field_defaults = {"documentation": __new__.__defaults__[0]}  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'documentation'))  #187 (line in Coconut source)


class SRules(_coconut.typing.NamedTuple("SRules", [("actions", 'T.Tuple[Action[T.Any], ...]'), ("builtinRules", 'frozendict[type, BuiltinRule]'), ("userRules", 'frozendict[type, T.Tuple[UserRule, ...]]'), ("targets", 'T.Tuple[Target, ...]'), ("helpSuffix", 'T.Tuple[str, ...]')])):  #190 (line in Coconut source)
    """All of the rules."""  #197 (line in Coconut source)


    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('actions', 'builtinRules', 'userRules', 'targets', 'helpSuffix')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        actions: T.Tuple[Action[T.Any], ...]  #190 (line in Coconut source)
        builtinRules: frozendict[type, BuiltinRule]  #190 (line in Coconut source)
        userRules: frozendict[type, T.Tuple[UserRule, ...]]  #190 (line in Coconut source)
        targets: T.Tuple[Target, ...]  #190 (line in Coconut source)
        helpSuffix: T.Tuple[str, ...]  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actions, builtinRules, userRules, targets, helpSuffix,) = _coconut.data_field_getters(5)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    def __new__(cls,  #190 (line in Coconut source)
        actions: T.Tuple[Action[T.Any], ...]=(),  #191 (line in Coconut source)
        builtinRules: frozendict[type, BuiltinRule]=frozendict(),  #192 (line in Coconut source)
        userRules: frozendict[type, T.Tuple[UserRule, ...]]=frozendict(),  #193 (line in Coconut source)
        targets: T.Tuple[Target, ...]=(),  #194 (line in Coconut source)
        helpSuffix: T.Tuple[str, ...]=()):  #195 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (actions, builtinRules, userRules, targets, helpSuffix))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #190 (line in Coconut source)
        _field_defaults = {"actions": __new__.__defaults__[0], "builtinRules": __new__.__defaults__[1], "userRules": __new__.__defaults__[2], "targets": __new__.__defaults__[3], "helpSuffix": __new__.__defaults__[4]}  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actions', 'builtinRules', 'userRules', 'targets', 'helpSuffix'))  #190 (line in Coconut source)

class RulesEnv(_coconut.typing.NamedTuple("RulesEnv", [("opts", 'ShakeOptions'), ("rules", 'IORef[SRules]')])):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('opts', 'rules')  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        opts: ShakeOptions  #200 (line in Coconut source)
        rules: IORef[SRules]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, rules,) = _coconut.data_field_getters(2)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'rules'))  #200 (line in Coconut source)


#: type Rules a
#: -- defines rules
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #205 (line in Coconut source)
if TYPE_CHECKING:  #205 (line in Coconut source)
    Rules = _coconut.TypeAliasType("Rules", 'ReaderT[RulesEnv, IO, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    Rules = _coconut_type_alias('Rules', 'ReaderT[RulesEnv, IO, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #205 (line in Coconut source)



def _add_builtin(  #208 (line in Coconut source)
    allow: bool,  #209 (line in Coconut source)
    old: frozendict[type, BuiltinRule],  #210 (line in Coconut source)
    new: frozendict[type, BuiltinRule]  #211 (line in Coconut source)
    ) -> frozendict:  #212 (line in Coconut source)
    twice = [] if allow else [tp for tp in new if tp in old]  #213 (line in Coconut source)
    if twice:  #214 (line in Coconut source)
        tp = twice[0]  #215 (line in Coconut source)
        raise errorRuleDefinedMultipleTimes(  #216 (line in Coconut source)
            tp.__name__, [old[tp].location, new[tp].location])  #217 (line in Coconut source)
    return old | new  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_builtin)  #208 (line in Coconut source)


def _joined(opts: ShakeOptions, a: SRules, b: SRules) -> SRules:  #222 (line in Coconut source)
    return SRules(  #222 (line in Coconut source)
        a.actions + b.actions,  #223 (line in Coconut source)
        _add_builtin(  #224 (line in Coconut source)
            opts.shakeAllowRedefineRules, a.builtinRules, b.builtinRules  #225 (line in Coconut source)
        ) if b.builtinRules else a.builtinRules,  #226 (line in Coconut source)
        a.userRules | {  #227 (line in Coconut source)
            tp: a.userRules.get(tp, ()) + rules for tp, rules in b.userRules.items()},  #228 (line in Coconut source)
        a.targets + b.targets,  #230 (line in Coconut source)
        a.helpSuffix + b.helpSuffix)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #222 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def newRules(rules: SRules) -> Rules[Unit]:  #235 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: modifyIORef(env.rules, lambda old: _joined(env.opts, old, rules)))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newRules)  #235 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def modifyRulesScoped(func: _coconut.typing.Callable[[SRules], SRules], rules: Rules[_coconut_typevar_A_3]) -> Rules[_coconut_typevar_A_3]:  #239 (line in Coconut source)
    """rules, with everything that they add changed by func."""  #240 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: (bind)(newIORef(SRules()), (lambda added: (bind)(rules.__local__(lambda e: e._replace(rules=added)).action(env),  #241 (line in Coconut source)
        (lambda x:  #242 (line in Coconut source)
        (seqM)(  #244 (line in Coconut source)
        (bind)(readIORef(added),  #242 (line in Coconut source)
            (lambda new: modifyIORef(env.rules, lambda old: _joined(env.opts, old, func(new))))),  #243 (line in Coconut source)
        pure(x)))))))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyRulesScoped)  #239 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def runRules(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[SRules]:  #248 (line in Coconut source)
    """
    runRules :: ShakeOptions -> Rules () -> IO (SRules [])
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(SRules())  #252 (line in Coconut source)
        , (lambda ref: (seqM)(runReaderT(rules, RulesEnv(opts, ref)), readIORef(ref))))  #253 (line in Coconut source)


#: getShakeOptionsRules :: Rules ShakeOptions
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRules)  #248 (line in Coconut source)


getShakeOptionsRules: Rules[ShakeOptions] = asks(((lambda _coconut_obj: _coconut_obj.opts) if TYPE_CHECKING else _coconut.operator.attrgetter("opts")))  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #258 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def ruleLocation() -> str:  #261 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #261 (line in Coconut source)
        "<unknown>", prettySrcLoc, _called_from("prelude.Development.Shake"))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ruleLocation)  #261 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def addBuiltinRuleEx(  #266 (line in Coconut source)
    tp: type,  #267 (line in Coconut source)
    binary: BinaryOp,  #268 (line in Coconut source)
    lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]],  #269 (line in Coconut source)
    identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]],  #270 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]  #271 (line in Coconut source)
    ) -> Rules[Unit]:  #272 (line in Coconut source)
    """
    addBuiltinRuleEx :: (RuleResult key ~ value, ...) => BuiltinLint key value -> BuiltinIdentity key value -> BuiltinRun key value -> Rules ()
    -- addBuiltinRule, given how to keep keys of type tp
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(addBuiltinRuleAt)(ruleLocation(), tp, binary, lint, identity, run)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuiltinRuleEx)  #266 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def addBuiltinRuleAt(  #280 (line in Coconut source)
    location: str,  #281 (line in Coconut source)
    tp: type,  #282 (line in Coconut source)
    binary: BinaryOp,  #283 (line in Coconut source)
    lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]],  #284 (line in Coconut source)
    identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]],  #285 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]  #286 (line in Coconut source)
    ) -> Rules[Unit]:  #287 (line in Coconut source)
    """addBuiltinRuleEx, for a rule that something else defines."""  #288 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(  #289 (line in Coconut source)
        SRules(  #290 (line in Coconut source)
            builtinRules=frozendict(  #291 (line in Coconut source)
                {tp: BuiltinRule(lint, identity, run, binary, 0, location)})))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuiltinRuleAt)  #280 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def noLint(key: T.Any, value: T.Any) -> IO[Maybe[str]]:  #298 (line in Coconut source)
    """
    noLint :: BuiltinLint key value
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLint)  #298 (line in Coconut source)


def noIdentity(key: T.Any, value: T.Any) -> Maybe[bytes]:  #305 (line in Coconut source)
    """
    noIdentity :: BuiltinIdentity key value
    """  #308 (line in Coconut source)
    return nothing  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noIdentity)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def addUserRule(rule: T.Any) -> Rules[Unit]:  #312 (line in Coconut source)
    """
    addUserRule :: Typeable a => a -> Rules ()
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(userRules=frozendict({type(rule): (One(rule),)})))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUserRule)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _wrapping(wrap: _coconut.typing.Callable[[UserRule], UserRule], rules: SRules) -> SRules:  #319 (line in Coconut source)
    return _coconut_tail_call_of(rules._replace)(  #319 (line in Coconut source)
        userRules=frozendict(  #320 (line in Coconut source)
            {tp: (wrap(Unordered(inside)),) for tp, inside in rules.userRules.items()}))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #319 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def priority(level: float, rules: Rules[_coconut_typevar_A_4]) -> Rules[_coconut_typevar_A_4]:  #326 (line in Coconut source)
    """
    priority :: Double -> Rules a -> Rules a
    -- when more than one rule matches, the ones with the greatest priority
    --  count. It's 1 by default, and 0.5 for patterns that aren't just names.
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut_partial(_wrapping, _coconut_partial(Priority, level)), rules)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(priority)  #326 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def alternatives(rules: Rules[_coconut_typevar_A_5]) -> Rules[_coconut_typevar_A_5]:  #335 (line in Coconut source)
    """
    alternatives :: Rules a -> Rules a
    -- when more than one of rules matches, the first counts
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut_partial(_wrapping, Alternative), rules)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternatives)  #335 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def versioned(version: int, rules: Rules[_coconut_typevar_A_6]) -> Rules[_coconut_typevar_A_6]:  #343 (line in Coconut source)
    """
    versioned :: Int -> Rules a -> Rules a
    -- changing the version is a way to run rules again after changing what
    --  they do
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)((lambda new: _wrapping(_coconut_partial(Versioned, version), new)._replace(builtinRules=frozendict({  #349 (line in Coconut source)
        tp: rule._replace(version=version) for tp, rule in new.builtinRules.items()})))  #350 (line in Coconut source)
        , rules)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versioned)  #343 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def action(act: Action[T.Any]) -> Rules[Unit]:  #354 (line in Coconut source)
    """
    action :: Action a -> Rules ()
    -- something to do in every build
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(actions=(act,)))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(action)  #354 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def withoutActions(rules: Rules[_coconut_typevar_A_7]) -> Rules[_coconut_typevar_A_7]:  #362 (line in Coconut source)
    """
    withoutActions :: Rules a -> Rules a
    -- rules without what they want (or any other action)
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut.operator.methodcaller("_replace", actions=()), rules)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutActions)  #362 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def addTarget(name: str) -> Rules[Unit]:  #370 (line in Coconut source)
    """
    addTarget :: String -> Rules ()
    -- adds a name to the targets that --help lists
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(targets=(Target(name),)))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTarget)  #370 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def withTargetDocs(docs: str, rules: Rules[Unit]) -> Rules[Unit]:  #378 (line in Coconut source)
    """
    withTargetDocs :: String -> Rules () -> Rules ()
    -- says what the targets in rules are, for --help
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(lambda new: new._replace(targets=tuple(  #383 (line in Coconut source)
        (Target(target.name, Just(maybe(docs, ident, target.documentation)))  #384 (line in Coconut source)
        for target in new.targets)))  #385 (line in Coconut source)
        , rules)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTargetDocs)  #378 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def withoutTargets(rules: Rules[_coconut_typevar_A_8]) -> Rules[_coconut_typevar_A_8]:  #389 (line in Coconut source)
    """
    withoutTargets :: Rules a -> Rules a
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut.operator.methodcaller("_replace", targets=()), rules)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutTargets)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def addHelpSuffix(text: str) -> Rules[Unit]:  #396 (line in Coconut source)
    """
    addHelpSuffix :: String -> Rules ()
    -- a line for the end of --help
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(helpSuffix=(text,)))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHelpSuffix)  #396 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def _matches(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], version: int, level: Maybe[float], rule: UserRule) -> T.List[T.Any]:  #404 (line in Coconut source)
# (each match with its priority and its version, and the rule itself)
        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #404 (line in Coconut source)
            if _coconut.isinstance(rule, One) or _coconut.isinstance(rule, Unordered) or _coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative) or _coconut.isinstance(rule, Versioned):  #404 (line in Coconut source)
                pass  #404 (line in Coconut source)
            else:  #404 (line in Coconut source)
                _coconut.match_must_be_total(rule)  #404 (line in Coconut source)
        if _coconut.isinstance(rule, One):  #412 (line in Coconut source)
            _coconut_case_rule_0 = rule.rule  #412 (line in Coconut source)
            return [(fromMaybe(1.0, level), version, _coconut_case_rule_0, x) for x in maybeToList(test(_coconut_case_rule_0))]  #413 (line in Coconut source)
        if _coconut.isinstance(rule, Unordered):  #414 (line in Coconut source)
            rules = rule.rules  #414 (line in Coconut source)
            return [found for rule in rules for found in _matches(test, version, level, rule)]  #415 (line in Coconut source)
        if _coconut.isinstance(rule, Priority):  #416 (line in Coconut source)
            own = rule.level  #416 (line in Coconut source)
            _coconut_case_inside_0 = rule.inside  #416 (line in Coconut source)
            return _matches(  #416 (line in Coconut source)
                test, version, Just(fromMaybe(own, level)), _coconut_case_inside_0)  #417 (line in Coconut source)
        if _coconut.isinstance(rule, Alternative):  #419 (line in Coconut source)
            _coconut_case_inside_1 = rule.inside  #419 (line in Coconut source)
            return _matches(  #419 (line in Coconut source)
                test, version, level, _coconut_case_inside_1)[:1]  #420 (line in Coconut source)
        if _coconut.isinstance(rule, Versioned):  #426 (line in Coconut source)
            _coconut_case_version_0 = rule.version  #427 (line in Coconut source)
            _coconut_case_inside_2 = rule.inside  #427 (line in Coconut source)
            return _matches(test, _coconut_case_version_0, level, _coconut_case_inside_2)  #427 (line in Coconut source)


        raise _coconut.NotImplementedError  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('4 test, version, level, rule', {"test": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "version": 'int', "level": 'Maybe[float]', "rule": 'UserRule', "return": 'T.List[T.Any]'})  #404 (line in Coconut source)
    def _matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #404 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #404 (line in Coconut source)
        while True:  #404 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #404 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
            if not _coconut_match_check_0:  #412 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #412 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #412 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #412 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #412 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3]  #412 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, One):  #412 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is One and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, One, 'One', 1)  #412 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #412 (line in Coconut source)
                            _coconut_match_set_name_rule = _coconut_match_temp_1[0]  #412 (line in Coconut source)
                            if not _coconut_match_kwargs:  #412 (line in Coconut source)
                                _coconut_match_check_0 = True  #412 (line in Coconut source)
                if _coconut_match_check_0:  #412 (line in Coconut source)
                    test = _coconut_match_set_name_test  #412 (line in Coconut source)
                    version = _coconut_match_set_name_version  #412 (line in Coconut source)
                    level = _coconut_match_set_name_level  #412 (line in Coconut source)
                    rule = _coconut_match_set_name_rule  #412 (line in Coconut source)

                    return [(fromMaybe(1.0, level), version, rule, x) for x in maybeToList(test(rule))]  #413 (line in Coconut source)

            if not _coconut_match_check_0:  #414 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #414 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #414 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #414 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3]  #414 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Unordered):  #414 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Unordered and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Unordered, 'Unordered', 1)  #414 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #414 (line in Coconut source)
                            _coconut_match_set_name_rules = _coconut_match_temp_3[0]  #414 (line in Coconut source)
                            if not _coconut_match_kwargs:  #414 (line in Coconut source)
                                _coconut_match_check_0 = True  #414 (line in Coconut source)
                if _coconut_match_check_0:  #414 (line in Coconut source)
                    test = _coconut_match_set_name_test  #414 (line in Coconut source)
                    version = _coconut_match_set_name_version  #414 (line in Coconut source)
                    level = _coconut_match_set_name_level  #414 (line in Coconut source)
                    rules = _coconut_match_set_name_rules  #414 (line in Coconut source)

                    return [found for rule in rules for found in _matches(test, version, level, rule)]  #415 (line in Coconut source)

            if not _coconut_match_check_0:  #416 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #416 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #416 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #416 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #416 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #416 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Priority):  #416 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Priority and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Priority, 'Priority', 2)  #416 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #416 (line in Coconut source)
                            _coconut_match_set_name_own = _coconut_match_temp_5[0]  #416 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_5[1]  #416 (line in Coconut source)
                            if not _coconut_match_kwargs:  #416 (line in Coconut source)
                                _coconut_match_check_0 = True  #416 (line in Coconut source)
                if _coconut_match_check_0:  #416 (line in Coconut source)
                    test = _coconut_match_set_name_test  #416 (line in Coconut source)
                    version = _coconut_match_set_name_version  #416 (line in Coconut source)
                    level = _coconut_match_set_name_level  #416 (line in Coconut source)
                    own = _coconut_match_set_name_own  #416 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #416 (line in Coconut source)

                    try:  #416 (line in Coconut source)
                        _coconut_tre_check_0 = _matches is _coconut_recursive_func_0  #416 (line in Coconut source)
                    except _coconut.NameError:  #416 (line in Coconut source)
                        _coconut_tre_check_0 = False  #416 (line in Coconut source)
                    if _coconut_tre_check_0:  #416 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #416 (line in Coconut source)
                            test, version, Just(fromMaybe(own, level)), inside)  #417 (line in Coconut source)
                        continue  #416 (line in Coconut source)
                    else:  #416 (line in Coconut source)
                        return _coconut_tail_call_of(_matches)(  #416 (line in Coconut source)
                            test, version, Just(fromMaybe(own, level)), inside)  #417 (line in Coconut source)


            if not _coconut_match_check_0:  #419 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #419 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #419 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #419 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3]  #419 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Alternative):  #419 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Alternative and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Alternative, 'Alternative', 1)  #419 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #419 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_7[0]  #419 (line in Coconut source)
                            if not _coconut_match_kwargs:  #419 (line in Coconut source)
                                _coconut_match_check_0 = True  #419 (line in Coconut source)
                if _coconut_match_check_0:  #419 (line in Coconut source)
                    test = _coconut_match_set_name_test  #419 (line in Coconut source)
                    version = _coconut_match_set_name_version  #419 (line in Coconut source)
                    level = _coconut_match_set_name_level  #419 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #419 (line in Coconut source)

                    return _matches(  #419 (line in Coconut source)
                        test, version, level, inside  #420 (line in Coconut source)
                        )[:1]  #421 (line in Coconut source)

            if not _coconut_match_check_0:  #422 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #422 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #422 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #422 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3]  #422 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Versioned):  #422 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Versioned and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Versioned, 'Versioned', 2)  #422 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #422 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_9[0]  #422 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_9[1]  #422 (line in Coconut source)
                            if not _coconut_match_kwargs:  #422 (line in Coconut source)
                                _coconut_match_check_0 = True  #422 (line in Coconut source)
                if _coconut_match_check_0:  #422 (line in Coconut source)
                    test = _coconut_match_set_name_test  #422 (line in Coconut source)
                    level = _coconut_match_set_name_level  #422 (line in Coconut source)
                    version = _coconut_match_set_name_version  #422 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #422 (line in Coconut source)

                    try:  #427 (line in Coconut source)
                        _coconut_tre_check_0 = _matches is _coconut_recursive_func_0  #427 (line in Coconut source)
                    except _coconut.NameError:  #427 (line in Coconut source)
                        _coconut_tre_check_0 = False  #427 (line in Coconut source)
                    if _coconut_tre_check_0:  #427 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(test, version, level, inside)  #422 (line in Coconut source)
                        continue  #422 (line in Coconut source)
                    else:  #427 (line in Coconut source)
                        return _coconut_tail_call_of(_matches)(test, version, level, inside)  #427 (line in Coconut source)




            if _coconut_match_check_0 is False:  #404 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _matches', _coconut_match_args, _coconut_match_kwargs)  #404 (line in Coconut source)
            return None  #404 (line in Coconut source)

    _coconut_recursive_func_0 = _matches  #404 (line in Coconut source)



if TYPE_CHECKING:  #430 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    def _is_versioned(rule: UserRule) -> bool:  #430 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #430 (line in Coconut source)
            if _coconut.isinstance(rule, Versioned) or _coconut.isinstance(rule, Unordered) or _coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative) or _coconut.isinstance(rule, One):  #430 (line in Coconut source)
                pass  #430 (line in Coconut source)
            else:  #430 (line in Coconut source)
                _coconut.match_must_be_total(rule)  #430 (line in Coconut source)
        if _coconut.isinstance(rule, Versioned):  #432 (line in Coconut source)
            version = rule.version  #432 (line in Coconut source)
            _coconut_case_inside_3 = rule.inside  #432 (line in Coconut source)
            return version != 0 or _is_versioned(_coconut_case_inside_3)  #432 (line in Coconut source)
        if _coconut.isinstance(rule, Unordered):  #433 (line in Coconut source)
            rules = rule.rules  #433 (line in Coconut source)
            return any(map(_is_versioned, rules))  #433 (line in Coconut source)
        if (_coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative)):  #434 (line in Coconut source)
            _coconut_case_inside_4 = _coconut_sentinel  #434 (line in Coconut source)
            return _is_versioned(_coconut_case_inside_4)  #434 (line in Coconut source)
        if _coconut.isinstance(rule, One):  #435 (line in Coconut source)
            return False  #435 (line in Coconut source)


        raise _coconut.NotImplementedError  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    @_coconut_match_params('1 rule', {"rule": 'UserRule', "return": 'bool'})  #430 (line in Coconut source)
    def _is_versioned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #430 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #430 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #430 (line in Coconut source)
        while True:  #430 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #430 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #430 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #430 (line in Coconut source)
            if not _coconut_match_check_1:  #432 (line in Coconut source)
                if _coconut_match_args_len == 1:  #432 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #432 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Versioned):  #432 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Versioned and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Versioned, 'Versioned', 2)  #432 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #432 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_11[0]  #432 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_11[1]  #432 (line in Coconut source)
                            if not _coconut_match_kwargs:  #432 (line in Coconut source)
                                _coconut_match_check_1 = True  #432 (line in Coconut source)
                if _coconut_match_check_1:  #432 (line in Coconut source)
                    version = _coconut_match_set_name_version  #432 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #432 (line in Coconut source)

                    if TYPE_CHECKING:  #432 (line in Coconut source)
                        return version != 0 or _is_versioned(inside)  #432 (line in Coconut source)
                    else:  #432 (line in Coconut source)
                        _coconut_tail_operand_0 = version != 0  #432 (line in Coconut source)
                        if _coconut_tail_operand_0:  #432 (line in Coconut source)
                            return _coconut_tail_operand_0  #432 (line in Coconut source)
                        try:  #432 (line in Coconut source)
                            _coconut_tre_check_0 = _is_versioned is _coconut_recursive_func_1  #432 (line in Coconut source)
                        except _coconut.NameError:  #432 (line in Coconut source)
                            _coconut_tre_check_0 = False  #432 (line in Coconut source)
                        if _coconut_tre_check_0:  #432 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(inside)  #432 (line in Coconut source)
                            continue  #432 (line in Coconut source)
                        else:  #432 (line in Coconut source)
                            return _coconut_tail_call_of(_is_versioned)(inside)  #432 (line in Coconut source)


            if not _coconut_match_check_1:  #433 (line in Coconut source)
                if _coconut_match_args_len == 1:  #433 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #433 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Unordered):  #433 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Unordered and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Unordered, 'Unordered', 1)  #433 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #433 (line in Coconut source)
                            _coconut_match_set_name_rules = _coconut_match_temp_13[0]  #433 (line in Coconut source)
                            if not _coconut_match_kwargs:  #433 (line in Coconut source)
                                _coconut_match_check_1 = True  #433 (line in Coconut source)
                if _coconut_match_check_1:  #433 (line in Coconut source)
                    rules = _coconut_match_set_name_rules  #433 (line in Coconut source)

                    return any(map(_is_versioned, rules))  #433 (line in Coconut source)

            if not _coconut_match_check_1:  #434 (line in Coconut source)
                if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #434 (line in Coconut source)
                    if not _coconut_match_kwargs:  #434 (line in Coconut source)
                        _coconut_match_check_1 = True  #434 (line in Coconut source)
                if _coconut_match_check_1:  #434 (line in Coconut source)
                    _coconut_match_check_1 = False  #434 (line in Coconut source)
                    if not _coconut_match_check_1:  #434 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Priority):  #434 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Priority and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, Priority, 'Priority', 2)  #434 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #434 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut_match_temp_15[1]  #434 (line in Coconut source)
                                _coconut_match_check_1 = True  #434 (line in Coconut source)
                        if _coconut_match_check_1:  #434 (line in Coconut source)
                            inside = _coconut_match_set_name_inside  #434 (line in Coconut source)

                    if not _coconut_match_check_1:  #434 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14  #434 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Alternative):  #434 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Alternative and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, Alternative, 'Alternative', 1)  #434 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #434 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut_match_temp_17[0]  #434 (line in Coconut source)
                                _coconut_match_check_1 = True  #434 (line in Coconut source)
                        if _coconut_match_check_1:  #434 (line in Coconut source)
                            inside = _coconut_match_set_name_inside  #434 (line in Coconut source)

                if _coconut_match_check_1:  #434 (line in Coconut source)

                    try:  #434 (line in Coconut source)
                        _coconut_tre_check_0 = _is_versioned is _coconut_recursive_func_1  #434 (line in Coconut source)
                    except _coconut.NameError:  #434 (line in Coconut source)
                        _coconut_tre_check_0 = False  #434 (line in Coconut source)
                    if _coconut_tre_check_0:  #434 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(inside)  #434 (line in Coconut source)
                        continue  #434 (line in Coconut source)
                    else:  #434 (line in Coconut source)
                        return _coconut_tail_call_of(_is_versioned)(inside)  #434 (line in Coconut source)


            if not _coconut_match_check_1:  #435 (line in Coconut source)
                if _coconut_match_args_len == 1:  #435 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #435 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, One):  #435 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is One and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, One, 'One', 1)  #435 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #435 (line in Coconut source)
                            if not _coconut_match_kwargs:  #435 (line in Coconut source)
                                _coconut_match_check_1 = True  #435 (line in Coconut source)
                if _coconut_match_check_1:  #435 (line in Coconut source)

                    return False  #435 (line in Coconut source)



            if _coconut_match_check_1 is False:  #430 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _is_versioned', _coconut_match_args, _coconut_match_kwargs)  #430 (line in Coconut source)
            return None  #430 (line in Coconut source)

    _coconut_recursive_func_1 = _is_versioned  #430 (line in Coconut source)



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #438 (line in Coconut source)
if TYPE_CHECKING:  #438 (line in Coconut source)
    class _coconut_data_fields_UserRules(_coconut.typing.Tuple['T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]', 'bool', 'BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #438 (line in Coconut source)
        __match_args__ = ('matches', 'versioned', 'problem')  #438 (line in Coconut source)
        def __new__(cls, matches: 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]', versioned: 'bool', problem: 'BaseException'):  #438 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #438 (line in Coconut source)
        @_coconut.property  #438 (line in Coconut source)
        def matches(self) -> 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]':  #438 (line in Coconut source)
            raise _coconut.NotImplementedError()  #438 (line in Coconut source)
        @_coconut.property  #438 (line in Coconut source)
        def versioned(self) -> 'bool':  #438 (line in Coconut source)
            raise _coconut.NotImplementedError()  #438 (line in Coconut source)
        @_coconut.property  #438 (line in Coconut source)
        def problem(self) -> 'BaseException':  #438 (line in Coconut source)
            raise _coconut.NotImplementedError()  #438 (line in Coconut source)
else:  #438 (line in Coconut source)
    class _coconut_data_fields_UserRules(_coconut.typing.NamedTuple("UserRules", [("matches", 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]'), ("versioned", 'bool'), ("problem", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #438 (line in Coconut source)
        __slots__ = ()  #438 (line in Coconut source)
class UserRules(_coconut_data_fields_UserRules[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #438 (line in Coconut source)
    """What the rules that match a key give, with their versions, and an exception for if that isn't just one."""  #439 (line in Coconut source)

    __slots__ = ()  #438 (line in Coconut source)
    _coconut_is_data = True  #438 (line in Coconut source)
    __match_args__ = ('matches', 'versioned', 'problem')  #438 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #438 (line in Coconut source)
    def __eq__(self, other):  #438 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #438 (line in Coconut source)
    def __hash__(self):  #438 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #438 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        matches: T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]  #438 (line in Coconut source)
        versioned: bool  #438 (line in Coconut source)
        problem: BaseException  #438 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #438 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #438 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #438 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #438 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #438 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, versioned, problem,) = _coconut.data_field_getters(3)  #438 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #438 (line in Coconut source)

    def isVersion(self, version: int) -> bool:  #441 (line in Coconut source)
        """Whether something that was made by a rule with this version is still right."""  #442 (line in Coconut source)
        return (version == 0 and not (self.versioned and self.matches)) or [version,] == [  #443 (line in Coconut source)
            v for v, _ in self.matches]  #444 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'versioned', 'problem'))  #443 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #448 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def getUserRules(  #448 (line in Coconut source)
    tp: type,  #449 (line in Coconut source)
    key: T.Any,  #450 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #451 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_10]]  #452 (line in Coconut source)
    ) -> Action[UserRules[_coconut_typevar_A_10]]:  #453 (line in Coconut source)
    """
    getUserRuleInternal :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Maybe Ver, [(Int, b)], SomeException)
    -- the rules of type tp with the greatest priority for which test gives
    --  something
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #459 (line in Coconut source)
        (lambda env: pure(  #460 (line in Coconut source)
            _best_rules(env.shared.rules.userRules.get(tp, ()), key, name, test))))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRules)  #448 (line in Coconut source)


def _best_rules(  #466 (line in Coconut source)
    rules: T.Tuple[UserRule, ...],  #467 (line in Coconut source)
    key: T.Any,  #468 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #469 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]  #470 (line in Coconut source)
    ) -> UserRules:  #471 (line in Coconut source)
    _coconut_where_found_0 = _matches(test, 0, nothing, Unordered(rules))  #481 (line in Coconut source)
    _coconut_where_level_0 = max((found_level for found_level, _, _, _ in _coconut_where_found_0), default=1.0)  #482 (line in Coconut source)
    _coconut_where_best_0 = [match_ for match_ in _coconut_where_found_0 if match_[0] == _coconut_where_level_0]  #483 (line in Coconut source)


    return UserRules(  #472 (line in Coconut source)
        [(version, x) for _, version, _, x in _coconut_where_best_0],  #473 (line in Coconut source)
        any(map(_is_versioned, rules)),  #474 (line in Coconut source)
        errorMultipleRulesMatch(  #475 (line in Coconut source)
            type(key).__name__,  #476 (line in Coconut source)
            showKey(key),  #477 (line in Coconut source)
            [Just(name(rule)) for _, _, rule, _ in _coconut_where_best_0]))  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_rules)  #466 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #490 (line in Coconut source)
def getUserRuleList(tp: type, test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_11]]) -> Action[T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_11])]]:  #486 (line in Coconut source)
    """
    getUserRuleList :: Typeable a => (a -> Maybe b) -> Action [(Int, b)]
    -- what the rules of type tp give, with their versions
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.matches) if TYPE_CHECKING else _coconut.operator.attrgetter("matches")), getUserRules(tp, (), (lambda _: ""), test))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleList)  #486 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #494 (line in Coconut source)

@_coconut_tco  #503 (line in Coconut source)
def getUserRuleMaybe(  #494 (line in Coconut source)
    tp: type,  #495 (line in Coconut source)
    key: T.Any,  #496 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #497 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_12]]  #498 (line in Coconut source)
    ) -> Action[Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_A_12])]]:  #499 (line in Coconut source)
    """
    getUserRuleMaybe :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Maybe (Int, b))
    -- the one that matches, if any does; it's an error if more do
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(tp, key, name, test),  #504 (line in Coconut source)
        (lambda rules: _at_most_one(rules.problem, rules.matches)))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleMaybe)  #494 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    def _at_most_one(problem: BaseException, matches: T.List[(_coconut.typing.Tuple[int, T.Any])]) -> Action[Maybe[(_coconut.typing.Tuple[int, T.Any])]]:  #509 (line in Coconut source)

        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 0:  #511 (line in Coconut source)
            return pure(nothing)  #511 (line in Coconut source)
        if _coconut.isinstance(matches, _coconut.abc.Sequence) and _coconut.len(matches) == 1:  #512 (line in Coconut source)
            found = matches[0]  # pyright: ignore[reportGeneralTypeIssues]  #512 (line in Coconut source)
            return pure(Just(found))  #512 (line in Coconut source)
        return throwAction(problem)  #513 (line in Coconut source)


else:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    @_coconut_match_params('2 problem, matches', {"problem": 'BaseException', "matches": 'T.List[(_coconut.typing.Tuple[int, T.Any])]', "return": 'Action[Maybe[(_coconut.typing.Tuple[int, T.Any])]]'})  #509 (line in Coconut source)
    def _at_most_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        if not _coconut_match_check_2:  #511 (line in Coconut source)
            if _coconut_match_args_len == 2:  #511 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #511 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 0):  #511 (line in Coconut source)
                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                        _coconut_match_check_2 = True  #511 (line in Coconut source)
            if _coconut_match_check_2:  #511 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #511 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _at_most_one\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #511 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #511 (line in Coconut source)

        if not _coconut_match_check_2:  #512 (line in Coconut source)
            if _coconut_match_args_len == 2:  #512 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #512 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 1):  #512 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_21[0]  #512 (line in Coconut source)
                    if not _coconut_match_kwargs:  #512 (line in Coconut source)
                        _coconut_match_check_2 = True  #512 (line in Coconut source)
            if _coconut_match_check_2:  #512 (line in Coconut source)
                found = _coconut_match_set_name_found  #512 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #512 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _at_most_one\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #512 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Just(found))  #512 (line in Coconut source)

        if not _coconut_match_check_2:  #513 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("problem" not in _coconut_match_kwargs):  #513 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_args[0]  #513 (line in Coconut source)
                if not _coconut_match_kwargs:  #513 (line in Coconut source)
                    _coconut_match_check_2 = True  #513 (line in Coconut source)
            if _coconut_match_check_2:  #513 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #513 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(problem)  #513 (line in Coconut source)



        if _coconut_match_check_2 is False:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _at_most_one', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #525 (line in Coconut source)
def getUserRuleOne(  #516 (line in Coconut source)
    tp: type,  #517 (line in Coconut source)
    key: T.Any,  #518 (line in Coconut source)
    name: _coconut.typing.Callable[[T.Any], str],  #519 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]]  #520 (line in Coconut source)
    ) -> Action[(_coconut.typing.Tuple[int, _coconut_typevar_A_13])]:  #521 (line in Coconut source)
    """
    getUserRuleOne :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Int, b)
    -- the one that matches; it's an error if none or more do
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(tp, key, name, test),  #526 (line in Coconut source)
        (lambda rules: pure(rules.matches[0]) if len(rules.matches) == 1 else throwAction(  #527 (line in Coconut source)
            rules.problem)))  #528 (line in Coconut source)


# The environment of an action:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleOne)  #516 (line in Coconut source)


class Local(_coconut.typing.NamedTuple("Local", [("depends", 'T.Any'), ("discount", 'float'), ("traces", 'T.Tuple[Trace, ...]'), ("allows", 'T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]'), ("reads", 'T.Tuple[T.Any, ...]'), ("writes", 'T.Tuple[T.Any, ...]'), ("produces", 'T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]'), ("history", 'bool')])):  #536 (line in Coconut source)
    """What an action has done."""  #551 (line in Coconut source)


    __slots__ = ()  #536 (line in Coconut source)
    _coconut_is_data = True  #536 (line in Coconut source)
    __match_args__ = ('depends', 'discount', 'traces', 'allows', 'reads', 'writes', 'produces', 'history')  #536 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #536 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #536 (line in Coconut source)
    def __eq__(self, other):  #536 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #536 (line in Coconut source)
    def __hash__(self):  #536 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #536 (line in Coconut source)
    if not TYPE_CHECKING:  #536 (line in Coconut source)
        depends: T.Any  #536 (line in Coconut source)
        discount: float  #536 (line in Coconut source)
        traces: T.Tuple[Trace, ...]  #536 (line in Coconut source)
        allows: T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]  #536 (line in Coconut source)
        reads: T.Tuple[T.Any, ...]  #536 (line in Coconut source)
        writes: T.Tuple[T.Any, ...]  #536 (line in Coconut source)
        produces: T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]  #536 (line in Coconut source)
        history: bool  #536 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #536 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #536 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #536 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #536 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #536 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (depends, discount, traces, allows, reads, writes, produces, history,) = _coconut.data_field_getters(8)  #536 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #536 (line in Coconut source)
    def __new__(cls,  #536 (line in Coconut source)
        depends: T.Any=(),  #538 (line in Coconut source)
        discount: float=0.0,  #540 (line in Coconut source)
        traces: T.Tuple[Trace, ...]=(),  #541 (line in Coconut source)
        allows: T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]=(),  #543 (line in Coconut source)
        reads: T.Tuple[T.Any, ...]=(),  #544 (line in Coconut source)
        writes: T.Tuple[T.Any, ...]=(),  #545 (line in Coconut source)
        produces: T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]=(),  #547 (line in Coconut source)
        history: bool=True):  #549 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (depends, discount, traces, allows, reads, writes, produces, history))  #536 (line in Coconut source)
    if not TYPE_CHECKING:  #536 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #536 (line in Coconut source)
        _field_defaults = {"depends": __new__.__defaults__[0], "discount": __new__.__defaults__[1], "traces": __new__.__defaults__[2], "allows": __new__.__defaults__[3], "reads": __new__.__defaults__[4], "writes": __new__.__defaults__[5], "produces": __new__.__defaults__[6], "history": __new__.__defaults__[7]}  #536 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('depends', 'discount', 'traces', 'allows', 'reads', 'writes', 'produces', 'history'))  #536 (line in Coconut source)

class Stack(_coconut.typing.NamedTuple("Stack", [("entry", 'Entry'), ("parent", '_coconut.typing.Optional[Stack]')])):  #554 (line in Coconut source)
    """What's being built, and what for."""  #555 (line in Coconut source)


    __slots__ = ()  #554 (line in Coconut source)
    _coconut_is_data = True  #554 (line in Coconut source)
    __match_args__ = ('entry', 'parent')  #554 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #554 (line in Coconut source)
    def __eq__(self, other):  #554 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #554 (line in Coconut source)
    def __hash__(self):  #554 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #554 (line in Coconut source)
    if not TYPE_CHECKING:  #554 (line in Coconut source)
        entry: Entry  #554 (line in Coconut source)
        parent: _coconut.typing.Optional[Stack]  #554 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #554 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #554 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #554 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #554 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #554 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entry, parent,) = _coconut.data_field_getters(2)  #554 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #554 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entry', 'parent'))  #554 (line in Coconut source)

class Database(_coconut.typing.NamedTuple("Database", [("entries", 'T.Dict[T.Any, Entry]'), ("numbers", 'T.Iterator[int]'), ("kinds", 'T.Dict[type, int]'), ("storage", 'Storage')])):  #558 (line in Coconut source)
    """Every key that was ever needed."""  #564 (line in Coconut source)


    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ('entries', 'numbers', 'kinds', 'storage')  #558 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        entries: T.Dict[T.Any, Entry]  #558 (line in Coconut source)
        numbers: T.Iterator[int]  #558 (line in Coconut source)
        kinds: T.Dict[type, int]  #558 (line in Coconut source)
        storage: Storage  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, numbers, kinds, storage,) = _coconut.data_field_getters(4)  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'numbers', 'kinds', 'storage'))  #558 (line in Coconut source)

class Global(_coconut.typing.NamedTuple("Global", [("opts", 'ShakeOptions'), ("database", 'Database'), ("pool", 'Pool'), ("rules", 'SRules'), ("output", '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]'), ("diagnostic", '_coconut.typing.Callable[[_coconut.typing.Callable[[], str]], IO[Unit]]'), ("time", '_coconut.typing.Callable[[], float]'), ("finished", '_coconut.typing.Callable[[T.Any], Action[Unit]]'), ("after", 'IORef[T.Tuple[IO[T.Any], ...]]'), ("absent", 'IORef[T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]]'), ("cleanup", 'InternalState'), ("progress", 'IO[T.Any]'), ("step", 'int'), ("oneShot", 'bool')])):  #567 (line in Coconut source)
    """What all of the actions in a build share."""  #587 (line in Coconut source)


    __slots__ = ()  #567 (line in Coconut source)
    _coconut_is_data = True  #567 (line in Coconut source)
    __match_args__ = ('opts', 'database', 'pool', 'rules', 'output', 'diagnostic', 'time', 'finished', 'after', 'absent', 'cleanup', 'progress', 'step', 'oneShot')  #567 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #567 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #567 (line in Coconut source)
    def __eq__(self, other):  #567 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #567 (line in Coconut source)
    def __hash__(self):  #567 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #567 (line in Coconut source)
    if not TYPE_CHECKING:  #567 (line in Coconut source)
        opts: ShakeOptions  #567 (line in Coconut source)
        database: Database  #567 (line in Coconut source)
        pool: Pool  #567 (line in Coconut source)
        rules: SRules  #567 (line in Coconut source)
        output: _coconut.typing.Callable[[Verbosity, str], IO[Unit]]  #567 (line in Coconut source)
        diagnostic: _coconut.typing.Callable[[_coconut.typing.Callable[[], str]], IO[Unit]]  #567 (line in Coconut source)
        time: _coconut.typing.Callable[[], float]  #567 (line in Coconut source)
        finished: _coconut.typing.Callable[[T.Any], Action[Unit]]  #567 (line in Coconut source)
        after: IORef[T.Tuple[IO[T.Any], ...]]  #567 (line in Coconut source)
        absent: IORef[T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]]  #567 (line in Coconut source)
        cleanup: InternalState  #567 (line in Coconut source)
        progress: IO[T.Any]  #567 (line in Coconut source)
        step: int  #567 (line in Coconut source)
        oneShot: bool  #567 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #567 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #567 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #567 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #567 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #567 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, database, pool, rules, output, diagnostic, time, finished, after, absent, cleanup, progress, step, oneShot,) = _coconut.data_field_getters(14)  #567 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #567 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'database', 'pool', 'rules', 'output', 'diagnostic', 'time', 'finished', 'after', 'absent', 'cleanup', 'progress', 'step', 'oneShot'))  #567 (line in Coconut source)

class Env(_coconut.typing.NamedTuple("Env", [("shared", 'Global'), ("stack", '_coconut.typing.Optional[Stack]'), ("version", 'int'), ("verbosity", 'Verbosity'), ("blocked", 'Maybe[str]'), ("local", 'IORef[Local]')])):  #590 (line in Coconut source)
    """The environment of an action."""  #600 (line in Coconut source)


#: getEnv :: Action Env
    __slots__ = ()  #590 (line in Coconut source)
    _coconut_is_data = True  #590 (line in Coconut source)
    __match_args__ = ('shared', 'stack', 'version', 'verbosity', 'blocked', 'local')  #590 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #590 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #590 (line in Coconut source)
    def __eq__(self, other):  #590 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #590 (line in Coconut source)
    def __hash__(self):  #590 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #590 (line in Coconut source)
    if not TYPE_CHECKING:  #590 (line in Coconut source)
        shared: Global  #590 (line in Coconut source)
        stack: _coconut.typing.Optional[Stack]  #590 (line in Coconut source)
        version: int  #590 (line in Coconut source)
        verbosity: Verbosity  #590 (line in Coconut source)
        blocked: Maybe[str]  #590 (line in Coconut source)
        local: IORef[Local]  #590 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #590 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #590 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #590 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #590 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #590 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shared, stack, version, verbosity, blocked, local,) = _coconut.data_field_getters(6)  #590 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #590 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shared', 'stack', 'version', 'verbosity', 'blocked', 'local'))  #590 (line in Coconut source)

getEnv: Action[Env] = withEnv(pure)  #604 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #604 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #607 (line in Coconut source)

@_coconut_tco  #607 (line in Coconut source)
def getLocal(func: _coconut.typing.Callable[[Local], _coconut_typevar_A_14]) -> Action[_coconut_typevar_A_14]:  #607 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(  #607 (line in Coconut source)
        lambda env: (fmap)(func, readIORef(env.local)))  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLocal)  #607 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def modifyLocal(func: _coconut.typing.Callable[[Local], Local]) -> Action[Unit]:  #612 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(  #612 (line in Coconut source)
        lambda env: modifyIORef(env.local, func))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyLocal)  #612 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def addDiscount(seconds: float) -> Action[Unit]:  #617 (line in Coconut source)
    return _coconut_tail_call_of(modifyLocal)(lambda local: local._replace(discount=local.discount + seconds))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDiscount)  #617 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def newLocal(env: Env) -> Env:  #621 (line in Coconut source)
# (every action has its own, so nothing else can see it being made)
    return _coconut_tail_call_of(env._replace)(local=unsafePerformIO(newIORef(Local())))  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLocal)  #621 (line in Coconut source)


@_coconut_tco  #626 (line in Coconut source)
def mergeLocals(root: Local, others: _coconut.typing.Sequence[Local]) -> Local:  #626 (line in Coconut source)
    """root, after what others did, all at the same time."""  #627 (line in Coconut source)
# (the first things that each of them needed were needed together, and so on)
    _coconut_where_groups_0 = (map)(  #639 (line in Coconut source)
        _coconut_base_compose(flatten, (tuple, 0, False)),  #640 (line in Coconut source)
        zip_longest(*map(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends")), (_in_order, 0, False)), others), fillvalue=()))  #639 (line in Coconut source)


    return _coconut_tail_call_of(root._replace)(  #628 (line in Coconut source)
        depends=reduce(lambda rest, group: (group, rest), _coconut_where_groups_0, root.depends),  #629 (line in Coconut source)
        discount=root.discount + sum(map(((lambda _coconut_obj: _coconut_obj.discount) if TYPE_CHECKING else _coconut.operator.attrgetter("discount")), others)),  #630 (line in Coconut source)
        traces=root.traces + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.traces) if TYPE_CHECKING else _coconut.operator.attrgetter("traces")), others))),  #631 (line in Coconut source)
        allows=root.allows + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.allows) if TYPE_CHECKING else _coconut.operator.attrgetter("allows")), others))),  #632 (line in Coconut source)
        reads=root.reads + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.reads) if TYPE_CHECKING else _coconut.operator.attrgetter("reads")), others))),  #633 (line in Coconut source)
        writes=root.writes + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.writes) if TYPE_CHECKING else _coconut.operator.attrgetter("writes")), others))),  #634 (line in Coconut source)
        produces=root.produces + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.produces) if TYPE_CHECKING else _coconut.operator.attrgetter("produces")), others))),  #635 (line in Coconut source)
        history=root.history and all(map(((lambda _coconut_obj: _coconut_obj.history) if TYPE_CHECKING else _coconut.operator.attrgetter("history")), others)))  #636 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeLocals)  #626 (line in Coconut source)


def flattenDepends(depends: T.Any) -> T.Tuple[T.Tuple[Entry, ...], ...]:  #644 (line in Coconut source)
    """The groups in order, without anything that was in an earlier one."""  #645 (line in Coconut source)
    return tuple((group for group in map(_coconut_partial(_unseen, set()), _in_order(depends)) if group))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenDepends)  #644 (line in Coconut source)


def _in_order(depends: T.Any) -> T.List[T.Tuple[Entry, ...]]:  #649 (line in Coconut source)
    return (  #650 (line in Coconut source)
        ((list)(  #652 (line in Coconut source)
        unfold((lambda rest: (rest[0], rest[1]) if rest else None), depends)))[_coconut.slice(None, None,  #651 (line in Coconut source)
        -1)])  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #649 (line in Coconut source)


def _unseen(seen: T.Set[Entry], group: T.Tuple[Entry, ...]) -> T.Tuple[Entry, ...]:  #657 (line in Coconut source)
    return tuple((entry for entry in group if entry not in seen and seen.add(entry) is None))  #658 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unseen)  #657 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def showKey(key: T.Any) -> str:  #664 (line in Coconut source)
    return _coconut_tail_call_of(show)(key)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showKey)  #664 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def _above(stack: _coconut.typing.Optional[Stack]) -> _coconut.typing.Iterable[Entry]:  #667 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(  #667 (line in Coconut source)
        (lambda s: (s.entry, s.parent) if s is not None else None), stack)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_above)  #667 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def topKey(env: Env) -> Maybe[T.Any]:  #672 (line in Coconut source)
    """The key that's being built, unless it's an action of the rules themselves."""  #673 (line in Coconut source)
    if env.stack is None:  #674 (line in Coconut source)
        return nothing  #674 (line in Coconut source)
    return _coconut_tail_call_of(Just)(env.stack.entry.key)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topKey)  #672 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def exceptionStack(stack: _coconut.typing.Optional[Stack], exc: BaseException) -> ShakeException:  #677 (line in Coconut source)
    """
    exceptionStack :: Stack -> SomeException -> ShakeException
    """  #680 (line in Coconut source)
    _coconut_where_keys_0 = [showKey(entry.key) for entry in _above(stack)][::-1]  #688 (line in Coconut source)


# Building. Whatever first needs a key builds it, on the pool's thread that it's
#  on, and anything else that needs it then goes on when it's done:


    if (isinstance)(exc, ShakeException):  #681 (line in Coconut source)
        return exc  #681 (line in Coconut source)
    return _coconut_tail_call_of(ShakeException)(  #681 (line in Coconut source)
        _coconut_where_keys_0[-1] if _coconut_where_keys_0 else "<unknown>",  #682 (line in Coconut source)
        [f"* Depends on: {key}" for key in _coconut_where_keys_0] + (  #683 (line in Coconut source)
            ["* Raised the exception:",] if _coconut_where_keys_0 else []),  #684 (line in Coconut source)
        exc)  #686 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionStack)  #677 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def entryOf(database: Database, key: T.Any) -> Entry:  #695 (line in Coconut source)
# (if two threads get here at once, setdefault gives both of them the same one)
    if TYPE_CHECKING:  #697 (line in Coconut source)
        return database.entries.get(key) or database.entries.setdefault(  #697 (line in Coconut source)
            key, Entry(next(database.numbers), key, unsafePerformIO(newIORef(Missing()))))  #698 (line in Coconut source)
    else:  #697 (line in Coconut source)
        _coconut_tail_operand_1 = database.entries.get(key)  #697 (line in Coconut source)
        if _coconut_tail_operand_1:  #697 (line in Coconut source)
            return _coconut_tail_operand_1  #697 (line in Coconut source)
        return _coconut_tail_call_of(database.entries.setdefault)(  #697 (line in Coconut source)
            key, Entry(next(database.numbers), key, unsafePerformIO(newIORef(Missing()))))  #698 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryOf)  #695 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def statusOf(entry: Entry) -> Status:  #702 (line in Coconut source)
    return _coconut_tail_call_of(unsafePerformIO)(readIORef(entry.status))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusOf)  #702 (line in Coconut source)


if TYPE_CHECKING:  #705 (line in Coconut source)
    def _claim(status: Status) -> (_coconut.typing.Tuple[Status, Status]):  #705 (line in Coconut source)
# (anything that's waiting for the result adds itself with _wait)
        if _coconut.isinstance(status, Loaded):  #708 (line in Coconut source)
            old = status.old  #708 (line in Coconut source)
            _coconut_case_s_0 = status  #708 (line in Coconut source)
            return (Running((), old), _coconut_case_s_0)  #708 (line in Coconut source)
        if _coconut.isinstance(status, Missing):  #709 (line in Coconut source)
            _coconut_case_s_1 = status  #709 (line in Coconut source)
            return (Running((), None), _coconut_case_s_1)  #709 (line in Coconut source)
        _coconut_case_s_2 = status  #710 (line in Coconut source)
        return (_coconut_case_s_2, _coconut_case_s_2)  #710 (line in Coconut source)


else:  #705 (line in Coconut source)
    @_coconut_match_params('1 status', {"status": 'Status', "return": '(_coconut.typing.Tuple[Status, Status])'})  #705 (line in Coconut source)
    def _claim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #705 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #705 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #705 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #705 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #705 (line in Coconut source)
        if not _coconut_match_check_3:  #708 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #708 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #708 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Loaded):  #708 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_22  #708 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Loaded and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Loaded, 'Loaded', 1)  #708 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #708 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_23[0]  #708 (line in Coconut source)
                        if not _coconut_match_kwargs:  #708 (line in Coconut source)
                            _coconut_match_check_3 = True  #708 (line in Coconut source)
            if _coconut_match_check_3:  #708 (line in Coconut source)
                s = _coconut_match_set_name_s  #708 (line in Coconut source)
                old = _coconut_match_set_name_old  #708 (line in Coconut source)

                return (Running((), old), s)  #708 (line in Coconut source)

        if not _coconut_match_check_3:  #709 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #709 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #709 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #709 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Missing):  #709 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_24  #709 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Missing and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Missing, 'Missing', 0)  #709 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #709 (line in Coconut source)
                        if not _coconut_match_kwargs:  #709 (line in Coconut source)
                            _coconut_match_check_3 = True  #709 (line in Coconut source)
            if _coconut_match_check_3:  #709 (line in Coconut source)
                s = _coconut_match_set_name_s  #709 (line in Coconut source)

                return (Running((), None), s)  #709 (line in Coconut source)

        if not _coconut_match_check_3:  #710 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #710 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #710 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #710 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_26  #710 (line in Coconut source)
                if not _coconut_match_kwargs:  #710 (line in Coconut source)
                    _coconut_match_check_3 = True  #710 (line in Coconut source)
            if _coconut_match_check_3:  #710 (line in Coconut source)
                s = _coconut_match_set_name_s  #710 (line in Coconut source)

                return (s, s)  #710 (line in Coconut source)



        if _coconut_match_check_3 is False:  #705 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _claim', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)




@_coconut_tco  #713 (line in Coconut source)
def _demand(entry: Entry) -> Action[Either[BaseException, Result]]:  #713 (line in Coconut source)
    """The result of entry's key, which this builds or checks if nothing has yet."""  #714 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda _: atomicModifyIORef(entry.status, _claim)), _coconut_partial(_claimed, entry))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_demand)  #713 (line in Coconut source)


if TYPE_CHECKING:  #718 (line in Coconut source)
    @_coconut_tco  #718 (line in Coconut source)
    def _claimed(entry: Entry, before: Status) -> Action[Either[BaseException, Result]]:  #718 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #718 (line in Coconut source)
            if _coconut.isinstance(before, Ready) or _coconut.isinstance(before, Failed) or _coconut.isinstance(before, Loaded) or _coconut.isinstance(before, Missing) or _coconut.isinstance(before, Running):  #718 (line in Coconut source)
                pass  #718 (line in Coconut source)
            else:  #718 (line in Coconut source)
                _coconut.match_must_be_total(before)  #718 (line in Coconut source)
        if _coconut.isinstance(before, Ready):  #720 (line in Coconut source)
            result = before.result  #720 (line in Coconut source)
            return pure(Right(result))  #720 (line in Coconut source)
        if _coconut.isinstance(before, Failed):  #721 (line in Coconut source)
            exc = before.error  #721 (line in Coconut source)
            return pure(Left(exc))  #721 (line in Coconut source)
        if _coconut.isinstance(before, Loaded):  #722 (line in Coconut source)
            old = before.old  #722 (line in Coconut source)
            return _build(entry, old)  #722 (line in Coconut source)
        if _coconut.isinstance(before, Missing):  #723 (line in Coconut source)
            return _build(entry, None)  #723 (line in Coconut source)
        if _coconut.isinstance(before, Running):  #724 (line in Coconut source)
            return (bind)(getEnv, (lambda env:  #724 (line in Coconut source)
                pure(Left(_recursion(env, entry)))  #725 (line in Coconut source)
                if any((above is entry for above in _above(env.stack)))  #726 (line in Coconut source)
                else capture(_coconut_partial(_wait, entry))))  #727 (line in Coconut source)


        raise _coconut.NotImplementedError  #718 (line in Coconut source)
else:  #718 (line in Coconut source)
    @_coconut_tco  #718 (line in Coconut source)
    @_coconut_match_params('2 entry, before', {"entry": 'Entry', "before": 'Status', "return": 'Action[Either[BaseException, Result]]'})  #718 (line in Coconut source)
    def _claimed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #718 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #718 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #718 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #718 (line in Coconut source)
        if not _coconut_match_check_4:  #720 (line in Coconut source)
            if _coconut_match_args_len == 2:  #720 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #720 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Ready):  #720 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Ready and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Ready, 'Ready', 1)  #720 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #720 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_28[0]  #720 (line in Coconut source)
                        if not _coconut_match_kwargs:  #720 (line in Coconut source)
                            _coconut_match_check_4 = True  #720 (line in Coconut source)
            if _coconut_match_check_4:  #720 (line in Coconut source)
                result = _coconut_match_set_name_result  #720 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #720 (line in Coconut source)

        if not _coconut_match_check_4:  #721 (line in Coconut source)
            if _coconut_match_args_len == 2:  #721 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #721 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Failed):  #721 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Failed and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Failed, 'Failed', 2)  #721 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #721 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_30[0]  #721 (line in Coconut source)
                        if not _coconut_match_kwargs:  #721 (line in Coconut source)
                            _coconut_match_check_4 = True  #721 (line in Coconut source)
            if _coconut_match_check_4:  #721 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #721 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Left(exc))  #721 (line in Coconut source)

        if not _coconut_match_check_4:  #722 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #722 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #722 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #722 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Loaded):  #722 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Loaded and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Loaded, 'Loaded', 1)  #722 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #722 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_32[0]  #722 (line in Coconut source)
                        if not _coconut_match_kwargs:  #722 (line in Coconut source)
                            _coconut_match_check_4 = True  #722 (line in Coconut source)
            if _coconut_match_check_4:  #722 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #722 (line in Coconut source)
                old = _coconut_match_set_name_old  #722 (line in Coconut source)

                return _coconut_tail_call_of(_build)(entry, old)  #722 (line in Coconut source)

        if not _coconut_match_check_4:  #723 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #723 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #723 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Missing):  #723 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Missing and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, Missing, 'Missing', 0)  #723 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_4 = True  #723 (line in Coconut source)
            if _coconut_match_check_4:  #723 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #723 (line in Coconut source)

                return _coconut_tail_call_of(_build)(entry, None)  #723 (line in Coconut source)

        if not _coconut_match_check_4:  #724 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #724 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #724 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #724 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Running):  #724 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Running and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, Running, 'Running', 2)  #724 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_4 = True  #724 (line in Coconut source)
            if _coconut_match_check_4:  #724 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #724 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env:  #724 (line in Coconut source)
                    pure(Left(_recursion(env, entry)))  #725 (line in Coconut source)
                    if any((above is entry for above in _above(env.stack)))  #726 (line in Coconut source)
                    else capture(_coconut_partial(_wait, entry))))  #727 (line in Coconut source)



        if _coconut_match_check_4 is False:  #718 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _claimed', _coconut_match_args, _coconut_match_kwargs)  #718 (line in Coconut source)




@_coconut_tco  #731 (line in Coconut source)
def _recursion(env: Env, entry: Entry) -> BaseException:  #731 (line in Coconut source)
    return _coconut_tail_call_of(exceptionStack)(  #732 (line in Coconut source)
        Stack(entry, env.stack),  #733 (line in Coconut source)
        errorRuleRecursion(type(entry.key).__name__, showKey(entry.key)))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recursion)  #731 (line in Coconut source)


@_coconut_tco  #738 (line in Coconut source)
def _wait(  #738 (line in Coconut source)
    entry: Entry,  #739 (line in Coconut source)
    env: Env,  #740 (line in Coconut source)
    resume: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]  #741 (line in Coconut source)
    ) -> IO[Unit]:  #742 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomicModifyIORef(entry.status, _coconut_lambda_partial(_waiting,  #743 (line in Coconut source)
        lambda result: addPool(  #744 (line in Coconut source)
            PoolResume if result else PoolException,  #745 (line in Coconut source)
            env.shared.pool,  #746 (line in Coconut source)
            resume(Right(result))))),  #747 (line in Coconut source)
        ident)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #738 (line in Coconut source)


if TYPE_CHECKING:  #752 (line in Coconut source)
    @_coconut_tco  #752 (line in Coconut source)
    def _waiting(go_on: _coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], status: Status) -> (_coconut.typing.Tuple[Status, IO[Unit]]):  #752 (line in Coconut source)

        if _coconut.isinstance(status, Running):  #757 (line in Coconut source)
            waiting = status.waiting  #757 (line in Coconut source)
            before = status.before  #757 (line in Coconut source)
            return (Running((*waiting, go_on), before), pure(()))  #758 (line in Coconut source)
# (it has been finished since)
        if _coconut.isinstance(status, Ready):  #761 (line in Coconut source)
            result = status.result  #761 (line in Coconut source)
            _coconut_case_s_3 = status  #761 (line in Coconut source)
            return (_coconut_case_s_3, go_on(Right(result)))  #761 (line in Coconut source)
        if _coconut.isinstance(status, Failed):  #762 (line in Coconut source)
            exc = status.error  #762 (line in Coconut source)
            _coconut_case_s_4 = status  #762 (line in Coconut source)
            return (_coconut_case_s_4, go_on(Left(exc)))  #762 (line in Coconut source)
        _coconut_case_s_5 = status  #763 (line in Coconut source)
        return error(  #763 (line in Coconut source)
            f"Internal error: waiting for something that nothing is building ({_coconut_case_s_5})")  #764 (line in Coconut source)


else:  #752 (line in Coconut source)
    @_coconut_tco  #752 (line in Coconut source)
    @_coconut_match_params('2 go_on, status', {"go_on": '_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]]', "status": 'Status', "return": '(_coconut.typing.Tuple[Status, IO[Unit]])'})  #752 (line in Coconut source)
    def _waiting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #752 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #752 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #752 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #752 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #752 (line in Coconut source)
        if not _coconut_match_check_5:  #757 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("go_on" not in _coconut_match_kwargs):  #757 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_args[0]  #757 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #757 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Running):  #757 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Running and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Running, 'Running', 2)  #757 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #757 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_38[0]  #757 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_38[1]  #757 (line in Coconut source)
                        if not _coconut_match_kwargs:  #757 (line in Coconut source)
                            _coconut_match_check_5 = True  #757 (line in Coconut source)
            if _coconut_match_check_5:  #757 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #757 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #757 (line in Coconut source)
                before = _coconut_match_set_name_before  #757 (line in Coconut source)

                return (Running((*waiting, go_on), before), pure(()))  #758 (line in Coconut source)


        if not _coconut_match_check_5:  #761 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #761 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #761 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #761 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #761 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Ready):  #761 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_39  #761 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_40  #761 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Ready and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Ready, 'Ready', 1)  #761 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #761 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_41[0]  #761 (line in Coconut source)
                        if not _coconut_match_kwargs:  #761 (line in Coconut source)
                            _coconut_match_check_5 = True  #761 (line in Coconut source)
            if _coconut_match_check_5:  #761 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #761 (line in Coconut source)
                s = _coconut_match_set_name_s  #761 (line in Coconut source)
                result = _coconut_match_set_name_result  #761 (line in Coconut source)

                return (s, go_on(Right(result)))  #761 (line in Coconut source)

        if not _coconut_match_check_5:  #762 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #762 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #762 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #762 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #762 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Failed):  #762 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_42  #762 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_43  #762 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Failed and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Failed, 'Failed', 2)  #762 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #762 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_44[0]  #762 (line in Coconut source)
                        if not _coconut_match_kwargs:  #762 (line in Coconut source)
                            _coconut_match_check_5 = True  #762 (line in Coconut source)
            if _coconut_match_check_5:  #762 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #762 (line in Coconut source)
                s = _coconut_match_set_name_s  #762 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #762 (line in Coconut source)

                return (s, go_on(Left(exc)))  #762 (line in Coconut source)

        if not _coconut_match_check_5:  #763 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #763 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #763 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #763 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_45  #763 (line in Coconut source)
                if not _coconut_match_kwargs:  #763 (line in Coconut source)
                    _coconut_match_check_5 = True  #763 (line in Coconut source)
            if _coconut_match_check_5:  #763 (line in Coconut source)
                s = _coconut_match_set_name_s  #763 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #763 (line in Coconut source)
                    f"Internal error: waiting for something that nothing is building ({s})")  #764 (line in Coconut source)



        if _coconut_match_check_5 is False:  #752 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _waiting', _coconut_match_args, _coconut_match_kwargs)  #752 (line in Coconut source)




@_coconut_tco  #768 (line in Coconut source)
def _build(entry: Entry, old: _coconut.typing.Optional[Result]) -> Action[Either[BaseException, Result]]:  #768 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryAction(within(  #769 (line in Coconut source)
        (lambda env: newLocal(env)._replace(  #770 (line in Coconut source)
            stack=Stack(entry, env.stack),  #771 (line in Coconut source)
            verbosity=env.shared.opts.shakeVerbosity,  #772 (line in Coconut source)
            blocked=nothing)),  #773 (line in Coconut source)
        (bind)(_mode(old), _coconut_partial(_run_rule, entry, old)))),  #775 (line in Coconut source)
        (lambda outcome: withEnv(_coconut_partial(_finish, entry, old, outcome))))  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #768 (line in Coconut source)


@_coconut_tco  #779 (line in Coconut source)
def shakeException(  #779 (line in Coconut source)
    shared: Global,  #780 (line in Coconut source)
    stack: _coconut.typing.Optional[Stack],  #781 (line in Coconut source)
    exc: BaseException  #782 (line in Coconut source)
    ) -> IO[ShakeException]:  #783 (line in Coconut source)
    """
    shakeException :: Global -> Stack -> SomeException -> IO ShakeException
    -- says what went wrong now if the build goes on
    """  #787 (line in Coconut source)
    _coconut_where_wrapped_0 = exceptionStack(stack, exc)  #794 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda _: _coconut_where_wrapped_0, (  #788 (line in Coconut source)
        shared.output(Error(), f"{_coconut_where_wrapped_0}\nContinuing due to staunch mode")  #789 (line in Coconut source)
        if shared.opts.shakeStaunch and shared.opts.shakeVerbosity >= Error() and _coconut_where_wrapped_0 is not exc else pure(())))  #790 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeException)  #779 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def _finish(  #797 (line in Coconut source)
    entry: Entry,  #798 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #799 (line in Coconut source)
    outcome: Either[BaseException, Result],  #800 (line in Coconut source)
    env: Env  #801 (line in Coconut source)
    ) -> IO[Either]:  #802 (line in Coconut source)
    return _coconut_tail_call_of((bind))(either((lambda exc: (fmap)(Left, shakeException(env.shared, Stack(entry, env.stack), exc))), _coconut_base_compose(Right, (pure, 0, False)), outcome)  #803 (line in Coconut source)
        , (lambda result: (seqM)(env.shared.diagnostic(lambda: _described_result(env.shared, entry, result)), _settle(  #804 (line in Coconut source)
            entry,  #805 (line in Coconut source)
            result,  #806 (line in Coconut source)
            either(_coconut_complex_partial(Failed, {1: None if env.shared.oneShot else old}, 2, ()), Ready, result)))))  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #797 (line in Coconut source)


@_coconut_tco  #812 (line in Coconut source)
def _settle(  #812 (line in Coconut source)
    entry: Entry,  #813 (line in Coconut source)
    result: Either[BaseException, Result],  #814 (line in Coconut source)
    done: Status  #815 (line in Coconut source)
    ) -> IO[Either]:  #816 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(atomicModifyIORef(entry.status, lambda status: (done, T.cast(T.Any, status).waiting)),  #817 (line in Coconut source)
        (lambda waiting: mapM_((lambda go_on: go_on(result)), waiting))),  #818 (line in Coconut source)
        pure(result))  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settle)  #812 (line in Coconut source)


if TYPE_CHECKING:  #822 (line in Coconut source)
    def _described_result(shared: Global, entry: Entry, result: Either[BaseException, Result]) -> str:  #822 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #822 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #822 (line in Coconut source)
                pass  #822 (line in Coconut source)
            else:  #822 (line in Coconut source)
                _coconut.match_must_be_total(result)  #822 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #824 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #825 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #824 (line in Coconut source)
            return f"Running -> Failed, {showKey(entry.key)}"  #824 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #825 (line in Coconut source)
            _coconut_case_result_0 = _coconut.fields_of(Right)(result)[0]  #825 (line in Coconut source)
            _coconut_where_how_0 = (  #828 (line in Coconut source)
                "(changed)" if _coconut_case_result_0.changed == shared.step  #829 (line in Coconut source)
                else "(unchanged)" if _coconut_case_result_0.built == shared.step  #830 (line in Coconut source)
                else "(didn't run)")  #831 (line in Coconut source)


            return (f"Running -> Ready, {showKey(entry.key)}\n    = {show(_coconut_case_result_0.value)} {_coconut_where_how_0}")  #826 (line in Coconut source)

        raise _coconut.NotImplementedError  #822 (line in Coconut source)
else:  #822 (line in Coconut source)
    @_coconut_match_params('3 shared, entry, result', {"shared": 'Global', "entry": 'Entry', "result": 'Either[BaseException, Result]', "return": 'str'})  #822 (line in Coconut source)
    def _described_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #822 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #822 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #822 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #822 (line in Coconut source)
        if not _coconut_match_check_6:  #824 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("entry" not in _coconut_match_kwargs):  #824 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[1]  #824 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #824 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Left):  #824 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Left, 'Left', 1)  # type: _coconut_matched_fields  #824 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #824 (line in Coconut source)
                        if not _coconut_match_kwargs:  #824 (line in Coconut source)
                            _coconut_match_check_6 = True  #824 (line in Coconut source)
            if _coconut_match_check_6:  #824 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #824 (line in Coconut source)

                return f"Running -> Failed, {showKey(entry.key)}"  #824 (line in Coconut source)

        if not _coconut_match_check_6:  #825 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("shared" not in _coconut_match_kwargs) and ("entry" not in _coconut_match_kwargs):  #825 (line in Coconut source)
                _coconut_match_set_name_shared = _coconut_match_args[0]  #825 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[1]  #825 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #825 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Right):  #825 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Right, 'Right', 1)  # type: _coconut_matched_fields  #825 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #825 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_49[0]  #825 (line in Coconut source)
                        if not _coconut_match_kwargs:  #825 (line in Coconut source)
                            _coconut_match_check_6 = True  #825 (line in Coconut source)
            if _coconut_match_check_6:  #825 (line in Coconut source)
                shared = _coconut_match_set_name_shared  #825 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #825 (line in Coconut source)
                result = _coconut_match_set_name_result  #825 (line in Coconut source)

                _coconut_where_how_0 = ("(changed)" if result.changed == shared.step  #829 (line in Coconut source)
                    else "(unchanged)" if result.built == shared.step  #830 (line in Coconut source)
                    else "(didn't run)")  #831 (line in Coconut source)


                return (f"Running -> Ready, {showKey(entry.key)}\n    = {show(result.value)} {_coconut_where_how_0}")  #826 (line in Coconut source)


        if _coconut_match_check_6 is False:  #822 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _described_result', _coconut_match_args, _coconut_match_kwargs)  #822 (line in Coconut source)




@_coconut_tco  #835 (line in Coconut source)
def _mode(old: _coconut.typing.Optional[Result]) -> Action[RunMode]:  #835 (line in Coconut source)
    if old is None:  #837 (line in Coconut source)
        return _coconut_tail_call_of(pure)(RunDependenciesChanged())  #837 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #838 (line in Coconut source)
            lambda changed: RunDependenciesChanged() if changed else RunDependenciesSame(),  #839 (line in Coconut source)
        _any_changed(old.built, iter(old.depends)))  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mode)  #835 (line in Coconut source)


@_coconut_tco  #844 (line in Coconut source)
def _any_changed(since: int, groups: T.Iterator[T.Tuple[Entry, ...]]) -> Action[Bool]:  #844 (line in Coconut source)
    if (group := next(groups, None)) is None:  #847 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #847 (line in Coconut source)
    return _coconut_tail_call_of((bind))(demandAll(group, _coconut_partial(_is_newer, since), False),  #848 (line in Coconut source)
            (lambda found: pure(True) if (isinstance)(found, Just) else _any_changed(  #849 (line in Coconut source)
                since, groups)))  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_changed)  #844 (line in Coconut source)


if TYPE_CHECKING:  #856 (line in Coconut source)
    def _is_newer(since: int, result: Either[BaseException, Result]) -> bool:  #856 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #856 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #856 (line in Coconut source)
                pass  #856 (line in Coconut source)
            else:  #856 (line in Coconut source)
                _coconut.match_must_be_total(result)  #856 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #858 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #859 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #858 (line in Coconut source)
            _coconut_case_result_1 = _coconut.fields_of(Right)(result)[0]  #858 (line in Coconut source)
            return _coconut_case_result_1.changed > since  #858 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #859 (line in Coconut source)
            return True  #859 (line in Coconut source)


        raise _coconut.NotImplementedError  #856 (line in Coconut source)
else:  #856 (line in Coconut source)
    @_coconut_match_params('2 since, result', {"since": 'int', "result": 'Either[BaseException, Result]', "return": 'bool'})  #856 (line in Coconut source)
    def _is_newer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #856 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #856 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #856 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #856 (line in Coconut source)
        if not _coconut_match_check_7:  #858 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("since" not in _coconut_match_kwargs):  #858 (line in Coconut source)
                _coconut_match_set_name_since = _coconut_match_args[0]  #858 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #858 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Right):  #858 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Right, 'Right', 1)  # type: _coconut_matched_fields  #858 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #858 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_51[0]  #858 (line in Coconut source)
                        if not _coconut_match_kwargs:  #858 (line in Coconut source)
                            _coconut_match_check_7 = True  #858 (line in Coconut source)
            if _coconut_match_check_7:  #858 (line in Coconut source)
                since = _coconut_match_set_name_since  #858 (line in Coconut source)
                result = _coconut_match_set_name_result  #858 (line in Coconut source)

                return result.changed > since  #858 (line in Coconut source)

        if not _coconut_match_check_7:  #859 (line in Coconut source)
            if _coconut_match_args_len == 2:  #859 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #859 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Left):  #859 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Left, 'Left', 1)  # type: _coconut_matched_fields  #859 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #859 (line in Coconut source)
                        if not _coconut_match_kwargs:  #859 (line in Coconut source)
                            _coconut_match_check_7 = True  #859 (line in Coconut source)
            if _coconut_match_check_7:  #859 (line in Coconut source)

                return True  #859 (line in Coconut source)



        if _coconut_match_check_7 is False:  #856 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_newer', _coconut_match_args, _coconut_match_kwargs)  #856 (line in Coconut source)




def ruleFor(rules: SRules, key: T.Any) -> BuiltinRule:  #862 (line in Coconut source)
    if (rule := rules.builtinRules.get(type(key))) is None:  #863 (line in Coconut source)
        raise errorNoRuleToBuildType(type(key).__name__, showKey(key))  #864 (line in Coconut source)
    return rule  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ruleFor)  #862 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def _run_rule(  #868 (line in Coconut source)
    entry: Entry,  #869 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #870 (line in Coconut source)
    mode: RunMode  #871 (line in Coconut source)
    ) -> Action[Result]:  #872 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #872 (line in Coconut source)
        (lambda env: _running(  #873 (line in Coconut source)
            entry, old, mode, ruleFor(env.shared.rules, entry.key), env.shared.time())))  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_rule)  #868 (line in Coconut source)


@_coconut_tco  #879 (line in Coconut source)
def _running(  #879 (line in Coconut source)
    entry: Entry,  #880 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #881 (line in Coconut source)
    mode: RunMode,  #882 (line in Coconut source)
    rule: BuiltinRule,  #883 (line in Coconut source)
    start: float  #884 (line in Coconut source)
    ) -> Action[Result]:  #885 (line in Coconut source)
    return _coconut_tail_call_of(within)(  #885 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", version=rule.version),  #886 (line in Coconut source)
        (bind)(rule.run(entry.key, nothing if old is None else Just(old.store), mode),  #887 (line in Coconut source)
            (lambda result: (seqM)(_after_rule(entry.key, result.runChanged), withEnv(  #888 (line in Coconut source)
                _coconut_partial(_record, entry, old, rule, start, result))))))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #879 (line in Coconut source)


if TYPE_CHECKING:  #895 (line in Coconut source)
    @_coconut_tco  #895 (line in Coconut source)
    def _after_rule(key: T.Any, changed: RunChanged) -> Action[Unit]:  #895 (line in Coconut source)

        if (_coconut.isinstance(changed, ChangedRecomputeSame) or _coconut.isinstance(changed, ChangedRecomputeDiff)):  #899 (line in Coconut source)
            return (bind)(getEnv, (lambda env: env.shared.finished(key)))  #900 (line in Coconut source)
        return pure(())  #901 (line in Coconut source)


else:  #895 (line in Coconut source)
    @_coconut_tco  #895 (line in Coconut source)
    @_coconut_match_params('2 key, changed', {"key": 'T.Any', "changed": 'RunChanged', "return": 'Action[Unit]'})  #895 (line in Coconut source)
    def _after_rule(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #895 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #895 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #895 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #895 (line in Coconut source)
        if not _coconut_match_check_8:  #897 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #897 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #897 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #897 (line in Coconut source)
                if not _coconut_match_kwargs:  #897 (line in Coconut source)
                    _coconut_match_check_8 = True  #897 (line in Coconut source)
            if _coconut_match_check_8:  #897 (line in Coconut source)
                _coconut_match_check_8 = False  #897 (line in Coconut source)
                if not _coconut_match_check_8:  #897 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, ChangedRecomputeSame):  #897 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is ChangedRecomputeSame and _coconut.len(_coconut_match_temp_54) == 0 else _coconut_match_data_fields(_coconut_match_temp_54, ChangedRecomputeSame, 'ChangedRecomputeSame', 0)  #897 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #897 (line in Coconut source)
                            _coconut_match_check_8 = True  #897 (line in Coconut source)

                if not _coconut_match_check_8:  #897 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54  #897 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, ChangedRecomputeDiff):  #897 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is ChangedRecomputeDiff and _coconut.len(_coconut_match_temp_56) == 0 else _coconut_match_data_fields(_coconut_match_temp_56, ChangedRecomputeDiff, 'ChangedRecomputeDiff', 0)  #897 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #897 (line in Coconut source)
                            _coconut_match_check_8 = True  #897 (line in Coconut source)

            if _coconut_match_check_8:  #897 (line in Coconut source)
                key = _coconut_match_set_name_key  #897 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env: env.shared.finished(key)))  #900 (line in Coconut source)

        if not _coconut_match_check_8:  #901 (line in Coconut source)
            if _coconut_match_args_len == 2:  #901 (line in Coconut source)
                if not _coconut_match_kwargs:  #901 (line in Coconut source)
                    _coconut_match_check_8 = True  #901 (line in Coconut source)
            if _coconut_match_check_8:  #901 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #901 (line in Coconut source)



        if _coconut_match_check_8 is False:  #895 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_rule', _coconut_match_args, _coconut_match_kwargs)  #895 (line in Coconut source)




@_coconut_tco  #904 (line in Coconut source)
def _record(  #904 (line in Coconut source)
    entry: Entry,  #905 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #906 (line in Coconut source)
    rule: BuiltinRule,  #907 (line in Coconut source)
    start: float,  #908 (line in Coconut source)
    run: RunResult[T.Any],  #909 (line in Coconut source)
    env: Env  #910 (line in Coconut source)
    ) -> IO[Result]:  #911 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #912 (line in Coconut source)
        lambda result: ident(result, side_effect=_coconut_partial(_keep, env.shared.database, entry, rule))  #913 (line in Coconut source)
        if run.runChanged != ChangedNothing()  #914 (line in Coconut source)
        else result,  #915 (line in Coconut source)
        (fmap)(_coconut_partial(_result, old, start, run, env), readIORef(env.local)))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #904 (line in Coconut source)


@_coconut_tco  #919 (line in Coconut source)
def _result(  #919 (line in Coconut source)
    old: _coconut.typing.Optional[Result],  #920 (line in Coconut source)
    start: float,  #921 (line in Coconut source)
    run: RunResult[T.Any],  #922 (line in Coconut source)
    env: Env,  #923 (line in Coconut source)
    local: Local  #924 (line in Coconut source)
    ) -> Result:  #925 (line in Coconut source)
    if old is not None and (isinstance)(run.runChanged, (ChangedNothing, ChangedStore)):  #928 (line in Coconut source)
        return _coconut_tail_call_of(old._replace)(value=run.runValue, store=run.runStore)  #927 (line in Coconut source)
    return Result(  #928 (line in Coconut source)
            run.runValue,  #929 (line in Coconut source)
            run.runStore,  #930 (line in Coconut source)
            env.shared.step,  #931 (line in Coconut source)
            old.changed if old is not None and run.runChanged == ChangedRecomputeSame() else env.shared.step,  #932 (line in Coconut source)
            flattenDepends(local.depends),  #933 (line in Coconut source)
            env.shared.time() - start - local.discount,  #934 (line in Coconut source)
            local.traces)  #935 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #919 (line in Coconut source)


@_coconut_tco  #940 (line in Coconut source)
def _keep(database: Database, entry: Entry, rule: BuiltinRule, result: Result) -> Unit:  #940 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(writeRecord(database.storage, Record(  #941 (line in Coconut source)
        entry.number,  #942 (line in Coconut source)
        database.kinds[type(entry.key)],  #943 (line in Coconut source)
        rule.binary.putOp(entry.key),  #944 (line in Coconut source)
        result.store,  #945 (line in Coconut source)
        result.built,  #946 (line in Coconut source)
        result.changed,  #947 (line in Coconut source)
        result.execution,  #948 (line in Coconut source)
        tuple((tuple(map(((lambda _coconut_obj: _coconut_obj.number) if TYPE_CHECKING else _coconut.operator.attrgetter("number")), group)) for group in result.depends)),  #949 (line in Coconut source)
        tuple(((t.traceMessage, t.traceStart, t.traceEnd) for t in result.traces)))))  #950 (line in Coconut source)


# Building many things at once. Whatever thread is free takes the next one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #940 (line in Coconut source)


class _Group(_coconut.typing.NamedTuple("_Group", [("left", 'int'), ("found", 'Maybe[T.Any]'), ("resume", '_coconut.typing.Callable[[Maybe[T.Any]], IO[Unit]]')])):  #957 (line in Coconut source)
    """How many haven't finished, and the first result that was looked for."""  #958 (line in Coconut source)


    __slots__ = ()  #957 (line in Coconut source)
    _coconut_is_data = True  #957 (line in Coconut source)
    __match_args__ = ('left', 'found', 'resume')  #957 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #957 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #957 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #957 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #957 (line in Coconut source)
    def __eq__(self, other):  #957 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #957 (line in Coconut source)
    def __hash__(self):  #957 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #957 (line in Coconut source)
    if not TYPE_CHECKING:  #957 (line in Coconut source)
        left: int  #957 (line in Coconut source)
        found: Maybe[T.Any]  #957 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[T.Any]], IO[Unit]]  #957 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #957 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #957 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #957 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #957 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #957 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, found, resume,) = _coconut.data_field_getters(3)  #957 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #957 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'found', 'resume'))  #957 (line in Coconut source)

@_coconut_tco  #961 (line in Coconut source)
def demandAll(  #961 (line in Coconut source)
    entries: T.Tuple[Entry, ...],  #962 (line in Coconut source)
    wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool],  #963 (line in Coconut source)
    on_and_on: bool  #964 (line in Coconut source)
    ) -> Action[Maybe[Either[BaseException, Result]]]:  #965 (line in Coconut source)
    """
    Builds all of entries, and gives the first result that's wanted (such as an
    exception), if there is one; then, what hasn't been started is only built
    if it should go on.
    """  #970 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #971 (line in Coconut source)
        (lambda env: _demand_all(  #972 (line in Coconut source)
            env,  #973 (line in Coconut source)
            [entry for entry in entries if not _settled(wanted, statusOf(entry))],  #974 (line in Coconut source)
            wanted,  #975 (line in Coconut source)
            on_and_on)))  #976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(demandAll)  #961 (line in Coconut source)


def _settled(wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], status: Status) -> bool:  #981 (line in Coconut source)
    return (isinstance)(status, Ready) and not wanted(Right(status.result))  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settled)  #981 (line in Coconut source)


if TYPE_CHECKING:  #985 (line in Coconut source)
    @_coconut_tco  #985 (line in Coconut source)
    def _demand_all(env: Env, entries: T.List[Entry], wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], on_and_on: bool) -> Action[Maybe[Either[BaseException, Result]]]:  #985 (line in Coconut source)

        if _coconut.isinstance(entries, _coconut.abc.Sequence) and _coconut.len(entries) == 0:  #992 (line in Coconut source)
            return pure(nothing)  #992 (line in Coconut source)
        if len(entries) == 1:  #993 (line in Coconut source)
            return _one_by_one(iter(entries), wanted, on_and_on, nothing)  #994 (line in Coconut source)
        return capture(lambda env, resume:  #995 (line in Coconut source)
            (bind)(  #1006 (line in Coconut source)
            newIORef(_Group(len(entries), nothing, (  #1000 (line in Coconut source)
            lambda found: addPool(  #1001 (line in Coconut source)
                PoolException if (isinstance)(found, Just) else PoolResume,  #1002 (line in Coconut source)
                env.shared.pool,  #1003 (line in Coconut source)
                resume(Right(found)))))),  #1004 (line in Coconut source)
            (lambda group: _share(env, _Shared(entries, _itertools.count(), wanted, on_and_on, group)))))  #1006 (line in Coconut source)


else:  #985 (line in Coconut source)
    @_coconut_tco  #985 (line in Coconut source)
    @_coconut_match_params('0 env, entries, wanted, on_and_on', {"env": 'Env', "entries": 'T.List[Entry]', "wanted": '_coconut.typing.Callable[[Either[BaseException, Result]], bool]', "on_and_on": 'bool', "return": 'Action[Maybe[Either[BaseException, Result]]]'})  #985 (line in Coconut source)
    def _demand_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #985 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #985 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #985 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #985 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #985 (line in Coconut source)
        if not _coconut_match_check_9:  #992 (line in Coconut source)
            if _coconut_match_args_len == 4:  #992 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #992 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 0):  #992 (line in Coconut source)
                    if not _coconut_match_kwargs:  #992 (line in Coconut source)
                        _coconut_match_check_9 = True  #992 (line in Coconut source)
            if _coconut_match_check_9:  #992 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #992 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _demand_all\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #992 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #992 (line in Coconut source)

        if not _coconut_match_check_9:  #993 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #993 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("entries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("on_and_on" in _coconut_match_kwargs)):  #993 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #993 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entries")  #993 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wanted")  #993 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("on_and_on")  #993 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_59  #993 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_match_temp_60  #993 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_61  #993 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_match_temp_62  #993 (line in Coconut source)
                if not _coconut_match_kwargs:  #993 (line in Coconut source)
                    _coconut_match_check_9 = True  #993 (line in Coconut source)
            if _coconut_match_check_9:  #993 (line in Coconut source)
                env = _coconut_match_set_name_env  #993 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #993 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #993 (line in Coconut source)
                on_and_on = _coconut_match_set_name_on_and_on  #993 (line in Coconut source)
                if len(entries) == 1:  #993 (line in Coconut source)

                    return _coconut_tail_call_of(_one_by_one)(iter(entries), wanted, on_and_on, nothing)  #994 (line in Coconut source)
                else:  #993 (line in Coconut source)
                    _coconut_match_check_9 = False  #993 (line in Coconut source)

        if not _coconut_match_check_9:  #995 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #995 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("entries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("on_and_on" in _coconut_match_kwargs)):  #995 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entries")  #995 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wanted")  #995 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("on_and_on")  #995 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_match_temp_63  #995 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_64  #995 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_match_temp_65  #995 (line in Coconut source)
                if not _coconut_match_kwargs:  #995 (line in Coconut source)
                    _coconut_match_check_9 = True  #995 (line in Coconut source)
            if _coconut_match_check_9:  #995 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #995 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #995 (line in Coconut source)
                on_and_on = _coconut_match_set_name_on_and_on  #995 (line in Coconut source)

                return _coconut_tail_call_of(capture)(lambda env, resume:  #1000 (line in Coconut source)
                    (bind)(  #1006 (line in Coconut source)
                    newIORef(_Group(len(entries), nothing, (  #1000 (line in Coconut source)
                    lambda found: addPool(  #1001 (line in Coconut source)
                        PoolException if (isinstance)(found, Just) else PoolResume,  #1002 (line in Coconut source)
                        env.shared.pool,  #1003 (line in Coconut source)
                        resume(Right(found)))))),  #1004 (line in Coconut source)
                    (lambda group: _share(env, _Shared(entries, _itertools.count(), wanted, on_and_on, group)))))  #1006 (line in Coconut source)



        if _coconut_match_check_9 is False:  #985 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _demand_all', _coconut_match_args, _coconut_match_kwargs)  #985 (line in Coconut source)




@_coconut_tco  #1009 (line in Coconut source)
def _one_by_one(  #1009 (line in Coconut source)
    entries: T.Iterator[Entry],  #1010 (line in Coconut source)
    wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool],  #1011 (line in Coconut source)
    on_and_on: bool,  #1012 (line in Coconut source)
    found: Maybe[T.Any]  #1013 (line in Coconut source)
    ) -> Action[Maybe[T.Any]]:  #1014 (line in Coconut source)
    if (found != nothing and not on_and_on) or (entry := next(entries, None)) is None:  #1017 (line in Coconut source)
        return _coconut_tail_call_of(pure)(found)  #1016 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_demand(entry),  #1018 (line in Coconut source)
            (lambda result: _one_by_one(  #1019 (line in Coconut source)
                entries,  #1020 (line in Coconut source)
                wanted,  #1021 (line in Coconut source)
                on_and_on,  #1022 (line in Coconut source)
                Just(result) if (isinstance)(found, Nothing) and wanted(result) else found)))  #1023 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_by_one)  #1009 (line in Coconut source)


class _Shared(_coconut.typing.NamedTuple("_Shared", [("entries", 'T.List[Entry]'), ("numbers", 'T.Iterator[int]'), ("wanted", '_coconut.typing.Callable[[Either[BaseException, Result]], bool]'), ("on_and_on", 'bool'), ("group", 'IORef[_Group]')])):  #1029 (line in Coconut source)
    """What the jobs that build a group take the next one from."""  #1036 (line in Coconut source)


    __slots__ = ()  #1029 (line in Coconut source)
    _coconut_is_data = True  #1029 (line in Coconut source)
    __match_args__ = ('entries', 'numbers', 'wanted', 'on_and_on', 'group')  #1029 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1029 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1029 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1029 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1029 (line in Coconut source)
    def __eq__(self, other):  #1029 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1029 (line in Coconut source)
    def __hash__(self):  #1029 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1029 (line in Coconut source)
    if not TYPE_CHECKING:  #1029 (line in Coconut source)
        entries: T.List[Entry]  #1029 (line in Coconut source)
        numbers: T.Iterator[int]  #1029 (line in Coconut source)
        wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool]  #1029 (line in Coconut source)
        on_and_on: bool  #1029 (line in Coconut source)
        group: IORef[_Group]  #1029 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1029 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1029 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1029 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1029 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1029 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, numbers, wanted, on_and_on, group,) = _coconut.data_field_getters(5)  #1029 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1029 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'numbers', 'wanted', 'on_and_on', 'group'))  #1029 (line in Coconut source)

@_coconut_tco  #1039 (line in Coconut source)
def _share(env: Env, shared: _Shared) -> IO[Unit]:  #1039 (line in Coconut source)
# (whichever thread takes this job adds it again, for any other that's free)
    return _coconut_tail_call_of(addPool)(PoolStart, env.shared.pool, (bind)(IO(lambda: next(shared.numbers)),  #1041 (line in Coconut source)
        (lambda i: pure(()) if i >= len(shared.entries)  #1042 (line in Coconut source)
        else (  #1043 (line in Coconut source)
        seqM)(  #1044 (line in Coconut source)
        (_share(env, shared) if i + 1 < len(shared.entries) else pure(())),  #1043 (line in Coconut source)
        runAction(env, _build_next(shared, i), const(pure(())))))))  #1044 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_share)  #1039 (line in Coconut source)


@_coconut_tco  #1048 (line in Coconut source)
def _build_next(shared: _Shared, i: int) -> Action[Unit]:  #1048 (line in Coconut source)
    if i >= len(shared.entries):  #1050 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #1050 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_demand(shared.entries[i]), (lambda result: withEnv(  #1051 (line in Coconut source)
            lambda _: (seqM)((bind)(atomicModifyIORef(shared.group, _coconut_partial(_found, shared.wanted, result)), ident), readIORef(  #1052 (line in Coconut source)
                shared.group))))),  #1053 (line in Coconut source)
            (lambda group: pure(()) if (isinstance)(group.found, Just) and not shared.on_and_on  #1056 (line in Coconut source)
            else _build_next(shared, next(shared.numbers))))  #1057 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build_next)  #1048 (line in Coconut source)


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
                        if _coconut.isinstance(_coconut_match_temp_68, Just):  #1068 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Just, 'Just', 1)  # type: _coconut_matched_fields  #1068 (line in Coconut source)
                            if _coconut_match_temp_69 is not None:  #1068 (line in Coconut source)
                                if not _coconut_match_kwargs:  #1068 (line in Coconut source)
                                    _coconut_match_check_10 = True  #1068 (line in Coconut source)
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






        if _coconut_match_check_10 is False:  #1062 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found', _coconut_match_args, _coconut_match_kwargs)  #1062 (line in Coconut source)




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
                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 0):  #1101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1101 (line in Coconut source)
                        _coconut_match_check_11 = True  #1101 (line in Coconut source)
            if _coconut_match_check_11:  #1101 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #1101 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1101 (line in Coconut source)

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
    return _coconut_tail_call_of((seqM))(  #1106 (line in Coconut source)
        (seqM)(  #1109 (line in Coconut source)
        (bind)(  #1108 (line in Coconut source)
        timed(demandAll(entries, (lambda result: not result), env.shared.opts.shakeStaunch)),  #1107 (line in Coconut source)
        _coconut_lambda_partial(maybe, pure(()), _coconut_lambda_partial(either, throwAction, lambda _: pure(())))),  #1108 (line in Coconut source)
        modifyLocal(lambda local: local._replace(depends=(entries, local.depends)))),  #1109 (line in Coconut source)
        withEnv(  #1110 (line in Coconut source)
            lambda _: IO(  #1111 (line in Coconut source)
                lambda: [T.cast(T.Any, statusOf(entry)).result.value for entry in entries])))  #1112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_need_all)  #1105 (line in Coconut source)


def _entries(env: Env, keys: T.Tuple[T.Any, ...]) -> T.Tuple[Entry, ...]:  #1118 (line in Coconut source)
    _coconut_match_to_0 = env.blocked  #1119 (line in Coconut source)
    _coconut_match_check_12 = False  #1119 (line in Coconut source)
    if TYPE_CHECKING:  #1119 (line in Coconut source)
        _coconut_match_set_name_reason = _coconut_sentinel  #1119 (line in Coconut source)
        reason = _coconut_sentinel  #1119 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #1119 (line in Coconut source)
        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #1119 (line in Coconut source)
        if _coconut_match_temp_76 is not None:  #1119 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_76[0]  #1119 (line in Coconut source)
            _coconut_match_check_12 = True  #1119 (line in Coconut source)
    if _coconut_match_check_12:  #1119 (line in Coconut source)
        reason = _coconut_match_set_name_reason  #1119 (line in Coconut source)
    if _coconut_match_check_12:  #1119 (line in Coconut source)
        raise errorNoApply(type(keys[0]).__name__, Just(showKey(keys[0])), reason)  #1120 (line in Coconut source)
    elif TYPE_CHECKING:  #1120 (line in Coconut source)
        try: assert not _coconut.isinstance(env.blocked, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #1120 (line in Coconut source)
        finally: pass  #1120 (line in Coconut source)
    return tuple(map(_coconut_partial(entryOf, env.shared.database), keys))  #1121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #1118 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1124 (line in Coconut source)

@_coconut_tco  #1127 (line in Coconut source)
def apply1(key: RuleResult[_coconut_typevar_A_17]) -> Action[_coconut_typevar_A_17]:  #1124 (line in Coconut source)
    """
    apply1 :: (RuleResult key ~ value, ShakeValue key, Typeable value) => key -> Action value
    """  #1127 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), apply([key,]))  #1128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply1)  #1124 (line in Coconut source)


@_coconut_tco  #1131 (line in Coconut source)
def getDatabaseValue(key: T.Any) -> Action[Maybe[Result]]:  #1131 (line in Coconut source)
    """
    getDatabaseValue :: (RuleResult key ~ value, ShakeValue key, Typeable value) => key -> Action (Maybe (Result (Either ByteString value)))
    -- the last result for key, without building it (its value is None if it's
    --  from an earlier build)
    """  #1136 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: IO(  #1137 (line in Coconut source)
        lambda: nothing if (  #1138 (line in Coconut source)
            entry := env.shared.database.entries.get(key)  #1139 (line in Coconut source)
        ) is None else _last_result(statusOf(entry))))  #1140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDatabaseValue)  #1131 (line in Coconut source)


if TYPE_CHECKING:  #1144 (line in Coconut source)
    @_coconut_tco  #1144 (line in Coconut source)
    def _last_result(status: Status) -> Maybe[Result]:  #1144 (line in Coconut source)

        if _coconut.isinstance(status, Ready):  #1146 (line in Coconut source)
            result = status.result  #1146 (line in Coconut source)
            return Just(result)  #1146 (line in Coconut source)
        if _coconut.isinstance(status, Loaded):  #1147 (line in Coconut source)
            old = status.old  #1147 (line in Coconut source)
            return Just(old)  #1147 (line in Coconut source)
        if _coconut.isinstance(status, Running):  #1148 (line in Coconut source)
            before = status.before  #1148 (line in Coconut source)
            if before is not None:  #1148 (line in Coconut source)
                return Just(before)  #1148 (line in Coconut source)
        return nothing  #1149 (line in Coconut source)


else:  #1144 (line in Coconut source)
    @_coconut_tco  #1144 (line in Coconut source)
    @_coconut_match_params('1 status', {"status": 'Status', "return": 'Maybe[Result]'})  #1144 (line in Coconut source)
    def _last_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1144 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #1144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1144 (line in Coconut source)
        if not _coconut_match_check_13:  #1146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1146 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #1146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Ready):  #1146 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is Ready and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, Ready, 'Ready', 1)  #1146 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #1146 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_78[0]  #1146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1146 (line in Coconut source)
                            _coconut_match_check_13 = True  #1146 (line in Coconut source)
            if _coconut_match_check_13:  #1146 (line in Coconut source)
                result = _coconut_match_set_name_result  #1146 (line in Coconut source)

                return _coconut_tail_call_of(Just)(result)  #1146 (line in Coconut source)

        if not _coconut_match_check_13:  #1147 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1147 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #1147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Loaded):  #1147 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is Loaded and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, Loaded, 'Loaded', 1)  #1147 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #1147 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_80[0]  #1147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1147 (line in Coconut source)
                            _coconut_match_check_13 = True  #1147 (line in Coconut source)
            if _coconut_match_check_13:  #1147 (line in Coconut source)
                old = _coconut_match_set_name_old  #1147 (line in Coconut source)

                return _coconut_tail_call_of(Just)(old)  #1147 (line in Coconut source)

        if not _coconut_match_check_13:  #1148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1148 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #1148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, Running):  #1148 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is Running and _coconut.len(_coconut_match_temp_81) == 2 else _coconut_match_data_fields(_coconut_match_temp_81, Running, 'Running', 2)  #1148 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #1148 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_82[1]  #1148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1148 (line in Coconut source)
                            _coconut_match_check_13 = True  #1148 (line in Coconut source)
            if _coconut_match_check_13:  #1148 (line in Coconut source)
                before = _coconut_match_set_name_before  #1148 (line in Coconut source)
                if before is not None:  #1148 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(before)  #1148 (line in Coconut source)
                else:  #1148 (line in Coconut source)
                    _coconut_match_check_13 = False  #1148 (line in Coconut source)

        if not _coconut_match_check_13:  #1149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1149 (line in Coconut source)
                if not _coconut_match_kwargs:  #1149 (line in Coconut source)
                    _coconut_match_check_13 = True  #1149 (line in Coconut source)
            if _coconut_match_check_13:  #1149 (line in Coconut source)

                return nothing  #1149 (line in Coconut source)



        if _coconut_match_check_13 is False:  #1144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _last_result', _coconut_match_args, _coconut_match_kwargs)  #1144 (line in Coconut source)




__all__ = [  #1152 (line in Coconut source)
    "RuleResult",  #1153 (line in Coconut source)
    "RunMode",  #1154 (line in Coconut source)
    "RunChanged",  #1155 (line in Coconut source)
    "RunResult",  #1156 (line in Coconut source)
    "Trace",  #1157 (line in Coconut source)
    "Entry",  #1158 (line in Coconut source)
    "Result",  #1159 (line in Coconut source)
    "Status",  #1160 (line in Coconut source)
    "BinaryOp",  #1161 (line in Coconut source)
    "BuiltinRule",  #1162 (line in Coconut source)
    "UserRule",  #1163 (line in Coconut source)
    "Target",  #1164 (line in Coconut source)
    "SRules",  #1165 (line in Coconut source)
    "RulesEnv",  #1166 (line in Coconut source)
    "newRules",  #1167 (line in Coconut source)
    "modifyRulesScoped",  #1168 (line in Coconut source)
    "runRules",  #1169 (line in Coconut source)
    "getShakeOptionsRules",  #1170 (line in Coconut source)
    "addBuiltinRuleEx",  #1171 (line in Coconut source)
    "addBuiltinRuleAt",  #1172 (line in Coconut source)
    "ruleLocation",  #1173 (line in Coconut source)
    "noLint",  #1174 (line in Coconut source)
    "noIdentity",  #1175 (line in Coconut source)
    "addUserRule",  #1176 (line in Coconut source)
    "priority",  #1177 (line in Coconut source)
    "alternatives",  #1178 (line in Coconut source)
    "versioned",  #1179 (line in Coconut source)
    "action",  #1180 (line in Coconut source)
    "withoutActions",  #1181 (line in Coconut source)
    "addTarget",  #1182 (line in Coconut source)
    "withTargetDocs",  #1183 (line in Coconut source)
    "withoutTargets",  #1184 (line in Coconut source)
    "addHelpSuffix",  #1185 (line in Coconut source)
    "UserRules",  #1186 (line in Coconut source)
    "getUserRules",  #1187 (line in Coconut source)
    "getUserRuleList",  #1188 (line in Coconut source)
    "getUserRuleMaybe",  #1189 (line in Coconut source)
    "getUserRuleOne",  #1190 (line in Coconut source)
    "Local",  #1191 (line in Coconut source)
    "Stack",  #1192 (line in Coconut source)
    "Database",  #1193 (line in Coconut source)
    "Global",  #1194 (line in Coconut source)
    "Env",  #1195 (line in Coconut source)
    "getEnv",  #1196 (line in Coconut source)
    "getLocal",  #1197 (line in Coconut source)
    "modifyLocal",  #1198 (line in Coconut source)
    "addDiscount",  #1199 (line in Coconut source)
    "newLocal",  #1200 (line in Coconut source)
    "mergeLocals",  #1201 (line in Coconut source)
    "flattenDepends",  #1202 (line in Coconut source)
    "showKey",  #1203 (line in Coconut source)
    "topKey",  #1204 (line in Coconut source)
    "exceptionStack",  #1205 (line in Coconut source)
    "entryOf",  #1206 (line in Coconut source)
    "statusOf",  #1207 (line in Coconut source)
    "shakeException",  #1208 (line in Coconut source)
    "ruleFor",  #1209 (line in Coconut source)
    "demandAll",  #1210 (line in Coconut source)
    "timed",  #1211 (line in Coconut source)
    "apply",  #1212 (line in Coconut source)
    "apply1",  #1213 (line in Coconut source)
    "getDatabaseValue",  #1214 (line in Coconut source)
    "Waiting",  #1215 (line in Coconut source)
    "Rules",  #1216 (line in Coconut source)
    "RunDependenciesSame",  #1217 (line in Coconut source)
    "RunDependenciesChanged",  #1218 (line in Coconut source)
    "ChangedNothing",  #1219 (line in Coconut source)
    "ChangedStore",  #1220 (line in Coconut source)
    "ChangedRecomputeSame",  #1221 (line in Coconut source)
    "ChangedRecomputeDiff",  #1222 (line in Coconut source)
    "Missing",  #1223 (line in Coconut source)
    "Loaded",  #1224 (line in Coconut source)
    "Running",  #1225 (line in Coconut source)
    "Ready",  #1226 (line in Coconut source)
    "Failed",  #1227 (line in Coconut source)
    "One",  #1228 (line in Coconut source)
    "Unordered",  #1229 (line in Coconut source)
    "Priority",  #1230 (line in Coconut source)
    "Alternative",  #1231 (line in Coconut source)
    "Versioned"]  #1232 (line in Coconut source)
