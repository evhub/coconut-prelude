#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5de7e376

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.GHC.Stack import _called_from  #20 (line in Coconut source)
from prelude.GHC.Stack import prettySrcLoc  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import InternalState  #22 (line in Coconut source)
from prelude.Data.IORef import IORef  #23 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #23 (line in Coconut source)
from prelude.Data.IORef import newIORef  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #23 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #24 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #24 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import ShakeException  #25 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorMultipleRulesMatch  #25 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorNoApply  #25 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorNoRuleToBuildType  #25 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorRuleDefinedMultipleTimes  #25 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorRuleRecursion  #25 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #33 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import capture  #33 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import runAction  #33 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #33 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import tryAction  #33 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import withEnv  #33 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import within  #33 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Error  #42 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #42 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #42 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import Pool  #43 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolException  #43 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolResume  #43 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolStart  #43 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import addPool  #43 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import Record  #44 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import Storage  #44 (line in Coconut source)
from prelude.Development.Shake.Internal.Storage import writeRecord  #44 (line in Coconut source)


# Results:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
class RuleResult(_coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
    """
    type family RuleResult key
    -- a base class of keys, and of oracles' questions, whose type parameter is
    --  the type of the result: data GhcVersion() from RuleResult[str]
    """  #55 (line in Coconut source)


class _coconut_union_RunMode(_coconut.union_base):  #58 (line in Coconut source)
    """
    data RunMode = RunDependenciesSame | RunDependenciesChanged
    -- whether anything that a rule needed the last time has changed since
    """  #62 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RunDependenciesSame], _coconut.typing.Type[RunDependenciesChanged]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RunMode]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('RunDependenciesSame', 'RunDependenciesChanged')  #58 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RunMode'))(_coconut_union_RunMode)  #58 (line in Coconut source)
class RunDependenciesSame(_coconut_union_RunMode, _coconut.collections.namedtuple("RunDependenciesSame", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class RunDependenciesChanged(_coconut_union_RunMode, _coconut.collections.namedtuple("RunDependenciesChanged", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)



if TYPE_CHECKING:  #58 (line in Coconut source)
    RunMode = RunDependenciesSame | RunDependenciesChanged  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_RunMode.__union_variants__ = (RunDependenciesSame, RunDependenciesChanged)  #58 (line in Coconut source)
    _coconut_union_RunMode.__union__ = _coconut_union_RunMode  #58 (line in Coconut source)
    RunMode = _coconut_union_RunMode  #58 (line in Coconut source)

class _coconut_union_RunChanged(_coconut.union_base):  #67 (line in Coconut source)
    """
    data RunChanged
    -- what a rule did: nothing, only changed what's kept, or ran again, with
    --  the same result or another one
    """  #72 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChangedNothing], _coconut.typing.Type[ChangedStore], _coconut.typing.Type[ChangedRecomputeSame], _coconut.typing.Type[ChangedRecomputeDiff]], ...]]'  #67 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RunChanged]]'  #67 (line in Coconut source)
    else:  #67 (line in Coconut source)
        _coconut_union_variants = ('ChangedNothing', 'ChangedStore', 'ChangedRecomputeSame', 'ChangedRecomputeDiff')  #67 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RunChanged'))(_coconut_union_RunChanged)  #67 (line in Coconut source)
class ChangedNothing(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedNothing", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class ChangedStore(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedStore", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class ChangedRecomputeSame(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedRecomputeSame", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class ChangedRecomputeDiff(_coconut_union_RunChanged, _coconut.collections.namedtuple("ChangedRecomputeDiff", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)



if TYPE_CHECKING:  #67 (line in Coconut source)
    RunChanged = ChangedNothing | ChangedStore | ChangedRecomputeSame | ChangedRecomputeDiff  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _coconut_union_RunChanged.__union_variants__ = (ChangedNothing, ChangedStore, ChangedRecomputeSame, ChangedRecomputeDiff)  #67 (line in Coconut source)
    _coconut_union_RunChanged.__union__ = _coconut_union_RunChanged  #67 (line in Coconut source)
    RunChanged = _coconut_union_RunChanged  #67 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_fields_RunResult(_coconut.typing.Tuple['RunChanged', 'bytes', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        __match_args__ = ('runChanged', 'runStore', 'runValue')  #79 (line in Coconut source)
        def __new__(cls, runChanged: 'RunChanged', runStore: 'bytes', runValue: '_coconut_typevar_A_1'):  #79 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def runChanged(self) -> 'RunChanged':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def runStore(self) -> 'bytes':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def runValue(self) -> '_coconut_typevar_A_1':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_RunResult(_coconut.typing.NamedTuple("RunResult", [("runChanged", 'RunChanged'), ("runStore", 'bytes'), ("runValue", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        __slots__ = ()  #79 (line in Coconut source)
class RunResult(_coconut_data_fields_RunResult[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
    """
    data RunResult value
    -- runStore is kept for the next build
    """  #83 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('runChanged', 'runStore', 'runValue')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        runChanged: RunChanged  #79 (line in Coconut source)
        runStore: bytes  #79 (line in Coconut source)
        runValue: _coconut_typevar_A_1  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runChanged, runStore, runValue,) = _coconut.data_field_getters(3)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

    def __fmap__(  #84 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> RunResult[_coconut_typevar_B_0]:  #85 (line in Coconut source)
        return RunResult(  #84 (line in Coconut source)
            self.runChanged, self.runStore, func(self.runValue))  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runChanged', 'runStore', 'runValue'))  #84 (line in Coconut source)

class Trace(_coconut.typing.NamedTuple("Trace", [("traceMessage", 'str'), ("traceStart", 'float'), ("traceEnd", 'float')])):  #89 (line in Coconut source)
    """
    data Trace
    -- something that a rule did, from and until when (in seconds since the
    --  build started)
    """  #94 (line in Coconut source)


    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('traceMessage', 'traceStart', 'traceEnd')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        traceMessage: str  #89 (line in Coconut source)
        traceStart: float  #89 (line in Coconut source)
        traceEnd: float  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (traceMessage, traceStart, traceEnd,) = _coconut.data_field_getters(3)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('traceMessage', 'traceStart', 'traceEnd'))  #89 (line in Coconut source)

class Entry(_coconut.typing.NamedTuple("Entry", [("number", 'int'), ("key", 'T.Any'), ("status", 'IORef[Status]')])):  #97 (line in Coconut source)
    """A key that has been needed. There's one for each key."""  #98 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('number', 'key', 'status')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        number: int  #97 (line in Coconut source)
        key: T.Any  #97 (line in Coconut source)
        status: IORef[Status]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, key, status,) = _coconut.data_field_getters(3)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #99 (line in Coconut source)
        return self is other  #99 (line in Coconut source)


    def __hash__(self) -> int:  #101 (line in Coconut source)
        return id(self)  #101 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'key', 'status'))  #101 (line in Coconut source)

class Result(_coconut.typing.NamedTuple("Result", [("value", 'T.Any'), ("store", 'bytes'), ("built", 'int'), ("changed", 'int'), ("depends", 'T.Tuple[T.Tuple[Entry, ...], ...]'), ("execution", 'float'), ("traces", 'T.Tuple[Trace, ...]')])):  #104 (line in Coconut source)
    """
    What a rule gave: in which build it ran, in which one the value was last
    different, and what it needed, as groups that were needed together.
    """  #116 (line in Coconut source)


    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('value', 'store', 'built', 'changed', 'depends', 'execution', 'traces')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        value: T.Any  #104 (line in Coconut source)
        store: bytes  #104 (line in Coconut source)
        built: int  #104 (line in Coconut source)
        changed: int  #104 (line in Coconut source)
        depends: T.Tuple[T.Tuple[Entry, ...], ...]  #104 (line in Coconut source)
        execution: float  #104 (line in Coconut source)
        traces: T.Tuple[Trace, ...]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, store, built, changed, depends, execution, traces,) = _coconut.data_field_getters(7)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'store', 'built', 'changed', 'depends', 'execution', 'traces'))  #104 (line in Coconut source)

if TYPE_CHECKING:  #119 (line in Coconut source)
    Waiting = _coconut.TypeAliasType("Waiting", 'T.Tuple[_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], ...]')  # type: _coconut.typing.TypeAlias  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    Waiting = _coconut_type_alias('Waiting', 'T.Tuple[_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], ...]', _coconut.globals())  #119 (line in Coconut source)



class _coconut_union_Status(_coconut.union_base):  #122 (line in Coconut source)
    """What's known about a key in this build."""  #123 (line in Coconut source)
# it has never been built, or it was in an earlier build (so there's no value yet)
    __slots__ = ()  #122 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Missing], _coconut.typing.Type[Loaded], _coconut.typing.Type[Running], _coconut.typing.Type[Ready], _coconut.typing.Type[Failed]], ...]]'  #122 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Status]]'  #122 (line in Coconut source)
    else:  #122 (line in Coconut source)
        _coconut_union_variants = ('Missing', 'Loaded', 'Running', 'Ready', 'Failed')  #122 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Status'))(_coconut_union_Status)  #122 (line in Coconut source)
class Missing(_coconut_union_Status, _coconut.collections.namedtuple("Missing", ()), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ()  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)

class Loaded(_coconut_union_Status, _coconut.typing.NamedTuple("Loaded", [("old", 'Result')]), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('old',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        old: Result  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (old,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('old',))  #126 (line in Coconut source)
# it's being built or checked, and this is what goes on when it's done
class Running(_coconut_union_Status, _coconut.typing.NamedTuple("Running", [("waiting", 'Waiting'), ("before", '_coconut.typing.Optional[Result]')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('waiting', 'before')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        waiting: Waiting  #128 (line in Coconut source)
        before: _coconut.typing.Optional[Result]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (waiting, before,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('waiting', 'before'))  #128 (line in Coconut source)
class Ready(_coconut_union_Status, _coconut.typing.NamedTuple("Ready", [("result", 'Result')]), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('result',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        result: Result  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #129 (line in Coconut source)
class Failed(_coconut_union_Status, _coconut.typing.NamedTuple("Failed", [("error", 'BaseException'), ("before", '_coconut.typing.Optional[Result]')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('error', 'before')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        error: BaseException  #130 (line in Coconut source)
        before: _coconut.typing.Optional[Result]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error, before,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error', 'before'))  #130 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    Status = Missing | Loaded | Running | Ready | Failed  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    _coconut_union_Status.__union_variants__ = (Missing, Loaded, Running, Ready, Failed)  #122 (line in Coconut source)
    _coconut_union_Status.__union__ = _coconut_union_Status  #122 (line in Coconut source)
    Status = _coconut_union_Status  #122 (line in Coconut source)

class BinaryOp(_coconut.typing.NamedTuple("BinaryOp", [("putOp", '_coconut.typing.Callable[[T.Any], bytes]'), ("getOp", '_coconut.typing.Callable[[bytes], T.Any]')])):  #133 (line in Coconut source)
    """How keys are kept."""  #134 (line in Coconut source)


    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('putOp', 'getOp')  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        putOp: _coconut.typing.Callable[[T.Any], bytes]  #133 (line in Coconut source)
        getOp: _coconut.typing.Callable[[bytes], T.Any]  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (putOp, getOp,) = _coconut.data_field_getters(2)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('putOp', 'getOp'))  #133 (line in Coconut source)

class BuiltinRule(_coconut.typing.NamedTuple("BuiltinRule", [("lint", '_coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]'), ("identity", '_coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]'), ("run", '_coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]'), ("binary", 'BinaryOp'), ("version", 'int'), ("location", 'str')])):  #137 (line in Coconut source)
    """
    data BuiltinRule
    -- a kind of rule: what to do for a key, given what was kept of its last
    --  result, whether a value is still right, and a value's identity (for
    --  sharing results)
    """  #150 (line in Coconut source)


# Defining rules:


    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('lint', 'identity', 'run', 'binary', 'version', 'location')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]]  #137 (line in Coconut source)
        identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]]  #137 (line in Coconut source)
        run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]]  #137 (line in Coconut source)
        binary: BinaryOp  #137 (line in Coconut source)
        version: int  #137 (line in Coconut source)
        location: str  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lint, identity, run, binary, version, location,) = _coconut.data_field_getters(6)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lint', 'identity', 'run', 'binary', 'version', 'location'))  #137 (line in Coconut source)

class _coconut_union_UserRule(_coconut.union_base):  #156 (line in Coconut source)
    """
    data UserRule a
    -- the rules of a type that were added, and how to choose among them
    """  #160 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[One], _coconut.typing.Type[Unordered], _coconut.typing.Type[Priority], _coconut.typing.Type[Alternative], _coconut.typing.Type[Versioned]], ...]]'  #156 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UserRule]]'  #156 (line in Coconut source)
    else:  #156 (line in Coconut source)
        _coconut_union_variants = ('One', 'Unordered', 'Priority', 'Alternative', 'Versioned')  #156 (line in Coconut source)
_coconut.class_named(_coconut_py_str('UserRule'))(_coconut_union_UserRule)  #156 (line in Coconut source)
class One(_coconut_union_UserRule, _coconut.typing.NamedTuple("One", [("rule", 'T.Any')]), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('rule',)  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        rule: T.Any  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rule,) = _coconut.data_field_getters(1)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rule',))  #161 (line in Coconut source)
class Unordered(_coconut_union_UserRule, _coconut.typing.NamedTuple("Unordered", [("rules", 'T.Tuple[UserRule, ...]')]), _coconut.union_variant):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('rules',)  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        rules: T.Tuple[UserRule, ...]  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rules,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rules',))  #162 (line in Coconut source)
class Priority(_coconut_union_UserRule, _coconut.typing.NamedTuple("Priority", [("level", 'float'), ("inside", 'UserRule')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('level', 'inside')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        level: float  #163 (line in Coconut source)
        inside: UserRule  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, inside,) = _coconut.data_field_getters(2)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'inside'))  #163 (line in Coconut source)
class Alternative(_coconut_union_UserRule, _coconut.typing.NamedTuple("Alternative", [("inside", 'UserRule')]), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('inside',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        inside: UserRule  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inside,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inside',))  #164 (line in Coconut source)
class Versioned(_coconut_union_UserRule, _coconut.typing.NamedTuple("Versioned", [("version", 'int'), ("inside", 'UserRule')]), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('version', 'inside')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        version: int  #165 (line in Coconut source)
        inside: UserRule  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, inside,) = _coconut.data_field_getters(2)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'inside'))  #165 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    UserRule = One | Unordered | Priority | Alternative | Versioned  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    _coconut_union_UserRule.__union_variants__ = (One, Unordered, Priority, Alternative, Versioned)  #156 (line in Coconut source)
    _coconut_union_UserRule.__union__ = _coconut_union_UserRule  #156 (line in Coconut source)
    UserRule = _coconut_union_UserRule  #156 (line in Coconut source)

class Target(_coconut.typing.NamedTuple("Target", [("name", 'str'), ("documentation", 'Maybe[str]')])):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('name', 'documentation')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        name: str  #168 (line in Coconut source)
        documentation: Maybe[str]  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, documentation,) = _coconut.data_field_getters(2)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    def __new__(cls, name: str, documentation: Maybe[str]=nothing):  #168 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, documentation))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #168 (line in Coconut source)
        _field_defaults = {"documentation": __new__.__defaults__[0]}  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'documentation'))  #168 (line in Coconut source)


class SRules(_coconut.typing.NamedTuple("SRules", [("actions", 'T.Tuple[Action[T.Any], ...]'), ("builtinRules", 'frozendict[type, BuiltinRule]'), ("userRules", 'frozendict[type, T.Tuple[UserRule, ...]]'), ("targets", 'T.Tuple[Target, ...]'), ("helpSuffix", 'T.Tuple[str, ...]')])):  #171 (line in Coconut source)
    """All of the rules."""  #178 (line in Coconut source)


    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('actions', 'builtinRules', 'userRules', 'targets', 'helpSuffix')  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        actions: T.Tuple[Action[T.Any], ...]  #171 (line in Coconut source)
        builtinRules: frozendict[type, BuiltinRule]  #171 (line in Coconut source)
        userRules: frozendict[type, T.Tuple[UserRule, ...]]  #171 (line in Coconut source)
        targets: T.Tuple[Target, ...]  #171 (line in Coconut source)
        helpSuffix: T.Tuple[str, ...]  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actions, builtinRules, userRules, targets, helpSuffix,) = _coconut.data_field_getters(5)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    def __new__(cls,  #171 (line in Coconut source)
        actions: T.Tuple[Action[T.Any], ...]=(),  #172 (line in Coconut source)
        builtinRules: frozendict[type, BuiltinRule]=frozendict(),  #173 (line in Coconut source)
        userRules: frozendict[type, T.Tuple[UserRule, ...]]=frozendict(),  #174 (line in Coconut source)
        targets: T.Tuple[Target, ...]=(),  #175 (line in Coconut source)
        helpSuffix: T.Tuple[str, ...]=()):  #176 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (actions, builtinRules, userRules, targets, helpSuffix))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #171 (line in Coconut source)
        _field_defaults = {"actions": __new__.__defaults__[0], "builtinRules": __new__.__defaults__[1], "userRules": __new__.__defaults__[2], "targets": __new__.__defaults__[3], "helpSuffix": __new__.__defaults__[4]}  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actions', 'builtinRules', 'userRules', 'targets', 'helpSuffix'))  #171 (line in Coconut source)

class RulesEnv(_coconut.typing.NamedTuple("RulesEnv", [("opts", 'ShakeOptions'), ("rules", 'IORef[SRules]')])):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('opts', 'rules')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        opts: ShakeOptions  #181 (line in Coconut source)
        rules: IORef[SRules]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, rules,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'rules'))  #181 (line in Coconut source)


