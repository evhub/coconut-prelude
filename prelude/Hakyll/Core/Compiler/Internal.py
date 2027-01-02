#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb662dbd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Compiler/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Compiler.Internal (the hakyll package): the monad that items are
made in, which records what they're made from.

A Compiler is a program that's interpreted with a stack of what's still to be
done. If it needs an item that isn't ready, or has a snapshot that others could
be waiting for, it stops there, and gives the rest of itself, for the runtime to
go on with.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import asActionOf  #13 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import seqM  #13 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Control.Monad import mapM  #21 (line in Coconut source)
from prelude.Control.Monad import mapM_  #21 (line in Coconut source)
from prelude.Data.Set import Set  #22 (line in Coconut source)
from prelude.Hakyll.Core.Configuration import Configuration  #23 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import Dependency  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import DependencyKind  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import DependsOn  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import described  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import IdentifierDependency  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import KindContent  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import KindMetadata  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import metadataDependency  #24 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import PatternDependency  #24 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #35 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import filterMatches  #36 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import Pattern  #36 (line in Coconut source)
from prelude.Hakyll.Core.Logger import debug  #37 (line in Coconut source)
from prelude.Hakyll.Core.Logger import Logger  #37 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import Metadata  #38 (line in Coconut source)
from prelude.Hakyll.Core.Provider import Provider  #39 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceMetadata  #39 (line in Coconut source)
from prelude.Hakyll.Core.Routes import Routes  #40 (line in Coconut source)
from prelude.Hakyll.Core.Store import Store  #41 (line in Coconut source)

#: type Snapshot = String
#: -- the name of a stage that an item goes through
if TYPE_CHECKING:  #45 (line in Coconut source)
    Snapshot = _coconut.TypeAliasType("Snapshot", 'str')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    Snapshot = _coconut_type_alias('Snapshot', 'str', _coconut.globals())  #45 (line in Coconut source)



class CompilerRead(_coconut.NamedTuple("CompilerRead", [("compilerConfig", 'Configuration'), ("compilerUnderlying", 'Identifier'), ("compilerProvider", 'Provider'), ("compilerUniverse", 'Set[Identifier]'), ("compilerRoutes", 'Routes'), ("compilerStore", 'Store'), ("compilerLogger", 'Logger')])):  #48 (line in Coconut source)
    """
    data CompilerRead = CompilerRead {
        compilerConfig :: Configuration,
        compilerUnderlying :: Identifier,  -- the item that's being made
        compilerProvider :: Provider,
        compilerUniverse :: Set Identifier,  -- every item that there is
        compilerRoutes :: Routes,
        compilerStore :: Store,
        compilerLogger :: Logger
    }
    """  #67 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('compilerConfig', 'compilerUnderlying', 'compilerProvider', 'compilerUniverse', 'compilerRoutes', 'compilerStore', 'compilerLogger')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        compilerConfig: Configuration  #48 (line in Coconut source)
        compilerUnderlying: Identifier  #48 (line in Coconut source)
        compilerProvider: Provider  #48 (line in Coconut source)
        compilerUniverse: Set[Identifier]  #48 (line in Coconut source)
        compilerRoutes: Routes  #48 (line in Coconut source)
        compilerStore: Store  #48 (line in Coconut source)
        compilerLogger: Logger  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compilerConfig, compilerUnderlying, compilerProvider, compilerUniverse, compilerRoutes, compilerStore, compilerLogger,) = _coconut.data_field_getters(7)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compilerConfig', 'compilerUnderlying', 'compilerProvider', 'compilerUniverse', 'compilerRoutes', 'compilerStore', 'compilerLogger'))  #48 (line in Coconut source)

class CompilerWrite(_coconut.NamedTuple("CompilerWrite", [("compilerDependencies", 'T.Tuple[Dependency, ...]'), ("compilerCacheHits", 'int')])):  #70 (line in Coconut source)
    """
    data CompilerWrite = CompilerWrite {compilerDependencies :: [Dependency], compilerCacheHits :: Int}
    """  #76 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('compilerDependencies', 'compilerCacheHits')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        compilerDependencies: T.Tuple[Dependency, ...]  #70 (line in Coconut source)
        compilerCacheHits: int  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compilerDependencies, compilerCacheHits,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    def __new__(cls,  #70 (line in Coconut source)
        compilerDependencies: T.Tuple[Dependency, ...]=(),  #71 (line in Coconut source)
        compilerCacheHits: int=0):  #72 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (compilerDependencies, compilerCacheHits))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #70 (line in Coconut source)
        _field_defaults = {"compilerDependencies": __new__.__defaults__[0], "compilerCacheHits": __new__.__defaults__[1]}  #70 (line in Coconut source)

    def __mappend__(self, other: CompilerWrite) -> CompilerWrite:  #78 (line in Coconut source)
        return CompilerWrite(  #78 (line in Coconut source)
            (*self.compilerDependencies, *other.compilerDependencies),  #79 (line in Coconut source)
            self.compilerCacheHits + other.compilerCacheHits)  #80 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    def __mempty__() -> CompilerWrite:  #84 (line in Coconut source)
        return CompilerWrite()  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compilerDependencies', 'compilerCacheHits'))  #84 (line in Coconut source)