#: type Rules a
#: -- defines rules
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #186 (line in Coconut source)
if TYPE_CHECKING:  #186 (line in Coconut source)
    Rules = _coconut.TypeAliasType("Rules", 'ReaderT[RulesEnv, IO, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    Rules = _coconut_type_alias('Rules', 'ReaderT[RulesEnv, IO, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #186 (line in Coconut source)



def _add_builtin(allow: bool, old: frozendict[type, BuiltinRule], new: frozendict[type, BuiltinRule]) -> frozendict:  #189 (line in Coconut source)
    twice = [] if allow else [tp for tp in new if tp in old]  #190 (line in Coconut source)
    if twice:  #191 (line in Coconut source)
        tp = twice[0]  #192 (line in Coconut source)
        raise errorRuleDefinedMultipleTimes(tp.__name__, [old[tp].location, new[tp].location])  #193 (line in Coconut source)
    return old | new  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_builtin)  #189 (line in Coconut source)


def _joined(opts: ShakeOptions, a: SRules, b: SRules) -> SRules:  #197 (line in Coconut source)
    return SRules(  #197 (line in Coconut source)
        a.actions + b.actions,  #198 (line in Coconut source)
        _add_builtin(opts.shakeAllowRedefineRules, a.builtinRules, b.builtinRules) if b.builtinRules else a.builtinRules,  #199 (line in Coconut source)
        a.userRules | {tp: a.userRules.get(tp, ()) + rules for tp, rules in b.userRules.items()},  #200 (line in Coconut source)
        a.targets + b.targets,  #201 (line in Coconut source)
        a.helpSuffix + b.helpSuffix)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #197 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def newRules(rules: SRules) -> Rules[Unit]:  #206 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: modifyIORef(env.rules, lambda old: _joined(env.opts, old, rules)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newRules)  #206 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def modifyRulesScoped(func: _coconut.typing.Callable[[SRules], SRules], rules: Rules[_coconut_typevar_A_3]) -> Rules[_coconut_typevar_A_3]:  #210 (line in Coconut source)
    """rules, with everything that they add changed by func."""  #211 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: (bind)(newIORef(SRules()), (lambda added: (bind)(rules.__local__(lambda e: e._replace(rules=added)).action(env),  #212 (line in Coconut source)
        (lambda x:  #213 (line in Coconut source)
        (seqM)(  #215 (line in Coconut source)
        (bind)(readIORef(added),  #213 (line in Coconut source)
            (lambda new: modifyIORef(env.rules, lambda old: _joined(env.opts, old, func(new))))),  #214 (line in Coconut source)
        pure(x)))))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyRulesScoped)  #210 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def runRules(opts: ShakeOptions, rules: Rules[T.Any]) -> IO[SRules]:  #219 (line in Coconut source)
    """
    runRules :: ShakeOptions -> Rules () -> IO (SRules [])
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newIORef(SRules()), (lambda ref: (seqM)(runReaderT(rules, RulesEnv(opts, ref)), readIORef(ref))))  #223 (line in Coconut source)


#: getShakeOptionsRules :: Rules ShakeOptions
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRules)  #219 (line in Coconut source)


getShakeOptionsRules: Rules[ShakeOptions] = asks(((lambda _coconut_obj: _coconut_obj.opts) if TYPE_CHECKING else _coconut.operator.attrgetter("opts")))  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def ruleLocation() -> str:  #230 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("<unknown>", prettySrcLoc, _called_from("prelude.Development.Shake"))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ruleLocation)  #230 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def addBuiltinRuleEx(  #233 (line in Coconut source)
    tp: type,  #234 (line in Coconut source)
    binary: BinaryOp,  #235 (line in Coconut source)
    lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]],  #236 (line in Coconut source)
    identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]],  #237 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]],  #238 (line in Coconut source)
    ) -> Rules[Unit]:  #239 (line in Coconut source)
    """
    addBuiltinRuleEx :: (RuleResult key ~ value, ...) => BuiltinLint key value -> BuiltinIdentity key value -> BuiltinRun key value -> Rules ()
    -- addBuiltinRule, given how to keep keys of type tp
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(addBuiltinRuleAt)(ruleLocation(), tp, binary, lint, identity, run)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuiltinRuleEx)  #233 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def addBuiltinRuleAt(  #247 (line in Coconut source)
    location: str,  #248 (line in Coconut source)
    tp: type,  #249 (line in Coconut source)
    binary: BinaryOp,  #250 (line in Coconut source)
    lint: _coconut.typing.Callable[[T.Any, T.Any], IO[Maybe[str]]],  #251 (line in Coconut source)
    identity: _coconut.typing.Callable[[T.Any, T.Any], Maybe[bytes]],  #252 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any, Maybe[bytes], RunMode], Action[RunResult[T.Any]]],  #253 (line in Coconut source)
    ) -> Rules[Unit]:  #254 (line in Coconut source)
    """addBuiltinRuleEx, for a rule that something else defines."""  #255 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(builtinRules=frozendict({tp: BuiltinRule(lint, identity, run, binary, 0, location)})))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBuiltinRuleAt)  #247 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def noLint(key: T.Any, value: T.Any) -> IO[Maybe[str]]:  #259 (line in Coconut source)
    """
    noLint :: BuiltinLint key value
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLint)  #259 (line in Coconut source)


def noIdentity(key: T.Any, value: T.Any) -> Maybe[bytes]:  #266 (line in Coconut source)
    """
    noIdentity :: BuiltinIdentity key value
    """  #269 (line in Coconut source)
    return nothing  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noIdentity)  #266 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def addUserRule(rule: T.Any) -> Rules[Unit]:  #273 (line in Coconut source)
    """
    addUserRule :: Typeable a => a -> Rules ()
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(userRules=frozendict({type(rule): (One(rule),)})))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUserRule)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def _wrapping(wrap: _coconut.typing.Callable[[UserRule], UserRule], rules: SRules) -> SRules:  #280 (line in Coconut source)
    return _coconut_tail_call_of(rules._replace)(  #280 (line in Coconut source)
        userRules=frozendict({tp: (wrap(Unordered(inside)),) for tp, inside in rules.userRules.items()}))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapping)  #280 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def priority(level: float, rules: Rules[_coconut_typevar_A_4]) -> Rules[_coconut_typevar_A_4]:  #285 (line in Coconut source)
    """
    priority :: Double -> Rules a -> Rules a
    -- when more than one rule matches, the ones with the greatest priority
    --  count. It's 1 by default, and 0.5 for patterns that aren't just names.
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut_partial(_wrapping, _coconut_partial(Priority, level)), rules)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(priority)  #285 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def alternatives(rules: Rules[_coconut_typevar_A_5]) -> Rules[_coconut_typevar_A_5]:  #294 (line in Coconut source)
    """
    alternatives :: Rules a -> Rules a
    -- when more than one of rules matches, the first counts
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut_partial(_wrapping, Alternative), rules)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternatives)  #294 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def versioned(version: int, rules: Rules[_coconut_typevar_A_6]) -> Rules[_coconut_typevar_A_6]:  #302 (line in Coconut source)
    """
    versioned :: Int -> Rules a -> Rules a
    -- changing the version is a way to run rules again after changing what
    --  they do
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)((lambda new: _wrapping(_coconut_partial(Versioned, version), new)._replace(builtinRules=frozendict({  #308 (line in Coconut source)
        tp: rule._replace(version=version) for tp, rule in new.builtinRules.items()})))  #309 (line in Coconut source)
        , rules)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versioned)  #302 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def action(act: Action[T.Any]) -> Rules[Unit]:  #313 (line in Coconut source)
    """
    action :: Action a -> Rules ()
    -- something to do in every build
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(actions=(act,)))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(action)  #313 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def withoutActions(rules: Rules[_coconut_typevar_A_7]) -> Rules[_coconut_typevar_A_7]:  #321 (line in Coconut source)
    """
    withoutActions :: Rules a -> Rules a
    -- rules without what they want (or any other action)
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut.operator.methodcaller("_replace", actions=()), rules)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutActions)  #321 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def addTarget(name: str) -> Rules[Unit]:  #329 (line in Coconut source)
    """
    addTarget :: String -> Rules ()
    -- adds a name to the targets that --help lists
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(targets=(Target(name),)))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTarget)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def withTargetDocs(docs: str, rules: Rules[Unit]) -> Rules[Unit]:  #337 (line in Coconut source)
    """
    withTargetDocs :: String -> Rules () -> Rules ()
    -- says what the targets in rules are, for --help
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(lambda new: new._replace(targets=tuple(  #342 (line in Coconut source)
        (Target(target.name, Just(maybe(docs, ident, target.documentation))) for target in new.targets)))  #343 (line in Coconut source)
        , rules)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTargetDocs)  #337 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def withoutTargets(rules: Rules[_coconut_typevar_A_8]) -> Rules[_coconut_typevar_A_8]:  #347 (line in Coconut source)
    """
    withoutTargets :: Rules a -> Rules a
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(modifyRulesScoped)(_coconut.operator.methodcaller("_replace", targets=()), rules)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutTargets)  #347 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def addHelpSuffix(text: str) -> Rules[Unit]:  #354 (line in Coconut source)
    """
    addHelpSuffix :: String -> Rules ()
    -- a line for the end of --help
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(newRules)(SRules(helpSuffix=(text,)))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHelpSuffix)  #354 (line in Coconut source)


if TYPE_CHECKING:  #362 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    def _matches(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], version: int, level: Maybe[float], rule: UserRule) -> T.List[T.Any]:  #362 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #362 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], version: int, level: Maybe[float], rule: UserRule) -> None:  #362 (line in Coconut source)
        if _coconut.isinstance(rule, One) or _coconut.isinstance(rule, Unordered) or _coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative) or _coconut.isinstance(rule, Versioned):  #362 (line in Coconut source)
            pass  #362 (line in Coconut source)
        else:  #362 (line in Coconut source)
            _coconut.match_must_be_total(rule)  #362 (line in Coconut source)

else:  #362 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    @_coconut_match_params('4 test, version, level, rule', {"test": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "version": 'int', "level": 'Maybe[float]', "rule": 'UserRule', "return": 'T.List[T.Any]'})  # (each match with its priority and its version, and the rule itself)  #363 (line in Coconut source)
    def _matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #362 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #362 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #362 (line in Coconut source)
        while True:  #362 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #362 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #362 (line in Coconut source)

            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #362 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #362 (line in Coconut source)
            if not _coconut_match_check_0:  #365 (line in Coconut source)
                if TYPE_CHECKING:  #365 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_rule = _coconut_sentinel  #365 (line in Coconut source)
                    test = _coconut_sentinel  #365 (line in Coconut source)
                    version = _coconut_sentinel  #365 (line in Coconut source)
                    level = _coconut_sentinel  #365 (line in Coconut source)
                    rule = _coconut_sentinel  #365 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #365 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #365 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #365 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #365 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3]  #365 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, One):  #365 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is One and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, One, 'One', 1)  #365 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #365 (line in Coconut source)
                            _coconut_match_set_name_rule = _coconut_match_temp_1[0]  #365 (line in Coconut source)
                            if not _coconut_match_kwargs:  #365 (line in Coconut source)
                                _coconut_match_check_0 = True  #365 (line in Coconut source)
                if _coconut_match_check_0:  #365 (line in Coconut source)
                    test = _coconut_match_set_name_test  #365 (line in Coconut source)
                    version = _coconut_match_set_name_version  #365 (line in Coconut source)
                    level = _coconut_match_set_name_level  #365 (line in Coconut source)
                    rule = _coconut_match_set_name_rule  #365 (line in Coconut source)

                    return [(fromMaybe(1.0, level), version, rule, x) for x in maybeToList(test(rule))]  #366 (line in Coconut source)

            if not _coconut_match_check_0:  #367 (line in Coconut source)
                if TYPE_CHECKING:  #367 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_sentinel  #367 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #367 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_sentinel  #367 (line in Coconut source)
                    _coconut_match_set_name_rules = _coconut_sentinel  #367 (line in Coconut source)
                    test = _coconut_sentinel  #367 (line in Coconut source)
                    version = _coconut_sentinel  #367 (line in Coconut source)
                    level = _coconut_sentinel  #367 (line in Coconut source)
                    rules = _coconut_sentinel  #367 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #367 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #367 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #367 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #367 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3]  #367 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Unordered):  #367 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Unordered and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Unordered, 'Unordered', 1)  #367 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #367 (line in Coconut source)
                            _coconut_match_set_name_rules = _coconut_match_temp_3[0]  #367 (line in Coconut source)
                            if not _coconut_match_kwargs:  #367 (line in Coconut source)
                                _coconut_match_check_0 = True  #367 (line in Coconut source)
                if _coconut_match_check_0:  #367 (line in Coconut source)
                    test = _coconut_match_set_name_test  #367 (line in Coconut source)
                    version = _coconut_match_set_name_version  #367 (line in Coconut source)
                    level = _coconut_match_set_name_level  #367 (line in Coconut source)
                    rules = _coconut_match_set_name_rules  #367 (line in Coconut source)

                    return [found for rule in rules for found in _matches(test, version, level, rule)]  #368 (line in Coconut source)

            if not _coconut_match_check_0:  #369 (line in Coconut source)
                if TYPE_CHECKING:  #369 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #369 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_own = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_sentinel  #369 (line in Coconut source)
                    test = _coconut_sentinel  #369 (line in Coconut source)
                    version = _coconut_sentinel  #369 (line in Coconut source)
                    level = _coconut_sentinel  #369 (line in Coconut source)
                    own = _coconut_sentinel  #369 (line in Coconut source)
                    inside = _coconut_sentinel  #369 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #369 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #369 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #369 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #369 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Priority):  #369 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Priority and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Priority, 'Priority', 2)  #369 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #369 (line in Coconut source)
                            _coconut_match_set_name_own = _coconut_match_temp_5[0]  #369 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_5[1]  #369 (line in Coconut source)
                            if not _coconut_match_kwargs:  #369 (line in Coconut source)
                                _coconut_match_check_0 = True  #369 (line in Coconut source)
                if _coconut_match_check_0:  #369 (line in Coconut source)
                    test = _coconut_match_set_name_test  #369 (line in Coconut source)
                    version = _coconut_match_set_name_version  #369 (line in Coconut source)
                    level = _coconut_match_set_name_level  #369 (line in Coconut source)
                    own = _coconut_match_set_name_own  #369 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #369 (line in Coconut source)

                    try:  #369 (line in Coconut source)
                        _coconut_tre_check_0 = _matches is _coconut_recursive_func_0  #369 (line in Coconut source)
                    except _coconut.NameError:  #369 (line in Coconut source)
                        _coconut_tre_check_0 = False  #369 (line in Coconut source)
                    if _coconut_tre_check_0:  #369 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(test, version, Just(fromMaybe(own, level)), inside)  #369 (line in Coconut source)
                        continue  #369 (line in Coconut source)
                    else:  #369 (line in Coconut source)
                        return _coconut_tail_call_of(_matches)(test, version, Just(fromMaybe(own, level)), inside)  #369 (line in Coconut source)


            if not _coconut_match_check_0:  #370 (line in Coconut source)
                if TYPE_CHECKING:  #370 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_sentinel  #370 (line in Coconut source)
                    test = _coconut_sentinel  #370 (line in Coconut source)
                    version = _coconut_sentinel  #370 (line in Coconut source)
                    level = _coconut_sentinel  #370 (line in Coconut source)
                    inside = _coconut_sentinel  #370 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("version" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #370 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #370 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[1]  #370 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #370 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3]  #370 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Alternative):  #370 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Alternative and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Alternative, 'Alternative', 1)  #370 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #370 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_7[0]  #370 (line in Coconut source)
                            if not _coconut_match_kwargs:  #370 (line in Coconut source)
                                _coconut_match_check_0 = True  #370 (line in Coconut source)
                if _coconut_match_check_0:  #370 (line in Coconut source)
                    test = _coconut_match_set_name_test  #370 (line in Coconut source)
                    version = _coconut_match_set_name_version  #370 (line in Coconut source)
                    level = _coconut_match_set_name_level  #370 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #370 (line in Coconut source)

                    return _matches(test, version, level, inside)[:1]  #370 (line in Coconut source)

            if not _coconut_match_check_0:  #371 (line in Coconut source)
                if TYPE_CHECKING:  #371 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #371 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_sentinel  #371 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_sentinel  #371 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #371 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_sentinel  #371 (line in Coconut source)
                    test = _coconut_sentinel  #371 (line in Coconut source)
                    level = _coconut_sentinel  #371 (line in Coconut source)
                    version = _coconut_sentinel  #371 (line in Coconut source)
                    inside = _coconut_sentinel  #371 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("test" not in _coconut_match_kwargs) and ("level" not in _coconut_match_kwargs):  #371 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[0]  #371 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[2]  #371 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[3]  #371 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Versioned):  #371 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Versioned and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Versioned, 'Versioned', 2)  #371 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #371 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_9[0]  #371 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_9[1]  #371 (line in Coconut source)
                            if not _coconut_match_kwargs:  #371 (line in Coconut source)
                                _coconut_match_check_0 = True  #371 (line in Coconut source)
                if _coconut_match_check_0:  #371 (line in Coconut source)
                    test = _coconut_match_set_name_test  #371 (line in Coconut source)
                    level = _coconut_match_set_name_level  #371 (line in Coconut source)
                    version = _coconut_match_set_name_version  #371 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #371 (line in Coconut source)

                    try:  #371 (line in Coconut source)
                        _coconut_tre_check_0 = _matches is _coconut_recursive_func_0  #371 (line in Coconut source)
                    except _coconut.NameError:  #371 (line in Coconut source)
                        _coconut_tre_check_0 = False  #371 (line in Coconut source)
                    if _coconut_tre_check_0:  #371 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(test, version, level, inside)  #371 (line in Coconut source)
                        continue  #371 (line in Coconut source)
                    else:  #371 (line in Coconut source)
                        return _coconut_tail_call_of(_matches)(test, version, level, inside)  #371 (line in Coconut source)




            if _coconut_match_check_0 is False:  #362 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _matches:', _coconut_match_args, _coconut_match_kwargs)  #362 (line in Coconut source)
            return None  #362 (line in Coconut source)

    _coconut_recursive_func_0 = _matches  #362 (line in Coconut source)



if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def _is_versioned(rule: UserRule) -> bool:  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(rule: UserRule) -> None:  #374 (line in Coconut source)
        if _coconut.isinstance(rule, Versioned) or _coconut.isinstance(rule, Unordered) or _coconut.isinstance(rule, Priority) or _coconut.isinstance(rule, Alternative) or _coconut.isinstance(rule, One):  #374 (line in Coconut source)
            pass  #374 (line in Coconut source)
        else:  #374 (line in Coconut source)
            _coconut.match_must_be_total(rule)  #374 (line in Coconut source)

else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('1 rule', {"rule": 'UserRule', "return": 'bool'})  #375 (line in Coconut source)
    def _is_versioned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #374 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #374 (line in Coconut source)
        while True:  #374 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #374 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #374 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
            if not _coconut_match_check_1:  #376 (line in Coconut source)
                if TYPE_CHECKING:  #376 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_sentinel  #376 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_sentinel  #376 (line in Coconut source)
                    version = _coconut_sentinel  #376 (line in Coconut source)
                    inside = _coconut_sentinel  #376 (line in Coconut source)
                if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #376 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Versioned):  #376 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Versioned and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Versioned, 'Versioned', 2)  #376 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #376 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_11[0]  #376 (line in Coconut source)
                            _coconut_match_set_name_inside = _coconut_match_temp_11[1]  #376 (line in Coconut source)
                            if not _coconut_match_kwargs:  #376 (line in Coconut source)
                                _coconut_match_check_1 = True  #376 (line in Coconut source)
                if _coconut_match_check_1:  #376 (line in Coconut source)
                    version = _coconut_match_set_name_version  #376 (line in Coconut source)
                    inside = _coconut_match_set_name_inside  #376 (line in Coconut source)

                    if TYPE_CHECKING:  #376 (line in Coconut source)
                        return version != 0 or _is_versioned(inside)  #376 (line in Coconut source)
                    else:  #376 (line in Coconut source)
                        _coconut_tail_operand_0 = version != 0  #376 (line in Coconut source)
                        if _coconut_tail_operand_0:  #376 (line in Coconut source)
                            return _coconut_tail_operand_0  #376 (line in Coconut source)
                        try:  #376 (line in Coconut source)
                            _coconut_tre_check_0 = _is_versioned is _coconut_recursive_func_1  #376 (line in Coconut source)
                        except _coconut.NameError:  #376 (line in Coconut source)
                            _coconut_tre_check_0 = False  #376 (line in Coconut source)
                        if _coconut_tre_check_0:  #376 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(inside)  #376 (line in Coconut source)
                            continue  #376 (line in Coconut source)
                        else:  #376 (line in Coconut source)
                            return _coconut_tail_call_of(_is_versioned)(inside)  #376 (line in Coconut source)


            if not _coconut_match_check_1:  #377 (line in Coconut source)
                if TYPE_CHECKING:  #377 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                    _coconut_match_set_name_rules = _coconut_sentinel  #377 (line in Coconut source)
                    rules = _coconut_sentinel  #377 (line in Coconut source)
                if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #377 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Unordered):  #377 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Unordered and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Unordered, 'Unordered', 1)  #377 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #377 (line in Coconut source)
                            _coconut_match_set_name_rules = _coconut_match_temp_13[0]  #377 (line in Coconut source)
                            if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                _coconut_match_check_1 = True  #377 (line in Coconut source)
                if _coconut_match_check_1:  #377 (line in Coconut source)
                    rules = _coconut_match_set_name_rules  #377 (line in Coconut source)

                    return any(map(_is_versioned, rules))  #377 (line in Coconut source)

            if not _coconut_match_check_1:  #378 (line in Coconut source)
                if TYPE_CHECKING:  #378 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #378 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_sentinel  #378 (line in Coconut source)
                    _coconut_match_set_name_inside = _coconut_sentinel  #378 (line in Coconut source)
                    inside = _coconut_sentinel  #378 (line in Coconut source)
                if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #378 (line in Coconut source)
                    if not _coconut_match_kwargs:  #378 (line in Coconut source)
                        _coconut_match_check_1 = True  #378 (line in Coconut source)
                if _coconut_match_check_1:  #378 (line in Coconut source)
                    _coconut_match_check_1 = False  #378 (line in Coconut source)
                    if not _coconut_match_check_1:  #378 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Priority):  #378 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Priority and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, Priority, 'Priority', 2)  #378 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #378 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut_match_temp_15[1]  #378 (line in Coconut source)
                                _coconut_match_check_1 = True  #378 (line in Coconut source)
                        if _coconut_match_check_1:  #378 (line in Coconut source)
                            inside = _coconut_match_set_name_inside  #378 (line in Coconut source)

                    if not _coconut_match_check_1:  #378 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14  #378 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Alternative):  #378 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Alternative and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, Alternative, 'Alternative', 1)  #378 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #378 (line in Coconut source)
                                _coconut_match_set_name_inside = _coconut_match_temp_17[0]  #378 (line in Coconut source)
                                _coconut_match_check_1 = True  #378 (line in Coconut source)
                        if _coconut_match_check_1:  #378 (line in Coconut source)
                            inside = _coconut_match_set_name_inside  #378 (line in Coconut source)


                if _coconut_match_check_1:  #378 (line in Coconut source)

                    try:  #378 (line in Coconut source)
                        _coconut_tre_check_0 = _is_versioned is _coconut_recursive_func_1  #378 (line in Coconut source)
                    except _coconut.NameError:  #378 (line in Coconut source)
                        _coconut_tre_check_0 = False  #378 (line in Coconut source)
                    if _coconut_tre_check_0:  #378 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(inside)  #378 (line in Coconut source)
                        continue  #378 (line in Coconut source)
                    else:  #378 (line in Coconut source)
                        return _coconut_tail_call_of(_is_versioned)(inside)  #378 (line in Coconut source)


            if not _coconut_match_check_1:  #379 (line in Coconut source)
                if TYPE_CHECKING:  #379 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #379 (line in Coconut source)
                if _coconut_match_args_len == 1:  #379 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #379 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, One):  #379 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is One and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, One, 'One', 1)  #379 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #379 (line in Coconut source)
                            if not _coconut_match_kwargs:  #379 (line in Coconut source)
                                _coconut_match_check_1 = True  #379 (line in Coconut source)
                if _coconut_match_check_1:  #379 (line in Coconut source)

                    return False  #379 (line in Coconut source)



            if _coconut_match_check_1 is False:  #374 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _is_versioned:', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
            return None  #374 (line in Coconut source)

    _coconut_recursive_func_1 = _is_versioned  #374 (line in Coconut source)



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #382 (line in Coconut source)
if TYPE_CHECKING:  #382 (line in Coconut source)
    class _coconut_data_fields_UserRules(_coconut.typing.Tuple['T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]', 'bool', 'BaseException'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #382 (line in Coconut source)
        __match_args__ = ('matches', 'versioned', 'problem')  #382 (line in Coconut source)
        def __new__(cls, matches: 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]', versioned: 'bool', problem: 'BaseException'):  #382 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def matches(self) -> 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def versioned(self) -> 'bool':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
        @_coconut.property  #382 (line in Coconut source)
        def problem(self) -> 'BaseException':  #382 (line in Coconut source)
            raise _coconut.NotImplementedError()  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    class _coconut_data_fields_UserRules(_coconut.typing.NamedTuple("UserRules", [("matches", 'T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]'), ("versioned", 'bool'), ("problem", 'BaseException')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #382 (line in Coconut source)
        __slots__ = ()  #382 (line in Coconut source)
class UserRules(_coconut_data_fields_UserRules[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #382 (line in Coconut source)
    """What the rules that match a key give, with their versions, and an exception for if that isn't just one."""  #383 (line in Coconut source)

    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('matches', 'versioned', 'problem')  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        matches: T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_9])]  #382 (line in Coconut source)
        versioned: bool  #382 (line in Coconut source)
        problem: BaseException  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matches, versioned, problem,) = _coconut.data_field_getters(3)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)

    def isVersion(self, version: int) -> bool:  #385 (line in Coconut source)
        """Whether something that was made by a rule with this version is still right."""  #386 (line in Coconut source)
        return (version == 0 and not (self.versioned and self.matches)) or [version,] == [v for v, _ in self.matches]  #387 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matches', 'versioned', 'problem'))  #387 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #390 (line in Coconut source)
def getUserRules(tp: type, key: T.Any, name: _coconut.typing.Callable[[T.Any], str], test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_10]]) -> Action[UserRules[_coconut_typevar_A_10]]:  #390 (line in Coconut source)
    """
    getUserRuleInternal :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Maybe Ver, [(Int, b)], SomeException)
    -- the rules of type tp with the greatest priority for which test gives
    --  something
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: pure(_best_rules(env.shared.rules.userRules.get(tp, ()), key, name, test))))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRules)  #390 (line in Coconut source)


def _best_rules(  #399 (line in Coconut source)
    rules: T.Tuple[UserRule, ...], key: T.Any, name: _coconut.typing.Callable[[T.Any], str], test: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]  #400 (line in Coconut source)
    ) -> UserRules:  #401 (line in Coconut source)
    _coconut_where_found_0 = _matches(test, 0, nothing, Unordered(rules))  #407 (line in Coconut source)
    _coconut_where_level_0 = max((found_level for found_level, _, _, _ in _coconut_where_found_0), default=1.0)  #408 (line in Coconut source)
    _coconut_where_best_0 = [match_ for match_ in _coconut_where_found_0 if match_[0] == _coconut_where_level_0]  #409 (line in Coconut source)


    return UserRules(  #402 (line in Coconut source)
        [(version, x) for _, version, _, x in _coconut_where_best_0],  #403 (line in Coconut source)
        any(map(_is_versioned, rules)),  #404 (line in Coconut source)
        errorMultipleRulesMatch(type(key).__name__, showKey(key), [Just(name(rule)) for _, _, rule, _ in _coconut_where_best_0]))  #405 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_rules)  #399 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def getUserRuleList(tp: type, test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_11]]) -> Action[T.List[(_coconut.typing.Tuple[int, _coconut_typevar_A_11])]]:  #412 (line in Coconut source)
    """
    getUserRuleList :: Typeable a => (a -> Maybe b) -> Action [(Int, b)]
    -- what the rules of type tp give, with their versions
    """  #416 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.matches) if TYPE_CHECKING else _coconut.operator.attrgetter("matches")), getUserRules(tp, (), (lambda _: ""), test))  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleList)  #412 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #420 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def getUserRuleMaybe(tp: type, key: T.Any, name: _coconut.typing.Callable[[T.Any], str], test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_12]]) -> Action[Maybe[(_coconut.typing.Tuple[int, _coconut_typevar_A_12])]]:  #420 (line in Coconut source)
    """
    getUserRuleMaybe :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Maybe (Int, b))
    -- the one that matches, if any does; it's an error if more do
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(tp, key, name, test), (lambda rules: _at_most_one(rules.problem, rules.matches)))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleMaybe)  #420 (line in Coconut source)