_NOTHING_WRITTEN = CompilerWrite()  #87 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_CompilerErrors: 'CompilerErrors[_coconut.typing.Any]'  #90 (line in Coconut source)
class _coconut_union_CompilerErrors(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_E_0]):  #90 (line in Coconut source)
    """
    data CompilerErrors a = CompilationFailure (NonEmpty a) | CompilationNoResult [a]
    -- a mistake, or that there's just nothing here, as for a field that an
    --  item doesn't have, which isn't one
    """  #95 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    if TYPE_CHECKING:  #90 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_CompilerErrors[_coconut.typing.Any]], ...]]'  #90 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompilerErrors[_coconut.typing.Any]]]'  #90 (line in Coconut source)
    else:  #90 (line in Coconut source)
        _coconut_union_variants = ('CompilationFailure', 'CompilationNoResult')  #90 (line in Coconut source)

    if TYPE_CHECKING:  #100 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[CompilationFailure[_coconut_typevar_E_0], CompilationNoResult[_coconut_typevar_E_0]], func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_R_0]) -> CompilerErrors[_coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #100 (line in Coconut source)
                if _coconut.isinstance(self, CompilationFailure) or _coconut.isinstance(self, CompilationNoResult):  #100 (line in Coconut source)
                    pass  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #100 (line in Coconut source)
            if _coconut.isinstance(self, CompilationFailure):  #102 (line in Coconut source)
                _coconut_case_messages_0 = self.messages  #102 (line in Coconut source)
                return CompilationFailure(  #102 (line in Coconut source)
                    [*map(func, _coconut_case_messages_0),])  #103 (line in Coconut source)
            if _coconut.isinstance(self, CompilationNoResult):  #105 (line in Coconut source)
                _coconut_case_messages_1 = self.messages  #105 (line in Coconut source)
                return CompilationNoResult(  #105 (line in Coconut source)
                    [*map(func, _coconut_case_messages_1),])  #106 (line in Coconut source)


            raise _coconut.NotImplementedError  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #100 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #100 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
            if not _coconut_match_check_0:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #102 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, CompilationFailure):  #102 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CompilationFailure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, CompilationFailure, 'CompilationFailure', 1)  #102 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #102 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #102 (line in Coconut source)
                            _coconut_match_set_name_messages = _coconut_match_temp_2[0]  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    messages = _coconut_match_set_name_messages  #102 (line in Coconut source)
                    func = _coconut_match_set_name_func  #102 (line in Coconut source)

                    return CompilationFailure(  #102 (line in Coconut source)
                        [*map(func, messages),])  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #105 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, CompilationNoResult):  #105 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is CompilationNoResult and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, CompilationNoResult, 'CompilationNoResult', 1)  #105 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #105 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_messages = _coconut_match_temp_5[0]  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    messages = _coconut_match_set_name_messages  #105 (line in Coconut source)
                    func = _coconut_match_set_name_func  #105 (line in Coconut source)

                    return CompilationNoResult(  #105 (line in Coconut source)
                        [*map(func, messages),])  #106 (line in Coconut source)



            if _coconut_match_check_0 is False:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[R]', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #90 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CompilerErrors = _coconut.class_named(_coconut_py_str('CompilerErrors'))(_coconut_union_CompilerErrors)  #90 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields_CompilationFailure(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0]):  #96 (line in Coconut source)
        __match_args__ = ('messages',)  #96 (line in Coconut source)
        def __new__(cls, messages: '_coconut.typing.Sequence[_coconut_typevar_E_0]'):  #96 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def messages(self) -> '_coconut.typing.Sequence[_coconut_typevar_E_0]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields_CompilationFailure(_coconut.NamedTuple("CompilationFailure", [("messages", '_coconut.typing.Sequence[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_E_0]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class CompilationFailure(_coconut_union_CompilerErrors[_coconut_typevar_E_0], _coconut_data_fields_CompilationFailure[_coconut_typevar_E_0], _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('messages',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        messages: _coconut.typing.Sequence[_coconut_typevar_E_0]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messages,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messages',))  #96 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields_CompilationNoResult(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0]):  #97 (line in Coconut source)
        __match_args__ = ('messages',)  #97 (line in Coconut source)
        def __new__(cls, messages: '_coconut.typing.Sequence[_coconut_typevar_E_0]'):  #97 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def messages(self) -> '_coconut.typing.Sequence[_coconut_typevar_E_0]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields_CompilationNoResult(_coconut.NamedTuple("CompilationNoResult", [("messages", '_coconut.typing.Sequence[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_E_0]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class CompilationNoResult(_coconut_union_CompilerErrors[_coconut_typevar_E_0], _coconut_data_fields_CompilationNoResult[_coconut_typevar_E_0], _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('messages',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        messages: _coconut.typing.Sequence[_coconut_typevar_E_0]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messages,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messages',))  #97 (line in Coconut source)

if TYPE_CHECKING:  #90 (line in Coconut source)
    CompilerErrors: _coconut.typing.TypeAlias = _coconut.typing.Union[CompilationFailure[_coconut_typevar_E_0], CompilationNoResult[_coconut_typevar_E_0]]  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    _coconut_union_CompilerErrors.__union_variants__ = (CompilationFailure, CompilationNoResult)  #90 (line in Coconut source)
    _coconut_union_CompilerErrors.__union__ = _coconut_union_CompilerErrors  #90 (line in Coconut source)
    CompilerErrors = _coconut_union_CompilerErrors  #90 (line in Coconut source)

if TYPE_CHECKING:  #110 (line in Coconut source)
    _coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #110 (line in Coconut source)
    def compilerErrorMessages(errors: CompilerErrors[_coconut_typevar_E_1]) -> _coconut.typing.Sequence[_coconut_typevar_E_1]:  #110 (line in Coconut source)
        """
    compilerErrorMessages :: CompilerErrors a -> [a]
    """  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(errors, CompilationFailure) or _coconut.isinstance(errors, CompilationNoResult):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(errors)  #110 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationFailure):  #115 (line in Coconut source)
            _coconut_case_messages_2 = errors.messages  #115 (line in Coconut source)
            return _coconut_case_messages_2  #115 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationNoResult):  #116 (line in Coconut source)
            _coconut_case_messages_3 = errors.messages  #116 (line in Coconut source)
            return _coconut_case_messages_3  #116 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_match_params('1 errors')  #110 (line in Coconut source)
    def compilerErrorMessages(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """
    compilerErrorMessages :: CompilerErrors a -> [a]
    """  #110 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CompilationFailure):  #115 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is CompilationFailure and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, CompilationFailure, 'CompilationFailure', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_messages = _coconut_match_temp_7[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                messages = _coconut_match_set_name_messages  #115 (line in Coconut source)

                return messages  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CompilationNoResult):  #116 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is CompilationNoResult and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, CompilationNoResult, 'CompilationNoResult', 1)  #116 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_messages = _coconut_match_temp_9[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                messages = _coconut_match_set_name_messages  #116 (line in Coconut source)

                return messages  #116 (line in Coconut source)



        if _coconut_match_check_1 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def compilerErrorMessages[E]', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #119 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_type_first_CompilerResult(_coconut.type_first['CompilerResult']): pass  # pyright: ignore[reportMissingTypeArgument]  #119 (line in Coconut source)