if TYPE_CHECKING:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    def _at_most_one(problem: BaseException, matches: T.List[(_coconut.typing.Tuple[int, T.Any])]) -> Action[Maybe[(_coconut.typing.Tuple[int, T.Any])]]:  #428 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    @_coconut_match_params('2 problem, matches', {"problem": 'BaseException', "matches": 'T.List[(_coconut.typing.Tuple[int, T.Any])]', "return": 'Action[Maybe[(_coconut.typing.Tuple[int, T.Any])]]'})  #429 (line in Coconut source)
    def _at_most_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #428 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #428 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #428 (line in Coconut source)

        if TYPE_CHECKING:  #428 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #428 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #428 (line in Coconut source)
        if not _coconut_match_check_2:  #430 (line in Coconut source)
            if _coconut_match_args_len == 2:  #430 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #430 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 0):  #430 (line in Coconut source)
                    if not _coconut_match_kwargs:  #430 (line in Coconut source)
                        _coconut_match_check_2 = True  #430 (line in Coconut source)
            if _coconut_match_check_2:  #430 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #430 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _at_most_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #430 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #430 (line in Coconut source)

        if not _coconut_match_check_2:  #431 (line in Coconut source)
            if TYPE_CHECKING:  #431 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #431 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #431 (line in Coconut source)
                found = _coconut_sentinel  #431 (line in Coconut source)
            if _coconut_match_args_len == 2:  #431 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #431 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 1):  #431 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_21[0]  #431 (line in Coconut source)
                    if not _coconut_match_kwargs:  #431 (line in Coconut source)
                        _coconut_match_check_2 = True  #431 (line in Coconut source)
            if _coconut_match_check_2:  #431 (line in Coconut source)
                found = _coconut_match_set_name_found  #431 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #431 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _at_most_one:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #431 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Just(found))  #431 (line in Coconut source)

        if not _coconut_match_check_2:  #432 (line in Coconut source)
            if TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #432 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_sentinel  #432 (line in Coconut source)
                problem = _coconut_sentinel  #432 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("problem" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_args[0]  #432 (line in Coconut source)
                if not _coconut_match_kwargs:  #432 (line in Coconut source)
                    _coconut_match_check_2 = True  #432 (line in Coconut source)
            if _coconut_match_check_2:  #432 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #432 (line in Coconut source)

                return _coconut_tail_call_of(throwAction)(problem)  #432 (line in Coconut source)



        if _coconut_match_check_2 is False:  #428 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _at_most_one:', _coconut_match_args, _coconut_match_kwargs)  #428 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #435 (line in Coconut source)

@_coconut_tco  #435 (line in Coconut source)
def getUserRuleOne(tp: type, key: T.Any, name: _coconut.typing.Callable[[T.Any], str], test: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_A_13]]) -> Action[(_coconut.typing.Tuple[int, _coconut_typevar_A_13])]:  #435 (line in Coconut source)
    """
    getUserRuleOne :: (ShakeValue key, Typeable a) => key -> (a -> Maybe String) -> (a -> Maybe b) -> Action (Int, b)
    -- the one that matches; it's an error if none or more do
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getUserRules(tp, key, name, test),  #440 (line in Coconut source)
        (lambda rules: pure(rules.matches[0]) if len(rules.matches) == 1 else throwAction(rules.problem)))  #441 (line in Coconut source)


# The environment of an action:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserRuleOne)  #435 (line in Coconut source)


class Local(_coconut.typing.NamedTuple("Local", [("depends", 'T.Any'), ("discount", 'float'), ("traces", 'T.Tuple[Trace, ...]'), ("allows", 'T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]'), ("reads", 'T.Tuple[T.Any, ...]'), ("writes", 'T.Tuple[T.Any, ...]'), ("produces", 'T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]'), ("history", 'bool')])):  #448 (line in Coconut source)
    """What an action has done."""  #463 (line in Coconut source)


    __slots__ = ()  #448 (line in Coconut source)
    _coconut_is_data = True  #448 (line in Coconut source)
    __match_args__ = ('depends', 'discount', 'traces', 'allows', 'reads', 'writes', 'produces', 'history')  #448 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #448 (line in Coconut source)
    def __eq__(self, other):  #448 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #448 (line in Coconut source)
    def __hash__(self):  #448 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #448 (line in Coconut source)
    if not TYPE_CHECKING:  #448 (line in Coconut source)
        depends: T.Any  #448 (line in Coconut source)
        discount: float  #448 (line in Coconut source)
        traces: T.Tuple[Trace, ...]  #448 (line in Coconut source)
        allows: T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]  #448 (line in Coconut source)
        reads: T.Tuple[T.Any, ...]  #448 (line in Coconut source)
        writes: T.Tuple[T.Any, ...]  #448 (line in Coconut source)
        produces: T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]  #448 (line in Coconut source)
        history: bool  #448 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #448 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #448 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #448 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #448 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #448 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (depends, discount, traces, allows, reads, writes, produces, history,) = _coconut.data_field_getters(8)  #448 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #448 (line in Coconut source)
    def __new__(cls,  #448 (line in Coconut source)
        depends: T.Any=(),  #450 (line in Coconut source)
        discount: float=0.0,  #452 (line in Coconut source)
        traces: T.Tuple[Trace, ...]=(),  #453 (line in Coconut source)
        allows: T.Tuple[_coconut.typing.Callable[[T.Any], bool], ...]=(),  #455 (line in Coconut source)
        reads: T.Tuple[T.Any, ...]=(),  #456 (line in Coconut source)
        writes: T.Tuple[T.Any, ...]=(),  #457 (line in Coconut source)
        produces: T.Tuple[(_coconut.typing.Tuple[bool, str]), ...]=(),  #459 (line in Coconut source)
        history: bool=True):  #461 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (depends, discount, traces, allows, reads, writes, produces, history))  #448 (line in Coconut source)
    if not TYPE_CHECKING:  #448 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #448 (line in Coconut source)
        _field_defaults = {"depends": __new__.__defaults__[0], "discount": __new__.__defaults__[1], "traces": __new__.__defaults__[2], "allows": __new__.__defaults__[3], "reads": __new__.__defaults__[4], "writes": __new__.__defaults__[5], "produces": __new__.__defaults__[6], "history": __new__.__defaults__[7]}  #448 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('depends', 'discount', 'traces', 'allows', 'reads', 'writes', 'produces', 'history'))  #448 (line in Coconut source)

class Stack(_coconut.typing.NamedTuple("Stack", [("entry", 'Entry'), ("parent", '_coconut.typing.Optional[Stack]')])):  #466 (line in Coconut source)
    """What's being built, and what for."""  #467 (line in Coconut source)


    __slots__ = ()  #466 (line in Coconut source)
    _coconut_is_data = True  #466 (line in Coconut source)
    __match_args__ = ('entry', 'parent')  #466 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #466 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #466 (line in Coconut source)
    def __eq__(self, other):  #466 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #466 (line in Coconut source)
    def __hash__(self):  #466 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #466 (line in Coconut source)
    if not TYPE_CHECKING:  #466 (line in Coconut source)
        entry: Entry  #466 (line in Coconut source)
        parent: _coconut.typing.Optional[Stack]  #466 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #466 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #466 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #466 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #466 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #466 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entry, parent,) = _coconut.data_field_getters(2)  #466 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #466 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entry', 'parent'))  #466 (line in Coconut source)

class Database(_coconut.typing.NamedTuple("Database", [("entries", 'T.Dict[T.Any, Entry]'), ("numbers", 'T.Iterator[int]'), ("kinds", 'T.Dict[type, int]'), ("storage", 'Storage')])):  #470 (line in Coconut source)
    """Every key that was ever needed."""  #471 (line in Coconut source)


    __slots__ = ()  #470 (line in Coconut source)
    _coconut_is_data = True  #470 (line in Coconut source)
    __match_args__ = ('entries', 'numbers', 'kinds', 'storage')  #470 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #470 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #470 (line in Coconut source)
    def __eq__(self, other):  #470 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #470 (line in Coconut source)
    def __hash__(self):  #470 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #470 (line in Coconut source)
    if not TYPE_CHECKING:  #470 (line in Coconut source)
        entries: T.Dict[T.Any, Entry]  #470 (line in Coconut source)
        numbers: T.Iterator[int]  #470 (line in Coconut source)
        kinds: T.Dict[type, int]  #470 (line in Coconut source)
        storage: Storage  #470 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #470 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #470 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #470 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #470 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #470 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, numbers, kinds, storage,) = _coconut.data_field_getters(4)  #470 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #470 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'numbers', 'kinds', 'storage'))  #470 (line in Coconut source)

class Global(_coconut.typing.NamedTuple("Global", [("opts", 'ShakeOptions'), ("database", 'Database'), ("pool", 'Pool'), ("rules", 'SRules'), ("output", '_coconut.typing.Callable[[Verbosity, str], IO[Unit]]'), ("diagnostic", '_coconut.typing.Callable[[_coconut.typing.Callable[[], str]], IO[Unit]]'), ("time", '_coconut.typing.Callable[[], float]'), ("finished", '_coconut.typing.Callable[[T.Any], Action[Unit]]'), ("after", 'IORef[T.Tuple[IO[T.Any], ...]]'), ("absent", 'IORef[T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]]'), ("cleanup", 'InternalState'), ("progress", 'IO[T.Any]'), ("step", 'int'), ("oneShot", 'bool')])):  #474 (line in Coconut source)
    """What all of the actions in a build share."""  #494 (line in Coconut source)


    __slots__ = ()  #474 (line in Coconut source)
    _coconut_is_data = True  #474 (line in Coconut source)
    __match_args__ = ('opts', 'database', 'pool', 'rules', 'output', 'diagnostic', 'time', 'finished', 'after', 'absent', 'cleanup', 'progress', 'step', 'oneShot')  #474 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #474 (line in Coconut source)
    def __eq__(self, other):  #474 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #474 (line in Coconut source)
    def __hash__(self):  #474 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #474 (line in Coconut source)
    if not TYPE_CHECKING:  #474 (line in Coconut source)
        opts: ShakeOptions  #474 (line in Coconut source)
        database: Database  #474 (line in Coconut source)
        pool: Pool  #474 (line in Coconut source)
        rules: SRules  #474 (line in Coconut source)
        output: _coconut.typing.Callable[[Verbosity, str], IO[Unit]]  #474 (line in Coconut source)
        diagnostic: _coconut.typing.Callable[[_coconut.typing.Callable[[], str]], IO[Unit]]  #474 (line in Coconut source)
        time: _coconut.typing.Callable[[], float]  #474 (line in Coconut source)
        finished: _coconut.typing.Callable[[T.Any], Action[Unit]]  #474 (line in Coconut source)
        after: IORef[T.Tuple[IO[T.Any], ...]]  #474 (line in Coconut source)
        absent: IORef[T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]]  #474 (line in Coconut source)
        cleanup: InternalState  #474 (line in Coconut source)
        progress: IO[T.Any]  #474 (line in Coconut source)
        step: int  #474 (line in Coconut source)
        oneShot: bool  #474 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #474 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #474 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #474 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #474 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #474 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opts, database, pool, rules, output, diagnostic, time, finished, after, absent, cleanup, progress, step, oneShot,) = _coconut.data_field_getters(14)  #474 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #474 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opts', 'database', 'pool', 'rules', 'output', 'diagnostic', 'time', 'finished', 'after', 'absent', 'cleanup', 'progress', 'step', 'oneShot'))  #474 (line in Coconut source)

class Env(_coconut.typing.NamedTuple("Env", [("shared", 'Global'), ("stack", '_coconut.typing.Optional[Stack]'), ("version", 'int'), ("verbosity", 'Verbosity'), ("blocked", 'Maybe[str]'), ("local", 'IORef[Local]')])):  #497 (line in Coconut source)
    """The environment of an action."""  #507 (line in Coconut source)


#: getEnv :: Action Env
    __slots__ = ()  #497 (line in Coconut source)
    _coconut_is_data = True  #497 (line in Coconut source)
    __match_args__ = ('shared', 'stack', 'version', 'verbosity', 'blocked', 'local')  #497 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #497 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #497 (line in Coconut source)
    def __eq__(self, other):  #497 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #497 (line in Coconut source)
    def __hash__(self):  #497 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #497 (line in Coconut source)
    if not TYPE_CHECKING:  #497 (line in Coconut source)
        shared: Global  #497 (line in Coconut source)
        stack: _coconut.typing.Optional[Stack]  #497 (line in Coconut source)
        version: int  #497 (line in Coconut source)
        verbosity: Verbosity  #497 (line in Coconut source)
        blocked: Maybe[str]  #497 (line in Coconut source)
        local: IORef[Local]  #497 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #497 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #497 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #497 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #497 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #497 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shared, stack, version, verbosity, blocked, local,) = _coconut.data_field_getters(6)  #497 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #497 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shared', 'stack', 'version', 'verbosity', 'blocked', 'local'))  #497 (line in Coconut source)

getEnv: Action[Env] = withEnv(pure)  #511 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #511 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #514 (line in Coconut source)

@_coconut_tco  #514 (line in Coconut source)
def getLocal(func: _coconut.typing.Callable[[Local], _coconut_typevar_A_14]) -> Action[_coconut_typevar_A_14]:  #514 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: (fmap)(func, readIORef(env.local)))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLocal)  #514 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def modifyLocal(func: _coconut.typing.Callable[[Local], Local]) -> Action[Unit]:  #517 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: modifyIORef(env.local, func))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyLocal)  #517 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def addDiscount(seconds: float) -> Action[Unit]:  #520 (line in Coconut source)
    return _coconut_tail_call_of(modifyLocal)(lambda local: local._replace(discount=local.discount + seconds))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addDiscount)  #520 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def newLocal(env: Env) -> Env:  #524 (line in Coconut source)
# (every action has its own, so nothing else can see it being made)
    return _coconut_tail_call_of(env._replace)(local=unsafePerformIO(newIORef(Local())))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLocal)  #524 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def mergeLocals(root: Local, others: _coconut.typing.Sequence[Local]) -> Local:  #529 (line in Coconut source)
    """root, after what others did, all at the same time."""  #530 (line in Coconut source)
    _coconut_where_groups_0 = (map)(_coconut_base_compose(flatten, (tuple, 0, False)), zip_longest(*map(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends")), (_in_order, 0, False)), others), fillvalue=()))  #542 (line in Coconut source)


    return _coconut_tail_call_of(root._replace)(  #531 (line in Coconut source)
        depends=reduce(lambda rest, group: (group, rest), _coconut_where_groups_0, root.depends),  #532 (line in Coconut source)
        discount=root.discount + sum(map(((lambda _coconut_obj: _coconut_obj.discount) if TYPE_CHECKING else _coconut.operator.attrgetter("discount")), others)),  #533 (line in Coconut source)
        traces=root.traces + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.traces) if TYPE_CHECKING else _coconut.operator.attrgetter("traces")), others))),  #534 (line in Coconut source)
        allows=root.allows + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.allows) if TYPE_CHECKING else _coconut.operator.attrgetter("allows")), others))),  #535 (line in Coconut source)
        reads=root.reads + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.reads) if TYPE_CHECKING else _coconut.operator.attrgetter("reads")), others))),  #536 (line in Coconut source)
        writes=root.writes + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.writes) if TYPE_CHECKING else _coconut.operator.attrgetter("writes")), others))),  #537 (line in Coconut source)
        produces=root.produces + tuple(flatten(map(((lambda _coconut_obj: _coconut_obj.produces) if TYPE_CHECKING else _coconut.operator.attrgetter("produces")), others))),  #538 (line in Coconut source)
        history=root.history and all(map(((lambda _coconut_obj: _coconut_obj.history) if TYPE_CHECKING else _coconut.operator.attrgetter("history")), others)))  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeLocals)  #529 (line in Coconut source)


def flattenDepends(depends: T.Any) -> T.Tuple[T.Tuple[Entry, ...], ...]:  #545 (line in Coconut source)
    """The groups in order, without anything that was in an earlier one."""  #546 (line in Coconut source)
    return tuple((group for group in map(_coconut_partial(_unseen, set()), _in_order(depends)) if group))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattenDepends)  #545 (line in Coconut source)


def _in_order(depends: T.Any) -> T.List[T.Tuple[Entry, ...]]:  #550 (line in Coconut source)
    return (  #551 (line in Coconut source)
        ((list)(  #553 (line in Coconut source)
        unfold((lambda rest: (rest[0], rest[1]) if rest else None), depends)))[_coconut.slice(None, None,  #552 (line in Coconut source)
        -1)])  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #550 (line in Coconut source)


def _unseen(seen: T.Set[Entry], group: T.Tuple[Entry, ...]) -> T.Tuple[Entry, ...]:  #558 (line in Coconut source)
    return tuple((entry for entry in group if entry not in seen and seen.add(entry) is None))  #559 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unseen)  #558 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def showKey(key: T.Any) -> str:  #565 (line in Coconut source)
    return _coconut_tail_call_of(show)(key)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showKey)  #565 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def _above(stack: _coconut.typing.Optional[Stack]) -> _coconut.typing.Iterable[Entry]:  #568 (line in Coconut source)
    return _coconut_tail_call_of(unfold)((lambda s: (s.entry, s.parent) if s is not None else None), stack)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_above)  #568 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def topKey(env: Env) -> Maybe[T.Any]:  #571 (line in Coconut source)
    """The key that's being built, unless it's an action of the rules themselves."""  #572 (line in Coconut source)
    if env.stack is None:  #573 (line in Coconut source)
        return nothing  #573 (line in Coconut source)
    return _coconut_tail_call_of(Just)(env.stack.entry.key)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(topKey)  #571 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def exceptionStack(stack: _coconut.typing.Optional[Stack], exc: BaseException) -> ShakeException:  #576 (line in Coconut source)
    """
    exceptionStack :: Stack -> SomeException -> ShakeException
    """  #579 (line in Coconut source)
    _coconut_where_keys_0 = [showKey(entry.key) for entry in _above(stack)][::-1]  #585 (line in Coconut source)


# Building. Whatever first needs a key builds it, on the pool's thread that it's
#  on, and anything else that needs it then goes on when it's done:


    if (isinstance)(exc, ShakeException):  #580 (line in Coconut source)
        return exc  #580 (line in Coconut source)
    return _coconut_tail_call_of(ShakeException)(  #580 (line in Coconut source)
        _coconut_where_keys_0[-1] if _coconut_where_keys_0 else "<unknown>",  #581 (line in Coconut source)
        [f"* Depends on: {key}" for key in _coconut_where_keys_0] + (["* Raised the exception:",] if _coconut_where_keys_0 else []),  #582 (line in Coconut source)
        exc)  #583 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptionStack)  #576 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def entryOf(database: Database, key: T.Any) -> Entry:  #592 (line in Coconut source)
# (if two threads get here at once, setdefault gives both of them the same one)
    if TYPE_CHECKING:  #594 (line in Coconut source)
        return database.entries.get(key) or database.entries.setdefault(  #594 (line in Coconut source)
            key, Entry(next(database.numbers), key, unsafePerformIO(newIORef(Missing()))))  #595 (line in Coconut source)
    else:  #594 (line in Coconut source)
        _coconut_tail_operand_1 = database.entries.get(key)  #594 (line in Coconut source)
        if _coconut_tail_operand_1:  #594 (line in Coconut source)
            return _coconut_tail_operand_1  #594 (line in Coconut source)
        return _coconut_tail_call_of(database.entries.setdefault)(  #594 (line in Coconut source)
            key, Entry(next(database.numbers), key, unsafePerformIO(newIORef(Missing()))))  #595 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryOf)  #592 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def statusOf(entry: Entry) -> Status:  #599 (line in Coconut source)
    return _coconut_tail_call_of(unsafePerformIO)(readIORef(entry.status))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusOf)  #599 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    def _claim(status: Status) -> (_coconut.typing.Tuple[Status, Status]):  #602 (line in Coconut source)
# (anything that's waiting for the result adds itself with _wait)
        return _coconut.typing.cast(_coconut.typing.Any, ...)  #602 (line in Coconut source)
else:  #602 (line in Coconut source)
    @_coconut_match_params('1 status', {"status": 'Status', "return": '(_coconut.typing.Tuple[Status, Status])'})  #602 (line in Coconut source)
    def _claim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        if TYPE_CHECKING:  #602 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #602 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #602 (line in Coconut source)
        if not _coconut_match_check_3:  #605 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #605 (line in Coconut source)
            if TYPE_CHECKING:  #605 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #605 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #605 (line in Coconut source)
                s = _coconut_sentinel  #605 (line in Coconut source)
                old = _coconut_sentinel  #605 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #605 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Loaded):  #605 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_22  #605 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Loaded and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Loaded, 'Loaded', 1)  #605 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #605 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_23[0]  #605 (line in Coconut source)
                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                            _coconut_match_check_3 = True  #605 (line in Coconut source)
            if _coconut_match_check_3:  #605 (line in Coconut source)
                s = _coconut_match_set_name_s  #605 (line in Coconut source)
                old = _coconut_match_set_name_old  #605 (line in Coconut source)

                return (Running((), old), s)  #605 (line in Coconut source)

        if not _coconut_match_check_3:  #606 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #606 (line in Coconut source)
            if TYPE_CHECKING:  #606 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #606 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #606 (line in Coconut source)
                s = _coconut_sentinel  #606 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #606 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #606 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Missing):  #606 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_24  #606 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Missing and _coconut.len(_coconut_match_temp_24) == 0 else _coconut_match_data_fields(_coconut_match_temp_24, Missing, 'Missing', 0)  #606 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #606 (line in Coconut source)
                        if not _coconut_match_kwargs:  #606 (line in Coconut source)
                            _coconut_match_check_3 = True  #606 (line in Coconut source)
            if _coconut_match_check_3:  #606 (line in Coconut source)
                s = _coconut_match_set_name_s  #606 (line in Coconut source)

                return (Running((), None), s)  #606 (line in Coconut source)

        if not _coconut_match_check_3:  #607 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #607 (line in Coconut source)
            if TYPE_CHECKING:  #607 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #607 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #607 (line in Coconut source)
                s = _coconut_sentinel  #607 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #607 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #607 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_26  #607 (line in Coconut source)
                if not _coconut_match_kwargs:  #607 (line in Coconut source)
                    _coconut_match_check_3 = True  #607 (line in Coconut source)
            if _coconut_match_check_3:  #607 (line in Coconut source)
                s = _coconut_match_set_name_s  #607 (line in Coconut source)

                return (s, s)  #607 (line in Coconut source)



        if _coconut_match_check_3 is False:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _claim:', _coconut_match_args, _coconut_match_kwargs)  #602 (line in Coconut source)




@_coconut_tco  #610 (line in Coconut source)
def _demand(entry: Entry) -> Action[Either[BaseException, Result]]:  #610 (line in Coconut source)
    """The result of entry's key, which this builds or checks if nothing has yet."""  #611 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda _: atomicModifyIORef(entry.status, _claim)), _coconut_partial(_claimed, entry))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_demand)  #610 (line in Coconut source)


if TYPE_CHECKING:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def _claimed(entry: Entry, before: Status) -> Action[Either[BaseException, Result]]:  #615 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #615 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(entry: Entry, before: Status) -> None:  #615 (line in Coconut source)
        if _coconut.isinstance(before, Ready) or _coconut.isinstance(before, Failed) or _coconut.isinstance(before, Loaded) or _coconut.isinstance(before, Missing) or _coconut.isinstance(before, Running):  #615 (line in Coconut source)
            pass  #615 (line in Coconut source)
        else:  #615 (line in Coconut source)
            _coconut.match_must_be_total(before)  #615 (line in Coconut source)

else:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    @_coconut_match_params('2 entry, before', {"entry": 'Entry', "before": 'Status', "return": 'Action[Either[BaseException, Result]]'})  #616 (line in Coconut source)
    def _claimed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #615 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #615 (line in Coconut source)

        if TYPE_CHECKING:  #615 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #615 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
        if not _coconut_match_check_4:  #617 (line in Coconut source)
            if TYPE_CHECKING:  #617 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #617 (line in Coconut source)
                result = _coconut_sentinel  #617 (line in Coconut source)
            if _coconut_match_args_len == 2:  #617 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #617 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Ready):  #617 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Ready and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Ready, 'Ready', 1)  #617 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #617 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_28[0]  #617 (line in Coconut source)
                        if not _coconut_match_kwargs:  #617 (line in Coconut source)
                            _coconut_match_check_4 = True  #617 (line in Coconut source)
            if _coconut_match_check_4:  #617 (line in Coconut source)
                result = _coconut_match_set_name_result  #617 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Right(result))  #617 (line in Coconut source)

        if not _coconut_match_check_4:  #618 (line in Coconut source)
            if TYPE_CHECKING:  #618 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #618 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #618 (line in Coconut source)
                exc = _coconut_sentinel  #618 (line in Coconut source)
            if _coconut_match_args_len == 2:  #618 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #618 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Failed):  #618 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Failed and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Failed, 'Failed', 2)  #618 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #618 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_30[0]  #618 (line in Coconut source)
                        if not _coconut_match_kwargs:  #618 (line in Coconut source)
                            _coconut_match_check_4 = True  #618 (line in Coconut source)
            if _coconut_match_check_4:  #618 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #618 (line in Coconut source)

                return _coconut_tail_call_of(pure)(Left(exc))  #618 (line in Coconut source)

        if not _coconut_match_check_4:  #619 (line in Coconut source)
            if TYPE_CHECKING:  #619 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #619 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_sentinel  #619 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #619 (line in Coconut source)
                entry = _coconut_sentinel  #619 (line in Coconut source)
                old = _coconut_sentinel  #619 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #619 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #619 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #619 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Loaded):  #619 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Loaded and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Loaded, 'Loaded', 1)  #619 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #619 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_32[0]  #619 (line in Coconut source)
                        if not _coconut_match_kwargs:  #619 (line in Coconut source)
                            _coconut_match_check_4 = True  #619 (line in Coconut source)
            if _coconut_match_check_4:  #619 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #619 (line in Coconut source)
                old = _coconut_match_set_name_old  #619 (line in Coconut source)

                return _coconut_tail_call_of(_build)(entry, old)  #619 (line in Coconut source)

        if not _coconut_match_check_4:  #620 (line in Coconut source)
            if TYPE_CHECKING:  #620 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #620 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_sentinel  #620 (line in Coconut source)
                entry = _coconut_sentinel  #620 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #620 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #620 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #620 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Missing):  #620 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Missing and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, Missing, 'Missing', 0)  #620 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #620 (line in Coconut source)
                        if not _coconut_match_kwargs:  #620 (line in Coconut source)
                            _coconut_match_check_4 = True  #620 (line in Coconut source)
            if _coconut_match_check_4:  #620 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #620 (line in Coconut source)

                return _coconut_tail_call_of(_build)(entry, None)  #620 (line in Coconut source)

        if not _coconut_match_check_4:  #621 (line in Coconut source)
            if TYPE_CHECKING:  #621 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #621 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_sentinel  #621 (line in Coconut source)
                entry = _coconut_sentinel  #621 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("entry" not in _coconut_match_kwargs):  #621 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[0]  #621 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #621 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Running):  #621 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Running and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, Running, 'Running', 2)  #621 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #621 (line in Coconut source)
                        if not _coconut_match_kwargs:  #621 (line in Coconut source)
                            _coconut_match_check_4 = True  #621 (line in Coconut source)
            if _coconut_match_check_4:  #621 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #621 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env:  #621 (line in Coconut source)
                    pure(Left(_recursion(env, entry))) if any((above is entry for above in _above(env.stack)))  #622 (line in Coconut source)
                    else capture(_coconut_partial(_wait, entry))))  #623 (line in Coconut source)



        if _coconut_match_check_4 is False:  #615 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _claimed:', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)




@_coconut_tco  #627 (line in Coconut source)
def _recursion(env: Env, entry: Entry) -> BaseException:  #627 (line in Coconut source)
    return _coconut_tail_call_of(exceptionStack)(Stack(entry, env.stack), errorRuleRecursion(type(entry.key).__name__, showKey(entry.key)))  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recursion)  #627 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def _wait(entry: Entry, env: Env, resume: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]) -> IO[Unit]:  #631 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomicModifyIORef(entry.status, _coconut_lambda_partial(_waiting,  #632 (line in Coconut source)
        lambda result: addPool(PoolResume if result else PoolException, env.shared.pool, resume(Right(result))))),  #633 (line in Coconut source)
        ident)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #631 (line in Coconut source)


if TYPE_CHECKING:  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    def _waiting(go_on: _coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]], status: Status) -> (_coconut.typing.Tuple[Status, IO[Unit]]):  #637 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #637 (line in Coconut source)
else:  #637 (line in Coconut source)
    @_coconut_tco  #637 (line in Coconut source)
    @_coconut_match_params('2 go_on, status', {"go_on": '_coconut.typing.Callable[[Either[BaseException, Result]], IO[Unit]]', "status": 'Status', "return": '(_coconut.typing.Tuple[Status, IO[Unit]])'})  #638 (line in Coconut source)
    def _waiting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #637 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #637 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #637 (line in Coconut source)

        if TYPE_CHECKING:  #637 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #637 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #637 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #637 (line in Coconut source)
        if not _coconut_match_check_5:  #639 (line in Coconut source)
            if TYPE_CHECKING:  #639 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_sentinel  #639 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #639 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #639 (line in Coconut source)
                go_on = _coconut_sentinel  #639 (line in Coconut source)
                waiting = _coconut_sentinel  #639 (line in Coconut source)
                before = _coconut_sentinel  #639 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("go_on" not in _coconut_match_kwargs):  #639 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_args[0]  #639 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #639 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Running):  #639 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Running and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Running, 'Running', 2)  #639 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #639 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_38[0]  #639 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_38[1]  #639 (line in Coconut source)
                        if not _coconut_match_kwargs:  #639 (line in Coconut source)
                            _coconut_match_check_5 = True  #639 (line in Coconut source)
            if _coconut_match_check_5:  #639 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #639 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #639 (line in Coconut source)
                before = _coconut_match_set_name_before  #639 (line in Coconut source)
# (it has been finished since)
                return (Running((*waiting, go_on), before), pure(()))  #639 (line in Coconut source)


        if not _coconut_match_check_5:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #641 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_sentinel  #641 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #641 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #641 (line in Coconut source)
                go_on = _coconut_sentinel  #641 (line in Coconut source)
                s = _coconut_sentinel  #641 (line in Coconut source)
                result = _coconut_sentinel  #641 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #641 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #641 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Ready):  #641 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_39  #641 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_40  #641 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Ready and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, Ready, 'Ready', 1)  #641 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #641 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_41[0]  #641 (line in Coconut source)
                        if not _coconut_match_kwargs:  #641 (line in Coconut source)
                            _coconut_match_check_5 = True  #641 (line in Coconut source)
            if _coconut_match_check_5:  #641 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #641 (line in Coconut source)
                s = _coconut_match_set_name_s  #641 (line in Coconut source)
                result = _coconut_match_set_name_result  #641 (line in Coconut source)

                return (s, go_on(Right(result)))  #641 (line in Coconut source)

        if not _coconut_match_check_5:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #642 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_sentinel  #642 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #642 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #642 (line in Coconut source)
                go_on = _coconut_sentinel  #642 (line in Coconut source)
                s = _coconut_sentinel  #642 (line in Coconut source)
                exc = _coconut_sentinel  #642 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #642 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #642 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #642 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Failed):  #642 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_42  #642 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_43  #642 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Failed and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Failed, 'Failed', 2)  #642 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #642 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_44[0]  #642 (line in Coconut source)
                        if not _coconut_match_kwargs:  #642 (line in Coconut source)
                            _coconut_match_check_5 = True  #642 (line in Coconut source)
            if _coconut_match_check_5:  #642 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #642 (line in Coconut source)
                s = _coconut_match_set_name_s  #642 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #642 (line in Coconut source)

                return (s, go_on(Left(exc)))  #642 (line in Coconut source)

        if not _coconut_match_check_5:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #643 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #643 (line in Coconut source)
                s = _coconut_sentinel  #643 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #643 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_45  #643 (line in Coconut source)
                if not _coconut_match_kwargs:  #643 (line in Coconut source)
                    _coconut_match_check_5 = True  #643 (line in Coconut source)
            if _coconut_match_check_5:  #643 (line in Coconut source)
                s = _coconut_match_set_name_s  #643 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Internal error: waiting for something that nothing is building ({s})")  #643 (line in Coconut source)



        if _coconut_match_check_5 is False:  #637 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _waiting:', _coconut_match_args, _coconut_match_kwargs)  #637 (line in Coconut source)