class _coconut_union_CompilerResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #119 (line in Coconut source)
    """
    data CompilerResult a
        = CompilerDone a CompilerWrite
        | CompilerSnapshot Snapshot (Compiler a)
        | CompilerRequire [(Identifier, Snapshot)] (Compiler a)
        | CompilerError (CompilerErrors String)
    """  #126 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_CompilerResult[_coconut.typing.Any]], ...]]'  #119 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompilerResult[_coconut.typing.Any]]]'  #119 (line in Coconut source)
    else:  #119 (line in Coconut source)
        _coconut_union_variants = ('CompilerDone', 'CompilerSnapshot', 'CompilerRequire', 'CompilerError')  #119 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CompilerResult = _coconut.class_named(_coconut_py_str('CompilerResult'))(_coconut_union_CompilerResult)  #119 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    class _coconut_data_tuple_CompilerDone(_coconut.typing.Tuple['_coconut_typevar_A_0', 'CompilerWrite'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
        pass  #127 (line in Coconut source)
    class _coconut_data_fields_CompilerDone(_coconut_type_first_CompilerResult, _coconut_data_tuple_CompilerDone[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
        __match_args__ = ('value', 'written')  #127 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', written: 'CompilerWrite'):  #127 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
        @_coconut.property  #127 (line in Coconut source)
        def written(self) -> 'CompilerWrite':  #127 (line in Coconut source)
            raise _coconut.NotImplementedError()  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    class _coconut_data_fields_CompilerDone(_coconut.NamedTuple("CompilerDone", [("value", '_coconut_typevar_A_0'), ("written", 'CompilerWrite')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #127 (line in Coconut source)
        __slots__ = ()  #127 (line in Coconut source)
class CompilerDone(_coconut_union_CompilerResult[_coconut_typevar_A_0], _coconut_data_fields_CompilerDone[_coconut_typevar_A_0], _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('value', 'written')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        value: _coconut_typevar_A_0  #127 (line in Coconut source)
        written: CompilerWrite  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, written,) = _coconut.data_field_getters(2)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'written'))  #127 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_tuple_CompilerSnapshot(_coconut.typing.Tuple['Snapshot', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        pass  #128 (line in Coconut source)
    class _coconut_data_fields_CompilerSnapshot(_coconut_type_first_CompilerResult, _coconut_data_tuple_CompilerSnapshot[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __match_args__ = ('snapshot', 'rest')  #128 (line in Coconut source)
        def __new__(cls, snapshot: 'Snapshot', rest: 'T.Any') -> 'CompilerSnapshot[_coconut.typing.Any]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def snapshot(self) -> 'Snapshot':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def rest(self) -> 'T.Any':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_CompilerSnapshot(_coconut.NamedTuple("CompilerSnapshot", [("snapshot", 'Snapshot'), ("rest", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class CompilerSnapshot(_coconut_union_CompilerResult[_coconut_typevar_A_0], _coconut_data_fields_CompilerSnapshot[_coconut_typevar_A_0], _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('snapshot', 'rest')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        snapshot: Snapshot  #128 (line in Coconut source)
        rest: T.Any  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (snapshot, rest,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('snapshot', 'rest'))  #128 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    class _coconut_data_tuple_CompilerRequire(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[Identifier, Snapshot])]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
        pass  #129 (line in Coconut source)
    class _coconut_data_fields_CompilerRequire(_coconut_type_first_CompilerResult, _coconut_data_tuple_CompilerRequire[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
        __match_args__ = ('needed', 'rest')  #129 (line in Coconut source)
        def __new__(cls, needed: '_coconut.typing.Sequence[(_coconut.typing.Tuple[Identifier, Snapshot])]', rest: 'T.Any') -> 'CompilerRequire[_coconut.typing.Any]':  #129 (line in Coconut source)
            raise _coconut.NotImplementedError()  #129 (line in Coconut source)
        @_coconut.property  #129 (line in Coconut source)
        def needed(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[Identifier, Snapshot])]':  #129 (line in Coconut source)
            raise _coconut.NotImplementedError()  #129 (line in Coconut source)
        @_coconut.property  #129 (line in Coconut source)
        def rest(self) -> 'T.Any':  #129 (line in Coconut source)
            raise _coconut.NotImplementedError()  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    class _coconut_data_fields_CompilerRequire(_coconut.NamedTuple("CompilerRequire", [("needed", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Identifier, Snapshot])]'), ("rest", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #129 (line in Coconut source)
        __slots__ = ()  #129 (line in Coconut source)
class CompilerRequire(_coconut_union_CompilerResult[_coconut_typevar_A_0], _coconut_data_fields_CompilerRequire[_coconut_typevar_A_0], _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('needed', 'rest')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        needed: _coconut.typing.Sequence[(_coconut.typing.Tuple[Identifier, Snapshot])]  #129 (line in Coconut source)
        rest: T.Any  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (needed, rest,) = _coconut.data_field_getters(2)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('needed', 'rest'))  #129 (line in Coconut source)
if TYPE_CHECKING:  #130 (line in Coconut source)
    class _coconut_data_tuple_CompilerError(_coconut.typing.Tuple[_coconut.typing.Union['CompilerErrors[str]', '_coconut_never_type_CompilerResult']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
        pass  #130 (line in Coconut source)
    class _coconut_data_fields_CompilerError(_coconut_type_first_CompilerResult, _coconut_data_tuple_CompilerError[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
        __match_args__ = ('errors',)  #130 (line in Coconut source)
        def __new__(cls, errors: 'CompilerErrors[str]') -> 'CompilerError[_coconut.typing.Any]':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
        @_coconut.property  #130 (line in Coconut source)
        def errors(self) -> 'CompilerErrors[str]':  #130 (line in Coconut source)
            raise _coconut.NotImplementedError()  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    class _coconut_data_fields_CompilerError(_coconut.NamedTuple("CompilerError", [("errors", 'CompilerErrors[str]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #130 (line in Coconut source)
        __slots__ = ()  #130 (line in Coconut source)
class CompilerError(_coconut_union_CompilerResult[_coconut_typevar_A_0], _coconut_data_fields_CompilerError[_coconut_typevar_A_0], _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('errors',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        errors: CompilerErrors[str]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errors,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errors',))  #130 (line in Coconut source)


# What a Compiler is, other than a result:


if TYPE_CHECKING:  #119 (line in Coconut source)
    _coconut_never_type_CompilerResult: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_CompilerDone[_coconut.typing.Any], _coconut_data_tuple_CompilerSnapshot[_coconut.typing.Any], _coconut_data_tuple_CompilerRequire[_coconut.typing.Any], _coconut_data_tuple_CompilerError[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #119 (line in Coconut source)
    CompilerResult: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_CompilerResult, CompilerDone[_coconut_typevar_A_0], CompilerSnapshot[_coconut_typevar_A_0], CompilerRequire[_coconut_typevar_A_0], CompilerError[_coconut_typevar_A_0]]  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    _coconut_union_CompilerResult.__union_variants__ = (CompilerDone, CompilerSnapshot, CompilerRequire, CompilerError)  #119 (line in Coconut source)
    _coconut_union_CompilerResult.__union__ = _coconut_union_CompilerResult  #119 (line in Coconut source)
    CompilerResult = _coconut_union_CompilerResult  #119 (line in Coconut source)

class _Asking(_coconut.collections.namedtuple("_Asking", ())):  #136 (line in Coconut source)
    """The CompilerRead."""  #137 (line in Coconut source)


    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ()  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)

class _Doing(_coconut.NamedTuple("_Doing", [("io", 'IO[T.Any]')])):  #140 (line in Coconut source)
    """The result of an effect."""  #141 (line in Coconut source)


    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('io',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        io: IO[T.Any]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('io',))  #140 (line in Coconut source)

class _Bound(_coconut.NamedTuple("_Bound", [("first", 'Compiler[T.Any]'), ("then", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #144 (line in Coconut source)
    """What a function makes of the result of another."""  #145 (line in Coconut source)


    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('first', 'then')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        first: Compiler[T.Any]  #144 (line in Coconut source)
        then: _coconut.typing.Callable[[T.Any], T.Any]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, then,) = _coconut.data_field_getters(2)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'then'))  #144 (line in Coconut source)

class _Catching(_coconut.NamedTuple("_Catching", [("first", 'Compiler[T.Any]'), ("handler", '_coconut.typing.Callable[[CompilerErrors[str]], T.Any]')])):  #148 (line in Coconut source)
    """Another one, or, if that has errors, what a function makes of them."""  #149 (line in Coconut source)


    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('first', 'handler')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        first: Compiler[T.Any]  #148 (line in Coconut source)
        handler: _coconut.typing.Callable[[CompilerErrors[str]], T.Any]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, handler,) = _coconut.data_field_getters(2)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'handler'))  #148 (line in Coconut source)

class _Going(_coconut.NamedTuple("_Going", [("node", 'T.Any'), ("frames", '_Frames'), ("written", 'CompilerWrite')])):  #152 (line in Coconut source)
    """One that has begun already."""  #153 (line in Coconut source)


    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('node', 'frames', 'written')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        node: T.Any  #152 (line in Coconut source)
        frames: _Frames  #152 (line in Coconut source)
        written: CompilerWrite  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node, frames, written,) = _coconut.data_field_getters(3)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node', 'frames', 'written'))  #152 (line in Coconut source)

class _Handler(_coconut.NamedTuple("_Handler", [("handler", '_coconut.typing.Callable[[CompilerErrors[str]], T.Any]'), ("written", 'CompilerWrite')])):  #156 (line in Coconut source)
    """What to do about an error, and what had been written before the action that might have it."""  #157 (line in Coconut source)


    #: What's left to do, first things first: functions of the last result, and _Handlers
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('handler', 'written')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        handler: _coconut.typing.Callable[[CompilerErrors[str]], T.Any]  #156 (line in Coconut source)
        written: CompilerWrite  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler, written,) = _coconut.data_field_getters(2)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler', 'written'))  #156 (line in Coconut source)

if TYPE_CHECKING:  #161 (line in Coconut source)
    _Frames = _coconut.TypeAliasType("_Frames", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    _Frames = _coconut_type_alias('_Frames', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #161 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #174 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #195 (line in Coconut source)
if TYPE_CHECKING:  #164 (line in Coconut source)
    class _coconut_data_fields_Compiler(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #164 (line in Coconut source)
        __match_args__ = ('node',)  #164 (line in Coconut source)
        def __new__(cls, node: 'T.Any') -> 'Compiler[_coconut.typing.Any]':  #164 (line in Coconut source)
            raise _coconut.NotImplementedError()  #164 (line in Coconut source)
        @_coconut.property  #164 (line in Coconut source)
        def node(self) -> 'T.Any':  #164 (line in Coconut source)
            raise _coconut.NotImplementedError()  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    class _coconut_data_fields_Compiler(_coconut.NamedTuple("Compiler", [("node", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #164 (line in Coconut source)
        __slots__ = ()  #164 (line in Coconut source)
class Compiler(_coconut_data_fields_Compiler[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #164 (line in Coconut source)
    """
    newtype Compiler a
    -- the way to make something for a site. What it loads and what metadata
    --  it looks at is recorded, so that it's only made again if that changes
    """  #169 (line in Coconut source)

    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('node',)  #164 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        node: T.Any  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #164 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #164 (line in Coconut source)
        __iter_getitem__ = None  #164 (line in Coconut source)

    @staticmethod  #171 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Compiler[_coconut_typevar_B_0]:  #172 (line in Coconut source)
        return Compiler(CompilerDone(x, _NOTHING_WRITTEN))  #172 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Compiler[_coconut_typevar_B_1]]) -> Compiler[_coconut_typevar_B_1]:  #174 (line in Coconut source)
        return Compiler(  #174 (line in Coconut source)
            _Bound(self, func))  #175 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> Compiler[_coconut_typevar_B_2]:  #178 (line in Coconut source)
        return Compiler(  #178 (line in Coconut source)
            _Bound(self, _coconut_base_compose(func, (Compiler.__pure__, 0, False))))  #179 (line in Coconut source)


    @staticmethod  #182 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def __fail__(msg: str) -> Compiler[T.Any]:  #183 (line in Coconut source)
        return _coconut_tail_call_of(compilerThrow)([msg,])  #183 (line in Coconut source)


    @staticmethod  #185 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def __empty__() -> Compiler[T.Any]:  #186 (line in Coconut source)
        return _coconut_tail_call_of(compilerNoResult)([])  #186 (line in Coconut source)


    @_coconut_tco  #188 (line in Coconut source)
    def __alt__(  #188 (line in Coconut source)
        self, other: Compiler[_coconut_typevar_B_3]) -> Compiler[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #189 (line in Coconut source)
        return _coconut_tail_call_of(compilerCatch)(  #188 (line in Coconut source)
            self, lambda first: compilerCatch(other, lambda second: _neither(first, second)))  #189 (line in Coconut source)


    @staticmethod  #192 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def __throwError__(messages: _coconut.typing.Sequence[str]) -> Compiler[T.Any]:  #193 (line in Coconut source)
        return _coconut_tail_call_of(compilerThrow)(messages)  #193 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def __catchError__(  #195 (line in Coconut source)
        self, handler: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Compiler[_coconut_typevar_B_4]]) -> Compiler[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #199 (line in Coconut source)
        return _coconut_tail_call_of(compilerCatch)(  #198 (line in Coconut source)
            self, _coconut_base_compose(compilerErrorMessages, (handler, 0, False)))  #199 (line in Coconut source)


    @staticmethod  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def __getMetadata__(  #203 (line in Coconut source)
        name: Identifier  #204 (line in Coconut source)
        ) -> Compiler[Metadata]:  #205 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(  #207 (line in Coconut source)
            compilerTellDependencies(  #205 (line in Coconut source)
            [metadataDependency(IdentifierDependency(name)),]),  #206 (line in Coconut source)
            compilerAsk.__bind__(  #207 (line in Coconut source)
            lambda read: compilerUnsafeIO(resourceMetadata(read.compilerProvider, name))))  #208 (line in Coconut source)


    @staticmethod  #211 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def __getMatches__(pattern: Pattern) -> Compiler[T.List[Identifier]]:  #212 (line in Coconut source)
        return _coconut_tail_call_of(_matching)(  #212 (line in Coconut source)
            KindContent(), pattern)  #213 (line in Coconut source)


    @staticmethod  #216 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def __getAllMetadata__(  #217 (line in Coconut source)
        pattern: Pattern  #218 (line in Coconut source)
        ) -> Compiler[T.List[(_coconut.typing.Tuple[Identifier, Metadata])]]:  #219 (line in Coconut source)
        return _coconut_tail_call_of(_matching(  #219 (line in Coconut source)
            KindMetadata(), pattern  #220 (line in Coconut source)
            ).__bind__)(lambda names: asCompiler(mapM(  #221 (line in Coconut source)
            lambda name: Compiler.__getMetadata__(name).__fmap__(lambda metadata: (name, metadata)),  #222 (line in Coconut source)
            names)))  #223 (line in Coconut source)


    def __repr__(self) -> str:  #226 (line in Coconut source)
        return "<Compiler>"  #226 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node',))  #226 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def _matching(kind: DependencyKind, pattern: Pattern) -> Compiler[T.List[Identifier]]:  #229 (line in Coconut source)
    return _coconut_tail_call_of(compilerAsk.__bind__)(lambda read: _found(kind, pattern, frozenset(  #230 (line in Coconut source)
        filterMatches(pattern, read.compilerUniverse))))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching)  #229 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _found(  #235 (line in Coconut source)
    kind: DependencyKind,  #236 (line in Coconut source)
    pattern: Pattern,  #237 (line in Coconut source)
    names: Set[Identifier]  #238 (line in Coconut source)
    ) -> Compiler[T.List[Identifier]]:  #239 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(compilerTellDependencies([  #240 (line in Coconut source)
        DependsOn(kind, PatternDependency(pattern, names)),]),  #241 (line in Coconut source)
        Compiler.__pure__(sorted(names)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #235 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _neither(first: CompilerErrors[str], second: CompilerErrors[str]) -> Compiler[T.Any]:  #245 (line in Coconut source)
        """The errors of two compilers, where a mistake counts for more than having no result."""  #245 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #245 (line in Coconut source)
            if _coconut.isinstance(first, CompilationFailure):  #245 (line in Coconut source)
                if _coconut.isinstance(second, CompilationFailure) or _coconut.isinstance(second, CompilationNoResult):  #245 (line in Coconut source)
                    pass  #245 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut.match_must_be_total(second)  #245 (line in Coconut source)
            elif _coconut.isinstance(first, CompilationNoResult):  #245 (line in Coconut source)
                _coconut.match_unhandled(first)  #245 (line in Coconut source)
                if _coconut.isinstance(second, CompilationFailure) or _coconut.isinstance(second, CompilationNoResult):  #245 (line in Coconut source)
                    pass  #245 (line in Coconut source)
                else:  #245 (line in Coconut source)
                    _coconut.match_must_be_total(second)  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                _coconut.match_must_be_total(first)  #245 (line in Coconut source)
        if _coconut.isinstance(first, CompilationFailure) and _coconut.isinstance(second, CompilationFailure):  #248 (line in Coconut source)
            _coconut_case_xs_0 = first.messages  #248 (line in Coconut source)
            _coconut_case_ys_0 = second.messages  #248 (line in Coconut source)
            return compilerThrow([*_coconut_case_xs_0, *_coconut_case_ys_0])  #248 (line in Coconut source)
        if _coconut.isinstance(first, CompilationFailure) and _coconut.isinstance(second,  #250 (line in Coconut source)
            CompilationNoResult):  #251 (line in Coconut source)
            _coconut_case_xs_1 = first.messages  #252 (line in Coconut source)
            _coconut_case_ys_1 = second.messages  #252 (line in Coconut source)
            return (seqM)(_suppressed(_coconut_case_ys_1), compilerThrow(_coconut_case_xs_1))  #252 (line in Coconut source)
        if _coconut.isinstance(first, CompilationNoResult) and _coconut.isinstance(second,  #254 (line in Coconut source)
            CompilationFailure):  #255 (line in Coconut source)
            _coconut_case_xs_2 = first.messages  #256 (line in Coconut source)
            _coconut_case_ys_2 = second.messages  #256 (line in Coconut source)
            return (seqM)(_suppressed(_coconut_case_xs_2), compilerThrow(_coconut_case_ys_2))  #256 (line in Coconut source)
        if _coconut.isinstance(first, CompilationNoResult) and _coconut.isinstance(second, CompilationNoResult):  #257 (line in Coconut source)
            _coconut_case_xs_3 = first.messages  #257 (line in Coconut source)
            _coconut_case_ys_3 = second.messages  #257 (line in Coconut source)
            return compilerNoResult([*_coconut_case_xs_3, *_coconut_case_ys_3])  #257 (line in Coconut source)


        raise _coconut.NotImplementedError  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('2 first, second', {"first": 'CompilerErrors[str]', "second": 'CompilerErrors[str]', "return": 'Compiler[T.Any]'})  #245 (line in Coconut source)
    def _neither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        """The errors of two compilers, where a mistake counts for more than having no result."""  #245 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        if not _coconut_match_check_2:  #248 (line in Coconut source)
            if not TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], CompilationFailure)) if _coconut_match_args_len == 2 else False  #248 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #248 (line in Coconut source)
                if _coconut_match_args_len == 2:  #248 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #248 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #248 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, CompilationFailure))) and (_coconut.isinstance(_coconut_match_temp_11, CompilationFailure)):  #248 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is CompilationFailure and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, CompilationFailure, 'CompilationFailure', 1)  #248 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is CompilationFailure and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, CompilationFailure, 'CompilationFailure', 1)  #248 (line in Coconut source)
                        if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #248 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_12[0]  #248 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_13[0]  #248 (line in Coconut source)
                            if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                _coconut_match_check_2 = True  #248 (line in Coconut source)
                if _coconut_match_check_2:  #248 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #248 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #248 (line in Coconut source)

                    return _coconut_tail_call_of(compilerThrow)([*xs, *ys])  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #249 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #252 (line in Coconut source)
                if _coconut_match_args_len == 2:  #249 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #249 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #249 (line in Coconut source)
                    if ((not TYPE_CHECKING or  #249 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_14, CompilationFailure))) and (_coconut.isinstance(_coconut_match_temp_15, CompilationNoResult)):  #250 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is CompilationFailure and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, CompilationFailure, 'CompilationFailure', 1)  #249 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is CompilationNoResult and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, CompilationNoResult, 'CompilationNoResult', 1)  #249 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #249 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_16[0]  #249 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_17[0]  #249 (line in Coconut source)
                            if not _coconut_match_kwargs:  #249 (line in Coconut source)
                                _coconut_match_check_2 = True  #249 (line in Coconut source)
                if _coconut_match_check_2:  #249 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #249 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #249 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(_suppressed(ys), compilerThrow(xs))  #252 (line in Coconut source)

        if not _coconut_match_check_2:  #253 (line in Coconut source)
            if not TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0],  #253 (line in Coconut source)
                    CompilationNoResult)) if _coconut_match_args_len == 2 else False  #254 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #256 (line in Coconut source)
                if _coconut_match_args_len == 2:  #253 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #253 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #253 (line in Coconut source)
                    if ((not TYPE_CHECKING or  #253 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_18, CompilationNoResult))) and (_coconut.isinstance(_coconut_match_temp_19, CompilationFailure)):  #254 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is CompilationNoResult and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, CompilationNoResult, 'CompilationNoResult', 1)  #253 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is CompilationFailure and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, CompilationFailure, 'CompilationFailure', 1)  #253 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #253 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_20[0]  #253 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_21[0]  #253 (line in Coconut source)
                            if not _coconut_match_kwargs:  #253 (line in Coconut source)
                                _coconut_match_check_2 = True  #253 (line in Coconut source)
                if _coconut_match_check_2:  #253 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #253 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #253 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(_suppressed(xs), compilerThrow(ys))  #256 (line in Coconut source)

        if not _coconut_match_check_2:  #257 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #257 (line in Coconut source)
                if _coconut_match_args_len == 2:  #257 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #257 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #257 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, CompilationNoResult))) and (_coconut.isinstance(_coconut_match_temp_23, CompilationNoResult)):  #257 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is CompilationNoResult and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, CompilationNoResult, 'CompilationNoResult', 1)  #257 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is CompilationNoResult and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, CompilationNoResult, 'CompilationNoResult', 1)  #257 (line in Coconut source)
                        if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #257 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_24[0]  #257 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_25[0]  #257 (line in Coconut source)
                            if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                _coconut_match_check_2 = True  #257 (line in Coconut source)
                if _coconut_match_check_2:  #257 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #257 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #257 (line in Coconut source)

                    return _coconut_tail_call_of(compilerNoResult)([*xs, *ys])  #257 (line in Coconut source)



        if _coconut_match_check_2 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _neither', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




@_coconut_tco  #260 (line in Coconut source)
def _suppressed(messages: _coconut.typing.Sequence[str]) -> Compiler[Unit]:  #260 (line in Coconut source)
    return _coconut_tail_call_of(compilerDebugEntries)(  #260 (line in Coconut source)
        "Hakyll.Core.Compiler.Internal: Alternative fail suppressed", messages)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_suppressed)  #260 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def asCompiler(m: T.Any) -> Compiler[T.Any]:  #265 (line in Coconut source)
    """The Compiler that a placeholder, such as pure(x), stands for."""  #266 (line in Coconut source)
    if (_coconut.isinstance)(m, Compiler):  #267 (line in Coconut source)
        return m  #267 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _unit)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asCompiler)  #265 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def runCompiler(compiler: Compiler[_coconut_typevar_A_2], read: CompilerRead) -> IO[CompilerResult[_coconut_typevar_A_2]]:  #270 (line in Coconut source)
    """
    runCompiler :: Compiler a -> CompilerRead -> IO (CompilerResult a)
    -- where an exception is a CompilerError
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_safely(compiler, read))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCompiler)  #270 (line in Coconut source)


def _run_safely(compiler: Compiler[T.Any], read: CompilerRead) -> CompilerResult[T.Any]:  #278 (line in Coconut source)
    try:  #279 (line in Coconut source)
        return _run(read, asCompiler(compiler).node, None, _NOTHING_WRITTEN)  #280 (line in Coconut source)
    except Exception as err:  #281 (line in Coconut source)
        return CompilerError(CompilationFailure([_described(err),]))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_safely)  #278 (line in Coconut source)


def _described(err: Exception) -> str:  #285 (line in Coconut source)
    return f"{type(err).__name__}: {err}" if str(err) else type(err).__name__  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #285 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def _run(  #289 (line in Coconut source)
    read: CompilerRead,  #290 (line in Coconut source)
    node: T.Any,  #291 (line in Coconut source)
    frames: _Frames,  #292 (line in Coconut source)
    written: CompilerWrite  #293 (line in Coconut source)
    ) -> CompilerResult[T.Any]:  #294 (line in Coconut source)
    while True:  #289 (line in Coconut source)
        _coconut_case_match_to_0 = node  #295 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #296 (line in Coconut source)
            _coconut_match_set_name_first = _coconut.unmatched  #296 (line in Coconut source)
            _coconut_match_set_name_then = _coconut.unmatched  #296 (line in Coconut source)
            first = _coconut.unmatched  #296 (line in Coconut source)
            then = _coconut.unmatched  #296 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Bound):  #296 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Bound and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Bound, '_Bound', 2)  #296 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #296 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_26[0]  #296 (line in Coconut source)
                _coconut_match_set_name_then = _coconut_match_temp_26[1]  #296 (line in Coconut source)
                _coconut_case_match_check_0 = True  #296 (line in Coconut source)
        if _coconut_case_match_check_0:  #296 (line in Coconut source)
            first = _coconut_match_set_name_first  #296 (line in Coconut source)
            then = _coconut_match_set_name_then  #296 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #296 (line in Coconut source)
            try:  #297 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #297 (line in Coconut source)
            except _coconut.NameError:  #297 (line in Coconut source)
                _coconut_tre_check_0 = False  #297 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #297 (line in Coconut source)
                (read, node, frames, written,) = (read, asCompiler(first).node, (then, frames), written,)  #297 (line in Coconut source)
                continue  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                return _coconut_tail_call_of(_run)(read, asCompiler(first).node, (then, frames), written)  #297 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #298 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #298 (line in Coconut source)
                _coconut_match_set_name_more = _coconut.unmatched  #298 (line in Coconut source)
                x = _coconut.unmatched  #298 (line in Coconut source)
                more = _coconut.unmatched  #298 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CompilerDone):  #298 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CompilerDone and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, CompilerDone, 'CompilerDone', 2)  #298 (line in Coconut source)
                if _coconut_match_temp_27 is not None:  #298 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27[0]  #298 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_27[1]  #298 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #298 (line in Coconut source)
            if _coconut_case_match_check_0:  #298 (line in Coconut source)
                x = _coconut_match_set_name_x  #298 (line in Coconut source)
                more = _coconut_match_set_name_more  #298 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #298 (line in Coconut source)
                return _coconut_tail_call_of(_next)(  #299 (line in Coconut source)
                    read,  #300 (line in Coconut source)
                    x,  #301 (line in Coconut source)
                    frames,  #302 (line in Coconut source)
                    written if more is _NOTHING_WRITTEN else written.__mappend__(more))  #303 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #305 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Asking):  #305 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Asking and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, _Asking, '_Asking', 0)  #305 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #305 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #305 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #305 (line in Coconut source)
                return _coconut_tail_call_of(_next)(read, read, frames, written)  #306 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #307 (line in Coconut source)
                _coconut_match_set_name_io = _coconut.unmatched  #307 (line in Coconut source)
                io = _coconut.unmatched  #307 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Doing):  #307 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Doing and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Doing, '_Doing', 1)  #307 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #307 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_29[0]  #307 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #307 (line in Coconut source)
            if _coconut_case_match_check_0:  #307 (line in Coconut source)
                io = _coconut_match_set_name_io  #307 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #307 (line in Coconut source)
                return _coconut_tail_call_of(_next)(read, unIO(io), frames, written)  #308 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #309 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #309 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut.unmatched  #309 (line in Coconut source)
                first = _coconut.unmatched  #309 (line in Coconut source)
                handler = _coconut.unmatched  #309 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Catching):  #309 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Catching and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Catching, '_Catching', 2)  #309 (line in Coconut source)
                if _coconut_match_temp_30 is not None:  #309 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_30[0]  #309 (line in Coconut source)
                    _coconut_match_set_name_handler = _coconut_match_temp_30[1]  #309 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #309 (line in Coconut source)
            if _coconut_case_match_check_0:  #309 (line in Coconut source)
                first = _coconut_match_set_name_first  #309 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #309 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #309 (line in Coconut source)
                try:  #310 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #310 (line in Coconut source)
                except _coconut.NameError:  #310 (line in Coconut source)
                    _coconut_tre_check_0 = False  #310 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #310 (line in Coconut source)
                    (read, node, frames, written,) = (  #310 (line in Coconut source)
                        read,  #311 (line in Coconut source)
                        asCompiler(first).node,  #312 (line in Coconut source)
                        (_Handler(handler, written), frames),  #313 (line in Coconut source)
                        written,)  #314 (line in Coconut source)
                    continue  #310 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(  #310 (line in Coconut source)
                        read,  #311 (line in Coconut source)
                        asCompiler(first).node,  #312 (line in Coconut source)
                        (_Handler(handler, written), frames),  #313 (line in Coconut source)
                        written)  #314 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #316 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut.unmatched  #316 (line in Coconut source)
                errors = _coconut.unmatched  #316 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CompilerError):  #316 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CompilerError and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, CompilerError, 'CompilerError', 1)  #316 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #316 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_31[0]  #316 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #316 (line in Coconut source)
            if _coconut_case_match_check_0:  #316 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #316 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #316 (line in Coconut source)
                return _coconut_tail_call_of(_failed)(read, errors, frames)  #317 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #318 (line in Coconut source)
                _coconut_match_set_name_snapshot = _coconut.unmatched  #318 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #318 (line in Coconut source)
                snapshot = _coconut.unmatched  #318 (line in Coconut source)
                rest = _coconut.unmatched  #318 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CompilerSnapshot):  #318 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CompilerSnapshot and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, CompilerSnapshot, 'CompilerSnapshot', 2)  #318 (line in Coconut source)
                if _coconut_match_temp_32 is not None:  #318 (line in Coconut source)
                    _coconut_match_set_name_snapshot = _coconut_match_temp_32[0]  #318 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_32[1]  #318 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #318 (line in Coconut source)
            if _coconut_case_match_check_0:  #318 (line in Coconut source)
                snapshot = _coconut_match_set_name_snapshot  #318 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #318 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #318 (line in Coconut source)
                return CompilerSnapshot(  #319 (line in Coconut source)
                    snapshot, Compiler(_Going(asCompiler(rest).node, frames, written)))  #320 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #322 (line in Coconut source)
                _coconut_match_set_name_needed = _coconut.unmatched  #322 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #322 (line in Coconut source)
                needed = _coconut.unmatched  #322 (line in Coconut source)
                rest = _coconut.unmatched  #322 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CompilerRequire):  #322 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CompilerRequire and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, CompilerRequire, 'CompilerRequire', 2)  #322 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #322 (line in Coconut source)
                    _coconut_match_set_name_needed = _coconut_match_temp_33[0]  #322 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_33[1]  #322 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #322 (line in Coconut source)
            if _coconut_case_match_check_0:  #322 (line in Coconut source)
                needed = _coconut_match_set_name_needed  #322 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #322 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #322 (line in Coconut source)
                return CompilerRequire(  #323 (line in Coconut source)
                    needed, Compiler(_Going(asCompiler(rest).node, frames, written)))  #324 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #326 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #326 (line in Coconut source)
                _coconut_match_set_name_inner_frames = _coconut.unmatched  #326 (line in Coconut source)
                _coconut_match_set_name_before = _coconut.unmatched  #326 (line in Coconut source)
                inner = _coconut.unmatched  #326 (line in Coconut source)
                inner_frames = _coconut.unmatched  #326 (line in Coconut source)
                before = _coconut.unmatched  #326 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Going):  #326 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Going and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, _Going, '_Going', 3)  #326 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #326 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_34[0]  #326 (line in Coconut source)
                    _coconut_match_set_name_inner_frames = _coconut_match_temp_34[1]  #326 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_34[2]  #326 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #326 (line in Coconut source)
            if _coconut_case_match_check_0:  #326 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #326 (line in Coconut source)
                inner_frames = _coconut_match_set_name_inner_frames  #326 (line in Coconut source)
                before = _coconut_match_set_name_before  #326 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #326 (line in Coconut source)
                try:  #327 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #327 (line in Coconut source)
                except _coconut.NameError:  #327 (line in Coconut source)
                    _coconut_tre_check_0 = False  #327 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #327 (line in Coconut source)
                    (read, node, frames, written,) = (  #327 (line in Coconut source)
                        read, inner, _joined(inner_frames, frames), written.__mappend__(before),)  #328 (line in Coconut source)
                    continue  #327 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(  #327 (line in Coconut source)
                        read, inner, _joined(inner_frames, frames), written.__mappend__(before))  #328 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #330 (line in Coconut source)
            if TYPE_CHECKING:  #330 (line in Coconut source)
                assert not _coconut.isinstance(node, (_Bound, CompilerDone, _Asking, _Doing, _Catching, CompilerError, CompilerSnapshot, CompilerRequire, _Going))  #330 (line in Coconut source)
            raise TypeError(f"not a Compiler: {node!r}")  #331 (line in Coconut source)
        return None  #289 (line in Coconut source)

_coconut_recursive_func_0 = _run  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #289 (line in Coconut source)


def _joined(frames: _Frames, others: _Frames) -> _Frames:  #334 (line in Coconut source)
    return others if frames is None else frames if others is None else (  #335 (line in Coconut source)
        frames[0], _joined(frames[1], others))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #334 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _next(  #340 (line in Coconut source)
    read: CompilerRead,  #341 (line in Coconut source)
    x: T.Any,  #342 (line in Coconut source)
    frames: _Frames,  #343 (line in Coconut source)
    written: CompilerWrite  #344 (line in Coconut source)
    ) -> CompilerResult[T.Any]:  #345 (line in Coconut source)
    while True:  #340 (line in Coconut source)
        if frames is None:  #346 (line in Coconut source)
            return CompilerDone(x, written)  #347 (line in Coconut source)
        frame, rest = frames  #348 (line in Coconut source)
        if (_coconut.isinstance)(frame, _Handler):  #349 (line in Coconut source)
            try:  #350 (line in Coconut source)
                _coconut_tre_check_0 = _next is _coconut_recursive_func_1  #350 (line in Coconut source)
            except _coconut.NameError:  #350 (line in Coconut source)
                _coconut_tre_check_0 = False  #350 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #350 (line in Coconut source)
                (read, x, frames, written,) = (read, x, rest, written,)  #350 (line in Coconut source)
                continue  #350 (line in Coconut source)
            else:  #350 (line in Coconut source)
                return _coconut_tail_call_of(_next)(read, x, rest, written)  #350 (line in Coconut source)

        return _coconut_tail_call_of(_run)(read, asCompiler(frame(x)).node, rest, written)  #351 (line in Coconut source)
        return None  #340 (line in Coconut source)


_coconut_recursive_func_1 = _next  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #340 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _failed(  #354 (line in Coconut source)
    read: CompilerRead,  #355 (line in Coconut source)
    errors: CompilerErrors[str],  #356 (line in Coconut source)
    frames: _Frames  #357 (line in Coconut source)
    ) -> CompilerResult[T.Any]:  #358 (line in Coconut source)
    while True:  #354 (line in Coconut source)
        if frames is None:  #359 (line in Coconut source)
            return CompilerError(errors)  #360 (line in Coconut source)
        frame, rest = frames  #361 (line in Coconut source)
        if (_coconut.isinstance)(frame, _Handler):  #362 (line in Coconut source)
            return _coconut_tail_call_of(_run)(read, asCompiler(frame.handler(errors)).node, rest, frame.written)  #363 (line in Coconut source)
        try:  #364 (line in Coconut source)
            _coconut_tre_check_0 = _failed is _coconut_recursive_func_2  #364 (line in Coconut source)
        except _coconut.NameError:  #364 (line in Coconut source)
            _coconut_tre_check_0 = False  #364 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #364 (line in Coconut source)
            (read, errors, frames,) = (read, errors, rest,)  #364 (line in Coconut source)
            continue  #364 (line in Coconut source)
        else:  #364 (line in Coconut source)
            return _coconut_tail_call_of(_failed)(read, errors, rest)  #364 (line in Coconut source)
        return None  #354 (line in Coconut source)


_coconut_recursive_func_2 = _failed  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #354 (line in Coconut source)


_unit: Compiler[Unit] = Compiler.__pure__(())  #367 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #367 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #370 (line in Coconut source)

def compilerResult(result: CompilerResult[_coconut_typevar_A_3]) -> Compiler[_coconut_typevar_A_3]:  #370 (line in Coconut source)
    """
    compilerResult :: CompilerResult a -> Compiler a
    """  #373 (line in Coconut source)
    return Compiler(result)  #374 (line in Coconut source)


#: compilerAsk :: Compiler CompilerRead
if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerResult)  #370 (line in Coconut source)


compilerAsk: Compiler[CompilerRead] = Compiler(_Asking())  #378 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #378 (line in Coconut source)


def compilerTell(written: CompilerWrite) -> Compiler[Unit]:  #381 (line in Coconut source)
    """
    compilerTell :: CompilerWrite -> Compiler ()
    """  #384 (line in Coconut source)
    return Compiler(CompilerDone((), written))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerTell)  #381 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #388 (line in Coconut source)

def compilerUnsafeIO(io: IO[_coconut_typevar_A_4]) -> Compiler[_coconut_typevar_A_4]:  #388 (line in Coconut source)
    """
    compilerUnsafeIO :: IO a -> Compiler a
    """  #391 (line in Coconut source)
    return Compiler(_Doing(io))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerUnsafeIO)  #388 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def compilerThrow(messages: _coconut.typing.Sequence[str]) -> Compiler[T.Any]:  #395 (line in Coconut source)
    """
    compilerThrow :: [String] -> Compiler a
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(compilerResult)(CompilerError(  #399 (line in Coconut source)
        CompilationFailure(messages) if messages else CompilationNoResult([])))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerThrow)  #395 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def compilerNoResult(messages: _coconut.typing.Sequence[str]) -> Compiler[T.Any]:  #404 (line in Coconut source)
    """
    compilerNoResult :: [String] -> Compiler a
    -- stops without a mistake: messages say what was tried
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(compilerResult)(CompilerError(CompilationNoResult(messages)))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerNoResult)  #404 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #415 (line in Coconut source)
def compilerTry(compiler: Compiler[_coconut_typevar_A_5]) -> Compiler[Either[CompilerErrors[str], _coconut_typevar_A_5]]:  #412 (line in Coconut source)
    """
    compilerTry :: Compiler a -> Compiler (Either (CompilerErrors String) a)
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(compilerCatch)(asCompiler(compiler).__fmap__(Right), lambda errors: pure(Left(errors)))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerTry)  #412 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #419 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #419 (line in Coconut source)

def compilerCatch(  #419 (line in Coconut source)
    compiler: Compiler[_coconut_typevar_A_6],  #420 (line in Coconut source)
    handler: _coconut.typing.Callable[[CompilerErrors[str]], Compiler[_coconut_typevar_B_5]]  #421 (line in Coconut source)
    ) -> Compiler[_coconut.Union[_coconut_typevar_A_6, _coconut_typevar_B_5]]:  #422 (line in Coconut source)
    """
    compilerCatch :: Compiler a -> (CompilerErrors String -> Compiler a) -> Compiler a
    """  #425 (line in Coconut source)
    return Compiler(_Catching(compiler, handler))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerCatch)  #419 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _debug_log(messages: _coconut.typing.Sequence[str]) -> Compiler[Unit]:  #429 (line in Coconut source)
    return _coconut_tail_call_of(compilerAsk.__bind__)(  #429 (line in Coconut source)
        lambda read: compilerUnsafeIO(mapM_(_coconut_partial(debug, read.compilerLogger), messages)))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_debug_log)  #429 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def compilerDebugEntries(message: str, entries: _coconut.typing.Sequence[str]) -> Compiler[Unit]:  #434 (line in Coconut source)
    """
    compilerDebugEntries :: String -> [String] -> Compiler ()
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(_debug_log)([message, *(  #438 (line in Coconut source)
        "\n".join(["    " + line for line in entry.splitlines()]) for entry in entries)])  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerDebugEntries)  #434 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def compilerTellDependencies(dependencies: _coconut.typing.Sequence[Dependency]) -> Compiler[Unit]:  #443 (line in Coconut source)
    """
    compilerTellDependencies :: [Dependency] -> Compiler ()
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_debug_log([  #447 (line in Coconut source)
        f"Hakyll.Core.Compiler.Internal: Adding dependency: {described(dependency)}"  #448 (line in Coconut source)
        for dependency in dependencies]),  #449 (line in Coconut source)
        compilerTell(CompilerWrite(tuple(dependencies))))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerTellDependencies)  #443 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def compilerTellCacheHits(hits: int) -> Compiler[Unit]:  #453 (line in Coconut source)
    """
    compilerTellCacheHits :: Int -> Compiler ()
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(compilerTell)(CompilerWrite((), hits))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compilerTellCacheHits)  #453 (line in Coconut source)


__all__ = [  #460 (line in Coconut source)
    "Snapshot",  #461 (line in Coconut source)
    "CompilerRead",  #462 (line in Coconut source)
    "CompilerWrite",  #463 (line in Coconut source)
    "CompilerErrors",  #464 (line in Coconut source)
    "CompilationFailure",  #465 (line in Coconut source)
    "CompilationNoResult",  #466 (line in Coconut source)
    "compilerErrorMessages",  #467 (line in Coconut source)
    "CompilerResult",  #468 (line in Coconut source)
    "CompilerDone",  #469 (line in Coconut source)
    "CompilerSnapshot",  #470 (line in Coconut source)
    "CompilerRequire",  #471 (line in Coconut source)
    "CompilerError",  #472 (line in Coconut source)
    "Compiler",  #473 (line in Coconut source)
    "asCompiler",  #474 (line in Coconut source)
    "runCompiler",  #475 (line in Coconut source)
    "compilerResult",  #476 (line in Coconut source)
    "compilerAsk",  #477 (line in Coconut source)
    "compilerTell",  #478 (line in Coconut source)
    "compilerUnsafeIO",  #479 (line in Coconut source)
    "compilerThrow",  #480 (line in Coconut source)
    "compilerNoResult",  #481 (line in Coconut source)
    "compilerTry",  #482 (line in Coconut source)
    "compilerCatch",  #483 (line in Coconut source)
    "compilerDebugEntries",  #484 (line in Coconut source)
    "compilerTellDependencies",  #485 (line in Coconut source)
    "compilerTellCacheHits"]  #486 (line in Coconut source)