@_coconut_tco  #646 (line in Coconut source)
def _build(entry: Entry, old: _coconut.typing.Optional[Result]) -> Action[Either[BaseException, Result]]:  #646 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryAction(within(  #647 (line in Coconut source)
        (lambda env: newLocal(env)._replace(  #648 (line in Coconut source)
            stack=Stack(entry, env.stack), verbosity=env.shared.opts.shakeVerbosity, blocked=nothing)),  #649 (line in Coconut source)
        (bind)(_mode(old), _coconut_partial(_run_rule, entry, old)))),  #651 (line in Coconut source)
        (lambda outcome: withEnv(_coconut_partial(_finish, entry, old, outcome))))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #646 (line in Coconut source)


@_coconut_tco  #655 (line in Coconut source)
def shakeException(shared: Global, stack: _coconut.typing.Optional[Stack], exc: BaseException) -> IO[ShakeException]:  #655 (line in Coconut source)
    """
    shakeException :: Global -> Stack -> SomeException -> IO ShakeException
    -- says what went wrong now if the build goes on
    """  #659 (line in Coconut source)
    _coconut_where_wrapped_0 = exceptionStack(stack, exc)  #664 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda _: _coconut_where_wrapped_0, (  #660 (line in Coconut source)
        shared.output(Error(), f"{_coconut_where_wrapped_0}\nContinuing due to staunch mode")  #661 (line in Coconut source)
        if shared.opts.shakeStaunch and shared.opts.shakeVerbosity >= Error() and _coconut_where_wrapped_0 is not exc else pure(())))  #662 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shakeException)  #655 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def _finish(entry: Entry, old: _coconut.typing.Optional[Result], outcome: Either[BaseException, Result], env: Env) -> IO[Either]:  #667 (line in Coconut source)
    return _coconut_tail_call_of((bind))(either((lambda exc: (fmap)(Left, shakeException(env.shared, Stack(entry, env.stack), exc))), _coconut_base_compose(Right, (pure, 0, False)), outcome)  #668 (line in Coconut source)
        , (lambda result: (seqM)(env.shared.diagnostic(lambda: _described_result(env.shared, entry, result)), _settle(  #669 (line in Coconut source)
            entry, result, either(_coconut_complex_partial(Failed, {1: None if env.shared.oneShot else old}, 2, ()), Ready, result)))))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #667 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def _settle(entry: Entry, result: Either[BaseException, Result], done: Status) -> IO[Either]:  #675 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(atomicModifyIORef(entry.status, lambda status: (done, T.cast(T.Any, status).waiting)),  #676 (line in Coconut source)
        (lambda waiting: mapM_((lambda go_on: go_on(result)), waiting))),  #677 (line in Coconut source)
        pure(result))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settle)  #675 (line in Coconut source)


if TYPE_CHECKING:  #681 (line in Coconut source)
    def _described_result(shared: Global, entry: Entry, result: Either[BaseException, Result]) -> str:  #681 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #681 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(shared: Global, entry: Entry, result: Either[BaseException, Result]) -> None:  #681 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #681 (line in Coconut source)
            pass  #681 (line in Coconut source)
        else:  #681 (line in Coconut source)
            _coconut.match_must_be_total(result)  #681 (line in Coconut source)

else:  #681 (line in Coconut source)
    @_coconut_match_params('3 shared, entry, result', {"shared": 'Global', "entry": 'Entry', "result": 'Either[BaseException, Result]', "return": 'str'})  #681 (line in Coconut source)
    def _described_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #681 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #681 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #681 (line in Coconut source)

        if TYPE_CHECKING:  #681 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #681 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #681 (line in Coconut source)
        if not _coconut_match_check_6:  #683 (line in Coconut source)
            if TYPE_CHECKING:  #683 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_sentinel  #683 (line in Coconut source)
                entry = _coconut_sentinel  #683 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("entry" not in _coconut_match_kwargs):  #683 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[1]  #683 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #683 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Left):  #683 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Left, 'Left', 1)  # type: _coconut_matched_fields  #683 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #683 (line in Coconut source)
                        if not _coconut_match_kwargs:  #683 (line in Coconut source)
                            _coconut_match_check_6 = True  #683 (line in Coconut source)
            if _coconut_match_check_6:  #683 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #683 (line in Coconut source)

                return f"Running -> Failed, {showKey(entry.key)}"  #683 (line in Coconut source)

        if not _coconut_match_check_6:  #684 (line in Coconut source)
            if TYPE_CHECKING:  #684 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #684 (line in Coconut source)
                _coconut_match_set_name_shared = _coconut_sentinel  #684 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_sentinel  #684 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #684 (line in Coconut source)
                shared = _coconut_sentinel  #684 (line in Coconut source)
                entry = _coconut_sentinel  #684 (line in Coconut source)
                result = _coconut_sentinel  #684 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("shared" not in _coconut_match_kwargs) and ("entry" not in _coconut_match_kwargs):  #684 (line in Coconut source)
                _coconut_match_set_name_shared = _coconut_match_args[0]  #684 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut_match_args[1]  #684 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2]  #684 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Right):  #684 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, Right, 'Right', 1)  # type: _coconut_matched_fields  #684 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #684 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_49[0]  #684 (line in Coconut source)
                        if not _coconut_match_kwargs:  #684 (line in Coconut source)
                            _coconut_match_check_6 = True  #684 (line in Coconut source)
            if _coconut_match_check_6:  #684 (line in Coconut source)
                shared = _coconut_match_set_name_shared  #684 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #684 (line in Coconut source)
                result = _coconut_match_set_name_result  #684 (line in Coconut source)

                _coconut_where_how_0 = ("(changed)" if result.changed == shared.step  #686 (line in Coconut source)
                    else "(unchanged)" if result.built == shared.step  #687 (line in Coconut source)
                    else "(didn't run)")  #688 (line in Coconut source)


                return f"Running -> Ready, {showKey(entry.key)}\n    = {show(result.value)} {_coconut_where_how_0}"  #684 (line in Coconut source)


        if _coconut_match_check_6 is False:  #681 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _described_result:', _coconut_match_args, _coconut_match_kwargs)  #681 (line in Coconut source)




@_coconut_tco  #685 (line in Coconut source)
def _mode(old: _coconut.typing.Optional[Result]) -> Action[RunMode]:  #692 (line in Coconut source)
    if old is None:  #694 (line in Coconut source)
        return _coconut_tail_call_of(pure)(RunDependenciesChanged())  #694 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #695 (line in Coconut source)
            lambda changed: RunDependenciesChanged() if changed else RunDependenciesSame(),  #696 (line in Coconut source)
        _any_changed(old.built, iter(old.depends)))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mode)  #692 (line in Coconut source)


@_coconut_tco  #701 (line in Coconut source)
def _any_changed(since: int, groups: T.Iterator[T.Tuple[Entry, ...]]) -> Action[Bool]:  #701 (line in Coconut source)
    if (group := next(groups, None)) is None:  #704 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #704 (line in Coconut source)
    return _coconut_tail_call_of((bind))(demandAll(group, _coconut_partial(_is_newer, since), False),  #705 (line in Coconut source)
            (lambda found: pure(True) if (isinstance)(found, Just) else _any_changed(since, groups)))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_changed)  #701 (line in Coconut source)


if TYPE_CHECKING:  #711 (line in Coconut source)
    def _is_newer(since: int, result: Either[BaseException, Result]) -> bool:  #711 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #711 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_4(since: int, result: Either[BaseException, Result]) -> None:  #711 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #711 (line in Coconut source)
            pass  #711 (line in Coconut source)
        else:  #711 (line in Coconut source)
            _coconut.match_must_be_total(result)  #711 (line in Coconut source)

else:  #711 (line in Coconut source)
    @_coconut_match_params('2 since, result', {"since": 'int', "result": 'Either[BaseException, Result]', "return": 'bool'})  #711 (line in Coconut source)
    def _is_newer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #711 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #711 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #711 (line in Coconut source)

        if TYPE_CHECKING:  #711 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #711 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #711 (line in Coconut source)
        if not _coconut_match_check_7:  #713 (line in Coconut source)
            if TYPE_CHECKING:  #713 (line in Coconut source)
                _coconut_match_set_name_since = _coconut_sentinel  #713 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #713 (line in Coconut source)
                since = _coconut_sentinel  #713 (line in Coconut source)
                result = _coconut_sentinel  #713 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("since" not in _coconut_match_kwargs):  #713 (line in Coconut source)
                _coconut_match_set_name_since = _coconut_match_args[0]  #713 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #713 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Right):  #713 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, Right, 'Right', 1)  # type: _coconut_matched_fields  #713 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #713 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_51[0]  #713 (line in Coconut source)
                        if not _coconut_match_kwargs:  #713 (line in Coconut source)
                            _coconut_match_check_7 = True  #713 (line in Coconut source)
            if _coconut_match_check_7:  #713 (line in Coconut source)
                since = _coconut_match_set_name_since  #713 (line in Coconut source)
                result = _coconut_match_set_name_result  #713 (line in Coconut source)

                return result.changed > since  #713 (line in Coconut source)

        if not _coconut_match_check_7:  #714 (line in Coconut source)
            if TYPE_CHECKING:  #714 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #714 (line in Coconut source)
            if _coconut_match_args_len == 2:  #714 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #714 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Left):  #714 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Left, 'Left', 1)  # type: _coconut_matched_fields  #714 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #714 (line in Coconut source)
                        if not _coconut_match_kwargs:  #714 (line in Coconut source)
                            _coconut_match_check_7 = True  #714 (line in Coconut source)
            if _coconut_match_check_7:  #714 (line in Coconut source)

                return True  #714 (line in Coconut source)



        if _coconut_match_check_7 is False:  #711 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_newer:', _coconut_match_args, _coconut_match_kwargs)  #711 (line in Coconut source)




def ruleFor(rules: SRules, key: T.Any) -> BuiltinRule:  #717 (line in Coconut source)
    if (rule := rules.builtinRules.get(type(key))) is None:  #718 (line in Coconut source)
        raise errorNoRuleToBuildType(type(key).__name__, showKey(key))  #719 (line in Coconut source)
    return rule  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ruleFor)  #717 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def _run_rule(entry: Entry, old: _coconut.typing.Optional[Result], mode: RunMode) -> Action[Result]:  #723 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #723 (line in Coconut source)
        (lambda env: _running(entry, old, mode, ruleFor(env.shared.rules, entry.key), env.shared.time())))  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_rule)  #723 (line in Coconut source)


@_coconut_tco  #728 (line in Coconut source)
def _running(entry: Entry, old: _coconut.typing.Optional[Result], mode: RunMode, rule: BuiltinRule, start: float) -> Action[Result]:  #728 (line in Coconut source)
    return _coconut_tail_call_of(within)(  #728 (line in Coconut source)
        _coconut.operator.methodcaller("_replace", version=rule.version),  #729 (line in Coconut source)
        (bind)(rule.run(entry.key, nothing if old is None else Just(old.store), mode),  #730 (line in Coconut source)
            (lambda result: (seqM)(_after_rule(entry.key, result.runChanged), withEnv(_coconut_partial(_record, entry, old, rule, start, result))))))  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #728 (line in Coconut source)


if TYPE_CHECKING:  #736 (line in Coconut source)
    @_coconut_tco  #736 (line in Coconut source)
    def _after_rule(key: T.Any, changed: RunChanged) -> Action[Unit]:  #736 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #736 (line in Coconut source)
else:  #736 (line in Coconut source)
    @_coconut_tco  #736 (line in Coconut source)
    @_coconut_match_params('2 key, changed', {"key": 'T.Any', "changed": 'RunChanged', "return": 'Action[Unit]'})  #737 (line in Coconut source)
    def _after_rule(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #736 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #736 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #736 (line in Coconut source)

        if TYPE_CHECKING:  #736 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #736 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #736 (line in Coconut source)
        if not _coconut_match_check_8:  #738 (line in Coconut source)
            if TYPE_CHECKING:  #738 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #738 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_sentinel  #738 (line in Coconut source)
                key = _coconut_sentinel  #738 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #738 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #738 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #738 (line in Coconut source)
                if not _coconut_match_kwargs:  #738 (line in Coconut source)
                    _coconut_match_check_8 = True  #738 (line in Coconut source)
            if _coconut_match_check_8:  #738 (line in Coconut source)
                _coconut_match_check_8 = False  #738 (line in Coconut source)
                if not _coconut_match_check_8:  #738 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, ChangedRecomputeSame):  #738 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is ChangedRecomputeSame and _coconut.len(_coconut_match_temp_54) == 0 else _coconut_match_data_fields(_coconut_match_temp_54, ChangedRecomputeSame, 'ChangedRecomputeSame', 0)  #738 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #738 (line in Coconut source)
                            _coconut_match_check_8 = True  #738 (line in Coconut source)

                if not _coconut_match_check_8:  #738 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54  #738 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, ChangedRecomputeDiff):  #738 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is ChangedRecomputeDiff and _coconut.len(_coconut_match_temp_56) == 0 else _coconut_match_data_fields(_coconut_match_temp_56, ChangedRecomputeDiff, 'ChangedRecomputeDiff', 0)  #738 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #738 (line in Coconut source)
                            _coconut_match_check_8 = True  #738 (line in Coconut source)


            if _coconut_match_check_8:  #738 (line in Coconut source)
                key = _coconut_match_set_name_key  #738 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env: env.shared.finished(key)))  #738 (line in Coconut source)

        if not _coconut_match_check_8:  #739 (line in Coconut source)
            if TYPE_CHECKING:  #739 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #739 (line in Coconut source)
            if _coconut_match_args_len == 2:  #739 (line in Coconut source)
                if not _coconut_match_kwargs:  #739 (line in Coconut source)
                    _coconut_match_check_8 = True  #739 (line in Coconut source)
            if _coconut_match_check_8:  #739 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #739 (line in Coconut source)



        if _coconut_match_check_8 is False:  #736 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_rule:', _coconut_match_args, _coconut_match_kwargs)  #736 (line in Coconut source)




@_coconut_tco  #742 (line in Coconut source)
def _record(  #742 (line in Coconut source)
    entry: Entry, old: _coconut.typing.Optional[Result], rule: BuiltinRule, start: float, run: RunResult[T.Any], env: Env  #743 (line in Coconut source)
    ) -> IO[Result]:  #744 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #745 (line in Coconut source)
        lambda result: ident(result, side_effect=_coconut_partial(_keep, env.shared.database, entry, rule))  #746 (line in Coconut source)
        if run.runChanged != ChangedNothing()  #747 (line in Coconut source)
        else result,  #748 (line in Coconut source)
        (fmap)(_coconut_partial(_result, old, start, run, env), readIORef(env.local)))  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #742 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def _result(old: _coconut.typing.Optional[Result], start: float, run: RunResult[T.Any], env: Env, local: Local) -> Result:  #752 (line in Coconut source)
    if old is not None and (isinstance)(run.runChanged, (ChangedNothing, ChangedStore)):  #755 (line in Coconut source)
        return _coconut_tail_call_of(old._replace)(value=run.runValue, store=run.runStore)  #754 (line in Coconut source)
    return Result(  #755 (line in Coconut source)
            run.runValue,  #756 (line in Coconut source)
            run.runStore,  #757 (line in Coconut source)
            env.shared.step,  #758 (line in Coconut source)
            old.changed if old is not None and run.runChanged == ChangedRecomputeSame() else env.shared.step,  #759 (line in Coconut source)
            flattenDepends(local.depends),  #760 (line in Coconut source)
            env.shared.time() - start - local.discount,  #761 (line in Coconut source)
            local.traces)  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #752 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def _keep(database: Database, entry: Entry, rule: BuiltinRule, result: Result) -> Unit:  #767 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(writeRecord(database.storage, Record(  #768 (line in Coconut source)
        entry.number,  #769 (line in Coconut source)
        database.kinds[type(entry.key)],  #770 (line in Coconut source)
        rule.binary.putOp(entry.key),  #771 (line in Coconut source)
        result.store,  #772 (line in Coconut source)
        result.built,  #773 (line in Coconut source)
        result.changed,  #774 (line in Coconut source)
        result.execution,  #775 (line in Coconut source)
        tuple((tuple(map(((lambda _coconut_obj: _coconut_obj.number) if TYPE_CHECKING else _coconut.operator.attrgetter("number")), group)) for group in result.depends)),  #776 (line in Coconut source)
        tuple(((t.traceMessage, t.traceStart, t.traceEnd) for t in result.traces)))))  #777 (line in Coconut source)


# Building many things at once. Whatever thread is free takes the next one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #767 (line in Coconut source)


class _Group(_coconut.typing.NamedTuple("_Group", [("left", 'int'), ("found", 'Maybe[T.Any]'), ("resume", '_coconut.typing.Callable[[Maybe[T.Any]], IO[Unit]]')])):  #784 (line in Coconut source)
    """How many haven't finished, and the first result that was looked for."""  #785 (line in Coconut source)


    __slots__ = ()  #784 (line in Coconut source)
    _coconut_is_data = True  #784 (line in Coconut source)
    __match_args__ = ('left', 'found', 'resume')  #784 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #784 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #784 (line in Coconut source)
    def __eq__(self, other):  #784 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #784 (line in Coconut source)
    def __hash__(self):  #784 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #784 (line in Coconut source)
    if not TYPE_CHECKING:  #784 (line in Coconut source)
        left: int  #784 (line in Coconut source)
        found: Maybe[T.Any]  #784 (line in Coconut source)
        resume: _coconut.typing.Callable[[Maybe[T.Any]], IO[Unit]]  #784 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #784 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #784 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #784 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #784 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #784 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, found, resume,) = _coconut.data_field_getters(3)  #784 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #784 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'found', 'resume'))  #784 (line in Coconut source)

@_coconut_tco  #788 (line in Coconut source)
def demandAll(  #788 (line in Coconut source)
    entries: T.Tuple[Entry, ...], wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], on_and_on: bool  #789 (line in Coconut source)
    ) -> Action[Maybe[Either[BaseException, Result]]]:  #790 (line in Coconut source)
    """
    Builds all of entries, and gives the first result that's wanted (such as an
    exception), if there is one; then, what hasn't been started is only built
    if it should go on.
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv,  #796 (line in Coconut source)
        (lambda env: _demand_all(  #797 (line in Coconut source)
            env, [entry for entry in entries if not _settled(wanted, statusOf(entry))], wanted, on_and_on)))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(demandAll)  #788 (line in Coconut source)


def _settled(wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], status: Status) -> bool:  #803 (line in Coconut source)
    return (isinstance)(status, Ready) and not wanted(Right(status.result))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settled)  #803 (line in Coconut source)


if TYPE_CHECKING:  #807 (line in Coconut source)
    @_coconut_tco  #807 (line in Coconut source)
    def _demand_all(env: Env, entries: T.List[Entry], wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], on_and_on: bool) -> Action[Maybe[Either[BaseException, Result]]]:  #807 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #807 (line in Coconut source)
else:  #807 (line in Coconut source)
    @_coconut_tco  #807 (line in Coconut source)
    @_coconut_match_params('0 env, entries, wanted, on_and_on', {"env": 'Env', "entries": 'T.List[Entry]', "wanted": '_coconut.typing.Callable[[Either[BaseException, Result]], bool]', "on_and_on": 'bool', "return": 'Action[Maybe[Either[BaseException, Result]]]'})  #808 (line in Coconut source)
    def _demand_all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #807 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #807 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #807 (line in Coconut source)

        if TYPE_CHECKING:  #807 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #807 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #807 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #807 (line in Coconut source)
        if not _coconut_match_check_9:  #811 (line in Coconut source)
            if _coconut_match_args_len == 4:  #811 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #811 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 0):  #811 (line in Coconut source)
                    if not _coconut_match_kwargs:  #811 (line in Coconut source)
                        _coconut_match_check_9 = True  #811 (line in Coconut source)
            if _coconut_match_check_9:  #811 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #811 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _demand_all:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #811 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #811 (line in Coconut source)

        if not _coconut_match_check_9:  #812 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #812 (line in Coconut source)
            if TYPE_CHECKING:  #812 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #812 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_sentinel  #812 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_sentinel  #812 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_sentinel  #812 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_sentinel  #812 (line in Coconut source)
                env = _coconut_sentinel  #812 (line in Coconut source)
                entries = _coconut_sentinel  #812 (line in Coconut source)
                wanted = _coconut_sentinel  #812 (line in Coconut source)
                on_and_on = _coconut_sentinel  #812 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("entries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("on_and_on" in _coconut_match_kwargs)):  #812 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #812 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entries")  #812 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wanted")  #812 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("on_and_on")  #812 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_59  #812 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_match_temp_60  #812 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_61  #812 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_match_temp_62  #812 (line in Coconut source)
                if not _coconut_match_kwargs:  #812 (line in Coconut source)
                    _coconut_match_check_9 = True  #812 (line in Coconut source)
            if _coconut_match_check_9:  #812 (line in Coconut source)
                env = _coconut_match_set_name_env  #812 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #812 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #812 (line in Coconut source)
                on_and_on = _coconut_match_set_name_on_and_on  #812 (line in Coconut source)
                if len(entries) == 1:  #812 (line in Coconut source)

                    return _coconut_tail_call_of(_one_by_one)(iter(entries), wanted, on_and_on, nothing)  #813 (line in Coconut source)
                else:  #812 (line in Coconut source)
                    _coconut_match_check_9 = False  #812 (line in Coconut source)

        if not _coconut_match_check_9:  #814 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #814 (line in Coconut source)
            if TYPE_CHECKING:  #814 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #814 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_sentinel  #814 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_sentinel  #814 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_sentinel  #814 (line in Coconut source)
                entries = _coconut_sentinel  #814 (line in Coconut source)
                wanted = _coconut_sentinel  #814 (line in Coconut source)
                on_and_on = _coconut_sentinel  #814 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("entries" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("on_and_on" in _coconut_match_kwargs)):  #814 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("entries")  #814 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wanted")  #814 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("on_and_on")  #814 (line in Coconut source)
                _coconut_match_set_name_entries = _coconut_match_temp_63  #814 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_64  #814 (line in Coconut source)
                _coconut_match_set_name_on_and_on = _coconut_match_temp_65  #814 (line in Coconut source)
                if not _coconut_match_kwargs:  #814 (line in Coconut source)
                    _coconut_match_check_9 = True  #814 (line in Coconut source)
            if _coconut_match_check_9:  #814 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #814 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #814 (line in Coconut source)
                on_and_on = _coconut_match_set_name_on_and_on  #814 (line in Coconut source)

                return _coconut_tail_call_of(capture)(lambda env, resume:  #814 (line in Coconut source)
                    (bind)(  #818 (line in Coconut source)
                    newIORef(_Group(len(entries), nothing, (  #814 (line in Coconut source)
                    lambda found: addPool(  #815 (line in Coconut source)
                        PoolException if (isinstance)(found, Just) else PoolResume, env.shared.pool, resume(Right(found)))))),  #816 (line in Coconut source)
                    (lambda group: _share(env, _Shared(entries, _itertools.count(), wanted, on_and_on, group)))))  #818 (line in Coconut source)



        if _coconut_match_check_9 is False:  #807 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _demand_all:', _coconut_match_args, _coconut_match_kwargs)  #807 (line in Coconut source)




@_coconut_tco  #821 (line in Coconut source)
def _one_by_one(  #821 (line in Coconut source)
    entries: T.Iterator[Entry], wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], on_and_on: bool, found: Maybe[T.Any]  #822 (line in Coconut source)
    ) -> Action[Maybe[T.Any]]:  #823 (line in Coconut source)
    if (found != nothing and not on_and_on) or (entry := next(entries, None)) is None:  #825 (line in Coconut source)
        return _coconut_tail_call_of(pure)(found)  #825 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_demand(entry),  #826 (line in Coconut source)
            (lambda result: _one_by_one(  #827 (line in Coconut source)
                entries, wanted, on_and_on, Just(result) if (isinstance)(found, Nothing) and wanted(result) else found)))  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_by_one)  #821 (line in Coconut source)


class _Shared(_coconut.typing.NamedTuple("_Shared", [("entries", 'T.List[Entry]'), ("numbers", 'T.Iterator[int]'), ("wanted", '_coconut.typing.Callable[[Either[BaseException, Result]], bool]'), ("on_and_on", 'bool'), ("group", 'IORef[_Group]')])):  #834 (line in Coconut source)
    """What the jobs that build a group take the next one from."""  #841 (line in Coconut source)


    __slots__ = ()  #834 (line in Coconut source)
    _coconut_is_data = True  #834 (line in Coconut source)
    __match_args__ = ('entries', 'numbers', 'wanted', 'on_and_on', 'group')  #834 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #834 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #834 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #834 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #834 (line in Coconut source)
    def __eq__(self, other):  #834 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #834 (line in Coconut source)
    def __hash__(self):  #834 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #834 (line in Coconut source)
    if not TYPE_CHECKING:  #834 (line in Coconut source)
        entries: T.List[Entry]  #834 (line in Coconut source)
        numbers: T.Iterator[int]  #834 (line in Coconut source)
        wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool]  #834 (line in Coconut source)
        on_and_on: bool  #834 (line in Coconut source)
        group: IORef[_Group]  #834 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #834 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #834 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #834 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #834 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #834 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries, numbers, wanted, on_and_on, group,) = _coconut.data_field_getters(5)  #834 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #834 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries', 'numbers', 'wanted', 'on_and_on', 'group'))  #834 (line in Coconut source)

@_coconut_tco  #844 (line in Coconut source)
def _share(env: Env, shared: _Shared) -> IO[Unit]:  #844 (line in Coconut source)
# (whichever thread takes this job adds it again, for any other that's free)
    return _coconut_tail_call_of(addPool)(PoolStart, env.shared.pool, (bind)(IO(lambda: next(shared.numbers)),  #846 (line in Coconut source)
        (lambda i: pure(()) if i >= len(shared.entries)  #847 (line in Coconut source)
        else (  #848 (line in Coconut source)
        seqM)(  #849 (line in Coconut source)
        (_share(env, shared) if i + 1 < len(shared.entries) else pure(())),  #848 (line in Coconut source)
        runAction(env, _build_next(shared, i), const(pure(())))))))  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_share)  #844 (line in Coconut source)


@_coconut_tco  #853 (line in Coconut source)
def _build_next(shared: _Shared, i: int) -> Action[Unit]:  #853 (line in Coconut source)
    if i >= len(shared.entries):  #855 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #855 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_demand(shared.entries[i]), (lambda result: withEnv(  #856 (line in Coconut source)
            lambda _: (seqM)((bind)(atomicModifyIORef(shared.group, _coconut_partial(_found, shared.wanted, result)), ident), readIORef(  #857 (line in Coconut source)
                shared.group))))),  #858 (line in Coconut source)
            (lambda group: pure(()) if (isinstance)(group.found, Just) and not shared.on_and_on  #861 (line in Coconut source)
            else _build_next(shared, next(shared.numbers))))  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build_next)  #853 (line in Coconut source)


if TYPE_CHECKING:  #867 (line in Coconut source)
    def _found(wanted: _coconut.typing.Callable[[Either[BaseException, Result]], bool], result: Either[BaseException, Result], g: _Group) -> (_coconut.typing.Tuple[_Group, IO[Unit]]):  #867 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #867 (line in Coconut source)
else:  #867 (line in Coconut source)
    @_coconut_match_params('0 wanted, result, g', {"wanted": '_coconut.typing.Callable[[Either[BaseException, Result]], bool]', "result": 'Either[BaseException, Result]', "g": '_Group', "return": '(_coconut.typing.Tuple[_Group, IO[Unit]])'})  #867 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #867 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #867 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #867 (line in Coconut source)

        if TYPE_CHECKING:  #867 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #867 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #867 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #867 (line in Coconut source)
        if not _coconut_match_check_10:  #869 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #869 (line in Coconut source)
            if TYPE_CHECKING:  #869 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #869 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #869 (line in Coconut source)
                g = _coconut_sentinel  #869 (line in Coconut source)
                left = _coconut_sentinel  #869 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #869 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #869 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _Group):  #869 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_66  #869 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is _Group and _coconut.len(_coconut_match_temp_66) == 3 else _coconut_match_data_fields(_coconut_match_temp_66, _Group, '_Group', 3)  #869 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #869 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_67[0]  #869 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67[1]  #869 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_68, Just):  #869 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Just, 'Just', 1)  # type: _coconut_matched_fields  #869 (line in Coconut source)
                            if _coconut_match_temp_69 is not None:  #869 (line in Coconut source)
                                if not _coconut_match_kwargs:  #869 (line in Coconut source)
                                    _coconut_match_check_10 = True  #869 (line in Coconut source)
            if _coconut_match_check_10:  #869 (line in Coconut source)
                g = _coconut_match_set_name_g  #869 (line in Coconut source)
                left = _coconut_match_set_name_left  #869 (line in Coconut source)

                return (g._replace(left=left - 1), pure(()))  #869 (line in Coconut source)

        if not _coconut_match_check_10:  #870 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #870 (line in Coconut source)
            if TYPE_CHECKING:  #870 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #870 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_sentinel  #870 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #870 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #870 (line in Coconut source)
                wanted = _coconut_sentinel  #870 (line in Coconut source)
                result = _coconut_sentinel  #870 (line in Coconut source)
                g = _coconut_sentinel  #870 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #870 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #870 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #870 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #870 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_70  #870 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_71  #870 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_72  #870 (line in Coconut source)
                if not _coconut_match_kwargs:  #870 (line in Coconut source)
                    _coconut_match_check_10 = True  #870 (line in Coconut source)
            if _coconut_match_check_10:  #870 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #870 (line in Coconut source)
                result = _coconut_match_set_name_result  #870 (line in Coconut source)
                g = _coconut_match_set_name_g  #870 (line in Coconut source)
                if wanted(result):  #870 (line in Coconut source)

                    return (g._replace(left=g.left - 1, found=Just(result)), g.resume(Just(result)))  #871 (line in Coconut source)
                else:  #870 (line in Coconut source)
                    _coconut_match_check_10 = False  #870 (line in Coconut source)

        if not _coconut_match_check_10:  #873 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #873 (line in Coconut source)
            if TYPE_CHECKING:  #873 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #873 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #873 (line in Coconut source)
                g = _coconut_sentinel  #873 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #873 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #873 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_73  #873 (line in Coconut source)
                if not _coconut_match_kwargs:  #873 (line in Coconut source)
                    _coconut_match_check_10 = True  #873 (line in Coconut source)
            if _coconut_match_check_10:  #873 (line in Coconut source)
                g = _coconut_match_set_name_g  #873 (line in Coconut source)

                return (g._replace(left=g.left - 1), g.resume(nothing) if g.left == 1 else pure(()))  #873 (line in Coconut source)


# What rules use to need things:



        if _coconut_match_check_10 is False:  #867 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found:', _coconut_match_args, _coconut_match_kwargs)  #867 (line in Coconut source)




_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #879 (line in Coconut source)

@_coconut_tco  #879 (line in Coconut source)
def timed(m: Action[_coconut_typevar_A_15]) -> Action[_coconut_typevar_A_15]:  #879 (line in Coconut source)
    """m, whose time doesn't count towards the rule that's running."""  #880 (line in Coconut source)
    return _coconut_tail_call_of(getEnv.__bind__)(lambda env: _timed(m, env.shared.time, env.shared.time()))  #881 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timed)  #879 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #884 (line in Coconut source)

@_coconut_tco  #884 (line in Coconut source)
def _timed(m: Action[_coconut_typevar_A_16], time: _coconut.typing.Callable[[], float], start: float) -> Action[_coconut_typevar_A_16]:  #884 (line in Coconut source)
    return _coconut_tail_call_of(Action)(  #884 (line in Coconut source)
        Bind(m, lambda x: (fmap)(lambda _: x, addDiscount(time() - start))))  #885 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #884 (line in Coconut source)


@_coconut_tco  #889 (line in Coconut source)
def apply(keys: _coconut.typing.Iterable[T.Any]) -> Action[T.List[T.Any]]:  #889 (line in Coconut source)
    """
    apply :: (RuleResult key ~ value, ShakeValue key, Typeable value) => [key] -> Action [value]
    -- the results of keys, which are built at the same time if there are
    --  enough threads
    """  #894 (line in Coconut source)
    return _coconut_tail_call_of(_apply)(tuple(keys))  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #889 (line in Coconut source)


if TYPE_CHECKING:  #898 (line in Coconut source)
    @_coconut_tco  #898 (line in Coconut source)
    def _apply(keys: T.Tuple[T.Any, ...]) -> Action[T.List[T.Any]]:  #898 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #898 (line in Coconut source)
else:  #898 (line in Coconut source)
    @_coconut_tco  #898 (line in Coconut source)
    @_coconut_match_params('0 keys', {"keys": 'T.Tuple[T.Any, ...]', "return": 'Action[T.List[T.Any]]'})  #899 (line in Coconut source)
    def _apply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #898 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #898 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #898 (line in Coconut source)

        if TYPE_CHECKING:  #898 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #898 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #898 (line in Coconut source)
        if not _coconut_match_check_11:  #900 (line in Coconut source)
            if _coconut_match_args_len == 1:  #900 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #900 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 0):  #900 (line in Coconut source)
                    if not _coconut_match_kwargs:  #900 (line in Coconut source)
                        _coconut_match_check_11 = True  #900 (line in Coconut source)
            if _coconut_match_check_11:  #900 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #900 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _apply:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #900 (line in Coconut source)

                return _coconut_tail_call_of(pure)([])  #900 (line in Coconut source)

        if not _coconut_match_check_11:  #901 (line in Coconut source)
            if TYPE_CHECKING:  #901 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #901 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_sentinel  #901 (line in Coconut source)
                keys = _coconut_sentinel  #901 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("keys" in _coconut_match_kwargs)):  #901 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("keys")  #901 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_match_temp_75  #901 (line in Coconut source)
                if not _coconut_match_kwargs:  #901 (line in Coconut source)
                    _coconut_match_check_11 = True  #901 (line in Coconut source)
            if _coconut_match_check_11:  #901 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #901 (line in Coconut source)

                return _coconut_tail_call_of((bind))(getEnv, (lambda env: _need_all(env, _entries(env, keys))))  #901 (line in Coconut source)



        if _coconut_match_check_11 is False:  #898 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _apply:', _coconut_match_args, _coconut_match_kwargs)  #898 (line in Coconut source)




@_coconut_tco  #904 (line in Coconut source)
def _need_all(env: Env, entries: T.Tuple[Entry, ...]) -> Action[T.List[T.Any]]:  #904 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(  #905 (line in Coconut source)
        (seqM)(  #908 (line in Coconut source)
        (bind)(  #907 (line in Coconut source)
        timed(demandAll(entries, (lambda result: not result), env.shared.opts.shakeStaunch)),  #906 (line in Coconut source)
        _coconut_lambda_partial(maybe, pure(()), _coconut_lambda_partial(either, throwAction, lambda _: pure(())))),  #907 (line in Coconut source)
        modifyLocal(lambda local: local._replace(depends=(entries, local.depends)))),  #908 (line in Coconut source)
        withEnv(lambda _: IO(lambda: [T.cast(T.Any, statusOf(entry)).result.value for entry in entries])))  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_need_all)  #904 (line in Coconut source)


def _entries(env: Env, keys: T.Tuple[T.Any, ...]) -> T.Tuple[Entry, ...]:  #913 (line in Coconut source)
    _coconut_match_to_0 = env.blocked  #914 (line in Coconut source)
    _coconut_match_check_12 = False  #914 (line in Coconut source)
    if TYPE_CHECKING:  #914 (line in Coconut source)
        _coconut_match_set_name_reason = _coconut_sentinel  #914 (line in Coconut source)
        reason = _coconut_sentinel  #914 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #914 (line in Coconut source)
        _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #914 (line in Coconut source)
        if _coconut_match_temp_76 is not None:  #914 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_76[0]  #914 (line in Coconut source)
            _coconut_match_check_12 = True  #914 (line in Coconut source)
    if _coconut_match_check_12:  #914 (line in Coconut source)
        reason = _coconut_match_set_name_reason  #914 (line in Coconut source)
    if _coconut_match_check_12:  #914 (line in Coconut source)
        raise errorNoApply(type(keys[0]).__name__, Just(showKey(keys[0])), reason)  #915 (line in Coconut source)
    elif TYPE_CHECKING:  #915 (line in Coconut source)
        try: assert not _coconut.isinstance(env.blocked, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #915 (line in Coconut source)
        finally: pass  #915 (line in Coconut source)
    return tuple(map(_coconut_partial(entryOf, env.shared.database), keys))  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #913 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #919 (line in Coconut source)

@_coconut_tco  #919 (line in Coconut source)
def apply1(key: RuleResult[_coconut_typevar_A_17]) -> Action[_coconut_typevar_A_17]:  #919 (line in Coconut source)
    """
    apply1 :: (RuleResult key ~ value, ShakeValue key, Typeable value) => key -> Action value
    """  #922 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), apply([key,]))  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply1)  #919 (line in Coconut source)


@_coconut_tco  #926 (line in Coconut source)
def getDatabaseValue(key: T.Any) -> Action[Maybe[Result]]:  #926 (line in Coconut source)
    """
    getDatabaseValue :: (RuleResult key ~ value, ShakeValue key, Typeable value) => key -> Action (Maybe (Result (Either ByteString value)))
    -- the last result for key, without building it (its value is None if it's
    --  from an earlier build)
    """  #931 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: IO(  #932 (line in Coconut source)
        lambda: nothing if (entry := env.shared.database.entries.get(key)) is None else _last_result(statusOf(entry))))  #933 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDatabaseValue)  #926 (line in Coconut source)


if TYPE_CHECKING:  #937 (line in Coconut source)
    @_coconut_tco  #937 (line in Coconut source)
    def _last_result(status: Status) -> Maybe[Result]:  #937 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #937 (line in Coconut source)
else:  #937 (line in Coconut source)
    @_coconut_tco  #937 (line in Coconut source)
    @_coconut_match_params('1 status', {"status": 'Status', "return": 'Maybe[Result]'})  #938 (line in Coconut source)
    def _last_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #937 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #937 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #937 (line in Coconut source)

        if TYPE_CHECKING:  #937 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #937 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #937 (line in Coconut source)
        if not _coconut_match_check_13:  #939 (line in Coconut source)
            if TYPE_CHECKING:  #939 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #939 (line in Coconut source)
                result = _coconut_sentinel  #939 (line in Coconut source)
            if _coconut_match_args_len == 1:  #939 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #939 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, Ready):  #939 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is Ready and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, Ready, 'Ready', 1)  #939 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #939 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_78[0]  #939 (line in Coconut source)
                        if not _coconut_match_kwargs:  #939 (line in Coconut source)
                            _coconut_match_check_13 = True  #939 (line in Coconut source)
            if _coconut_match_check_13:  #939 (line in Coconut source)
                result = _coconut_match_set_name_result  #939 (line in Coconut source)

                return _coconut_tail_call_of(Just)(result)  #939 (line in Coconut source)

        if not _coconut_match_check_13:  #940 (line in Coconut source)
            if TYPE_CHECKING:  #940 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #940 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #940 (line in Coconut source)
                old = _coconut_sentinel  #940 (line in Coconut source)
            if _coconut_match_args_len == 1:  #940 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #940 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Loaded):  #940 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is Loaded and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, Loaded, 'Loaded', 1)  #940 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #940 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_80[0]  #940 (line in Coconut source)
                        if not _coconut_match_kwargs:  #940 (line in Coconut source)
                            _coconut_match_check_13 = True  #940 (line in Coconut source)
            if _coconut_match_check_13:  #940 (line in Coconut source)
                old = _coconut_match_set_name_old  #940 (line in Coconut source)

                return _coconut_tail_call_of(Just)(old)  #940 (line in Coconut source)

        if not _coconut_match_check_13:  #941 (line in Coconut source)
            if TYPE_CHECKING:  #941 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #941 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #941 (line in Coconut source)
                before = _coconut_sentinel  #941 (line in Coconut source)
            if _coconut_match_args_len == 1:  #941 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #941 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, Running):  #941 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is Running and _coconut.len(_coconut_match_temp_81) == 2 else _coconut_match_data_fields(_coconut_match_temp_81, Running, 'Running', 2)  #941 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #941 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_82[1]  #941 (line in Coconut source)
                        if not _coconut_match_kwargs:  #941 (line in Coconut source)
                            _coconut_match_check_13 = True  #941 (line in Coconut source)
            if _coconut_match_check_13:  #941 (line in Coconut source)
                before = _coconut_match_set_name_before  #941 (line in Coconut source)
                if before is not None:  #941 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(before)  #941 (line in Coconut source)
                else:  #941 (line in Coconut source)
                    _coconut_match_check_13 = False  #941 (line in Coconut source)

        if not _coconut_match_check_13:  #942 (line in Coconut source)
            if TYPE_CHECKING:  #942 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #942 (line in Coconut source)
            if _coconut_match_args_len == 1:  #942 (line in Coconut source)
                if not _coconut_match_kwargs:  #942 (line in Coconut source)
                    _coconut_match_check_13 = True  #942 (line in Coconut source)
            if _coconut_match_check_13:  #942 (line in Coconut source)

                return nothing  #942 (line in Coconut source)



        if _coconut_match_check_13 is False:  #937 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _last_result:', _coconut_match_args, _coconut_match_kwargs)  #937 (line in Coconut source)




__all__ = [  #945 (line in Coconut source)
    "RuleResult",  #946 (line in Coconut source)
    "RunMode",  #947 (line in Coconut source)
    "RunChanged",  #948 (line in Coconut source)
    "RunResult",  #949 (line in Coconut source)
    "Trace",  #950 (line in Coconut source)
    "Entry",  #951 (line in Coconut source)
    "Result",  #952 (line in Coconut source)
    "Status",  #953 (line in Coconut source)
    "BinaryOp",  #954 (line in Coconut source)
    "BuiltinRule",  #955 (line in Coconut source)
    "UserRule",  #956 (line in Coconut source)
    "Target",  #957 (line in Coconut source)
    "SRules",  #958 (line in Coconut source)
    "RulesEnv",  #959 (line in Coconut source)
    "newRules",  #960 (line in Coconut source)
    "modifyRulesScoped",  #961 (line in Coconut source)
    "runRules",  #962 (line in Coconut source)
    "getShakeOptionsRules",  #963 (line in Coconut source)
    "addBuiltinRuleEx",  #964 (line in Coconut source)
    "addBuiltinRuleAt",  #965 (line in Coconut source)
    "ruleLocation",  #966 (line in Coconut source)
    "noLint",  #967 (line in Coconut source)
    "noIdentity",  #968 (line in Coconut source)
    "addUserRule",  #969 (line in Coconut source)
    "priority",  #970 (line in Coconut source)
    "alternatives",  #971 (line in Coconut source)
    "versioned",  #972 (line in Coconut source)
    "action",  #973 (line in Coconut source)
    "withoutActions",  #974 (line in Coconut source)
    "addTarget",  #975 (line in Coconut source)
    "withTargetDocs",  #976 (line in Coconut source)
    "withoutTargets",  #977 (line in Coconut source)
    "addHelpSuffix",  #978 (line in Coconut source)
    "UserRules",  #979 (line in Coconut source)
    "getUserRules",  #980 (line in Coconut source)
    "getUserRuleList",  #981 (line in Coconut source)
    "getUserRuleMaybe",  #982 (line in Coconut source)
    "getUserRuleOne",  #983 (line in Coconut source)
    "Local",  #984 (line in Coconut source)
    "Stack",  #985 (line in Coconut source)
    "Database",  #986 (line in Coconut source)
    "Global",  #987 (line in Coconut source)
    "Env",  #988 (line in Coconut source)
    "getEnv",  #989 (line in Coconut source)
    "getLocal",  #990 (line in Coconut source)
    "modifyLocal",  #991 (line in Coconut source)
    "addDiscount",  #992 (line in Coconut source)
    "newLocal",  #993 (line in Coconut source)
    "mergeLocals",  #994 (line in Coconut source)
    "flattenDepends",  #995 (line in Coconut source)
    "showKey",  #996 (line in Coconut source)
    "topKey",  #997 (line in Coconut source)
    "exceptionStack",  #998 (line in Coconut source)
    "entryOf",  #999 (line in Coconut source)
    "statusOf",  #1000 (line in Coconut source)
    "shakeException",  #1001 (line in Coconut source)
    "ruleFor",  #1002 (line in Coconut source)
    "demandAll",  #1003 (line in Coconut source)
    "timed",  #1004 (line in Coconut source)
    "apply",  #1005 (line in Coconut source)
    "apply1",  #1006 (line in Coconut source)
    "getDatabaseValue",  #1007 (line in Coconut source)
    "Waiting",  #1008 (line in Coconut source)
    "Rules",  #1009 (line in Coconut source)
    "RunDependenciesSame",  #1010 (line in Coconut source)
    "RunDependenciesChanged",  #1011 (line in Coconut source)
    "ChangedNothing",  #1012 (line in Coconut source)
    "ChangedStore",  #1013 (line in Coconut source)
    "ChangedRecomputeSame",  #1014 (line in Coconut source)
    "ChangedRecomputeDiff",  #1015 (line in Coconut source)
    "Missing",  #1016 (line in Coconut source)
    "Loaded",  #1017 (line in Coconut source)
    "Running",  #1018 (line in Coconut source)
    "Ready",  #1019 (line in Coconut source)
    "Failed",  #1020 (line in Coconut source)
    "One",  #1021 (line in Coconut source)
    "Unordered",  #1022 (line in Coconut source)
    "Priority",  #1023 (line in Coconut source)
    "Alternative",  #1024 (line in Coconut source)
    "Versioned"]  #1025 (line in Coconut source)
