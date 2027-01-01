#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8cbb1d97

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Haxl/Core/DataSource.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.DataSource: how to fetch things.

A data source is a class of requests, each a data type that says what it
results in, and which knows how to fetch many of them at once:

    class UserReq[A](DataSource[A]):
        '''Requests to the database of users.'''

        @staticmethod
        def __fetch__(state: Connection, flags: Flags, user: T.Any) -> PerformFetch =
            SyncFetch(fetchAll$(state))

    data NameOf(user: int) from UserReq[str]
    data FriendsOf(user: int) from UserReq[type int[]]

Here fetchAll gets a list of BlockedFetches, each with a request (which is a
NameOf or a FriendsOf) and the variable to put its result into, with putSuccess
or putFailure:

    @do
    async def fetchAll(conn: Connection, fetches: BlockedFetch[]) -> IO[Unit]:
        ...

Its static methods are

- __fetch__(state, flags, user), a PerformFetch, given the data source's state
  (stateSet), and the user's environment
- __dataSourceName__(), for statistics; it's the class's name if it isn't defined
- __schedulerHint__(state, user), TryToBatch() unless it's defined
- __classifyFailure__(user, req, exc), StandardFailure() unless it's defined

Results are cached by request, so requests have to be hashable: use tuples
rather than lists in them. They are also actions themselves: await FriendsOf(3)
is the same as await dataFetch(FriendsOf(3)).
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



if TYPE_CHECKING:  #38 (line in Coconut source)
    import typing as T  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    try:  #38 (line in Coconut source)
        T = _coconut.typing  #38 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #38 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #38 (line in Coconut source)

from prelude.base.classes import Monadic  #40 (line in Coconut source)
from prelude.base.classes import asActionOf  #40 (line in Coconut source)
from prelude.base.classes import bind  #40 (line in Coconut source)
from prelude.base.classes import pure  #40 (line in Coconut source)
from prelude.base.do_notation import do  #43 (line in Coconut source)
from prelude.base.foldable import mapM  #44 (line in Coconut source)
from prelude.base.foldable import mapM_  #44 (line in Coconut source)
from prelude.base.foldable import sequence_  #44 (line in Coconut source)
from prelude.base.io import IO  #45 (line in Coconut source)
from prelude.base.io import asIO  #45 (line in Coconut source)
from prelude.base.types import Unit  #46 (line in Coconut source)
from prelude.base.types import Either  #46 (line in Coconut source)
from prelude.base.types import Left  #46 (line in Coconut source)
from prelude.base.types import Maybe  #46 (line in Coconut source)
from prelude.base.types import Right  #46 (line in Coconut source)
from prelude.base.types import nothing  #46 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #47 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #48 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #48 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #48 (line in Coconut source)
from prelude.Control.Exception import _calling  #49 (line in Coconut source)
from prelude.Control.Exception import catch  #49 (line in Coconut source)
from prelude.Control.Exception import finally_  #49 (line in Coconut source)
from prelude.Control.Exception import mask  #49 (line in Coconut source)
from prelude.Control.Exception import onException  #49 (line in Coconut source)
from prelude.Control.Exception import throwIO  #49 (line in Coconut source)
from prelude.Haxl.Core.Exception import rethrowAsyncExceptions  #52 (line in Coconut source)
from prelude.Haxl.Core.Exception import tryWithRethrow  #52 (line in Coconut source)
from prelude.Haxl.Core.Flags import Flags  #53 (line in Coconut source)
from prelude.Haxl.Core.Stats import DataSourceStats  #54 (line in Coconut source)


class _coconut_union_SchedulerHint(_coconut.union_base):  #57 (line in Coconut source)
    """
    data SchedulerHint req
    -- whether to put requests together in batches, which is a good idea unless
    --  a data source does that for itself
    """  #62 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TryToBatch], _coconut.typing.Type[SubmitImmediately]], ...]]'  #57 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SchedulerHint]]'  #57 (line in Coconut source)
    else:  #57 (line in Coconut source)
        _coconut_union_variants = ('TryToBatch', 'SubmitImmediately')  #57 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SchedulerHint = _coconut.class_named(_coconut_py_str('SchedulerHint'))(_coconut_union_SchedulerHint)  #57 (line in Coconut source)
class TryToBatch(_coconut_union_SchedulerHint, _coconut.collections.namedtuple("TryToBatch", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class SubmitImmediately(_coconut_union_SchedulerHint, _coconut.collections.namedtuple("SubmitImmediately", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)



if TYPE_CHECKING:  #57 (line in Coconut source)
    SchedulerHint: _coconut.typing.TypeAlias = TryToBatch | SubmitImmediately  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    _coconut_union_SchedulerHint.__union_variants__ = (TryToBatch, SubmitImmediately)  #57 (line in Coconut source)
    _coconut_union_SchedulerHint.__union__ = _coconut_union_SchedulerHint  #57 (line in Coconut source)
    SchedulerHint = _coconut_union_SchedulerHint  #57 (line in Coconut source)

class _coconut_union_FailureClassification(_coconut.union_base):  #67 (line in Coconut source)
    """
    data FailureClassification
    -- whether to count a failure in the statistics
    """  #71 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[StandardFailure], _coconut.typing.Type[IgnoredForStatsFailure]], ...]]'  #67 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FailureClassification]]'  #67 (line in Coconut source)
    else:  #67 (line in Coconut source)
        _coconut_union_variants = ('StandardFailure', 'IgnoredForStatsFailure')  #67 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FailureClassification = _coconut.class_named(_coconut_py_str('FailureClassification'))(_coconut_union_FailureClassification)  #67 (line in Coconut source)
class StandardFailure(_coconut_union_FailureClassification, _coconut.collections.namedtuple("StandardFailure", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class IgnoredForStatsFailure(_coconut_union_FailureClassification, _coconut.collections.namedtuple("IgnoredForStatsFailure", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)



if TYPE_CHECKING:  #67 (line in Coconut source)
    FailureClassification: _coconut.typing.TypeAlias = StandardFailure | IgnoredForStatsFailure  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _coconut_union_FailureClassification.__union_variants__ = (StandardFailure, IgnoredForStatsFailure)  #67 (line in Coconut source)
    _coconut_union_FailureClassification.__union__ = _coconut_union_FailureClassification  #67 (line in Coconut source)
    FailureClassification = _coconut_union_FailureClassification  #67 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_ResultVar(_coconut.typing.Tuple['_coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0], Maybe[DataSourceStats]], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #76 (line in Coconut source)
        __match_args__ = ('put',)  #76 (line in Coconut source)
        def __new__(cls, put: '_coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0], Maybe[DataSourceStats]], IO[Unit]]'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def put(self) -> '_coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0], Maybe[DataSourceStats]], IO[Unit]]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_ResultVar(_coconut.NamedTuple("ResultVar", [("put", '_coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0], Maybe[DataSourceStats]], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class ResultVar(_coconut_data_fields_ResultVar[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #76 (line in Coconut source)
    """
    newtype ResultVar a
    -- where a data source puts the result of a request. It can be used from
    --  any thread (so there's no difference between putResult and Haskell's
    --  putResultFromChildThread, which has to measure how much was allocated)
    """  #82 (line in Coconut source)

    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('put',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        put: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_0], Maybe[DataSourceStats]], IO[Unit]]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (put,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

    def __repr__(self) -> str:  #84 (line in Coconut source)
        return "<ResultVar>"  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('put',))  #84 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)

def mkResultVar(  #87 (line in Coconut source)
    put: _coconut.typing.Callable[[Either[BaseException, _coconut_typevar_A_1], Maybe[DataSourceStats]], IO[Unit]]  #88 (line in Coconut source)
    ) -> ResultVar[_coconut_typevar_A_1]:  #89 (line in Coconut source)
    """
    mkResultVar :: (Either SomeException a -> Maybe DataSourceStats -> IO ()) -> ResultVar a
    """  #92 (line in Coconut source)
    return ResultVar(put)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkResultVar)  #87 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #96 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields_BlockedFetch(_coconut.typing.Tuple['T.Any', 'ResultVar[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #96 (line in Coconut source)
        __match_args__ = ('req', 'result')  #96 (line in Coconut source)
        def __new__(cls, req: 'T.Any', result: 'ResultVar[_coconut_typevar_A_2]'):  #96 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def req(self) -> 'T.Any':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def result(self) -> 'ResultVar[_coconut_typevar_A_2]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields_BlockedFetch(_coconut.NamedTuple("BlockedFetch", [("req", 'T.Any'), ("result", 'ResultVar[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class BlockedFetch(_coconut_data_fields_BlockedFetch[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #96 (line in Coconut source)
    """
    data BlockedFetch r = forall a. BlockedFetch (r a) (ResultVar a)
    -- a request, and where to put its result
    """  #100 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('req', 'result')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        req: T.Any  #96 (line in Coconut source)
        result: ResultVar[_coconut_typevar_A_2]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (req, result,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('req', 'result'))  #96 (line in Coconut source)

class _coconut_union_PerformFetch(_coconut.union_base):  #103 (line in Coconut source)
    """
    data PerformFetch req
    -- how to fetch some requests: a SyncFetch returns when it has them all, an
    --  AsyncFetch is also given an action, for what else there is to do while
    --  it waits, and a BackgroundFetch returns immediately, and puts results
    --  into their ResultVars from some other thread
    """  #110 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    if TYPE_CHECKING:  #103 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SyncFetch], _coconut.typing.Type[AsyncFetch], _coconut.typing.Type[BackgroundFetch]], ...]]'  #103 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PerformFetch]]'  #103 (line in Coconut source)
    else:  #103 (line in Coconut source)
        _coconut_union_variants = ('SyncFetch', 'AsyncFetch', 'BackgroundFetch')  #103 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PerformFetch = _coconut.class_named(_coconut_py_str('PerformFetch'))(_coconut_union_PerformFetch)  #103 (line in Coconut source)
class SyncFetch(_coconut_union_PerformFetch, _coconut.NamedTuple("SyncFetch", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[BlockedFetch[T.Any]]], IO[Unit]]')]), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('run',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[BlockedFetch[T.Any]]], IO[Unit]]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #111 (line in Coconut source)
class AsyncFetch(_coconut_union_PerformFetch, _coconut.NamedTuple("AsyncFetch", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[BlockedFetch[T.Any]], IO[Unit]], IO[Unit]]')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('run',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[BlockedFetch[T.Any]], IO[Unit]], IO[Unit]]  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #112 (line in Coconut source)
class BackgroundFetch(_coconut_union_PerformFetch, _coconut.NamedTuple("BackgroundFetch", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[BlockedFetch[T.Any]]], IO[Unit]]')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('run',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[BlockedFetch[T.Any]]], IO[Unit]]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #113 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    PerformFetch: _coconut.typing.TypeAlias = SyncFetch | AsyncFetch | BackgroundFetch  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _coconut_union_PerformFetch.__union_variants__ = (SyncFetch, AsyncFetch, BackgroundFetch)  #103 (line in Coconut source)
    _coconut_union_PerformFetch.__union__ = _coconut_union_PerformFetch  #103 (line in Coconut source)
    PerformFetch = _coconut_union_PerformFetch  #103 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #116 (line in Coconut source)
class Computation(Monadic[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #116 (line in Coconut source)
    """
    What GenHaxl computations and requests have in common: +, -, *, and /, on
    their results (instance Num a => Num (GenHaxl u w a)).
    """  #120 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.add), self, other)  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #125 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.add), other, self)  #125 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut_minus), self, other)  #127 (line in Coconut source)


    @_coconut_tco  #129 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut_minus), other, self)  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.mul), self, other)  #131 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #133 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.mul), other, self)  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #135 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.truediv), self, other)  #135 (line in Coconut source)


    @_coconut_tco  #137 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.truediv), other, self)  #137 (line in Coconut source)


    def __neg__(self) -> T.Any:  #139 (line in Coconut source)
        return fmap((_coconut_minus), T.cast(T.Any, self))  #139 (line in Coconut source)


    def __abs__(self) -> T.Any:  #141 (line in Coconut source)
        return fmap(abs, T.cast(T.Any, self))  #141 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #141 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #141 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def _both(op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #144 (line in Coconut source)
    from prelude.Haxl.Core.Monad import both  #145 (line in Coconut source)
    return _coconut_tail_call_of(both)(op, xs, ys)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #144 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #149 (line in Coconut source)
class DataSource(Computation[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #149 (line in Coconut source)
    """
    class (DataSourceName req, StateKey req, ShowP req) => DataSource u req
    -- the base class of requests, where A is the type of a request's result
    """  #153 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)

    @staticmethod  #156 (line in Coconut source)
    def __fetch__(state: T.Any, flags: Flags, user: T.Any) -> PerformFetch:  #157 (line in Coconut source)
        raise NotImplementedError("a DataSource has to define __fetch__")  #158 (line in Coconut source)


    @staticmethod  #160 (line in Coconut source)
    def __schedulerHint__(  #161 (line in Coconut source)
        state: Maybe[T.Any],  #162 (line in Coconut source)
        user: T.Any  #163 (line in Coconut source)
        ) -> SchedulerHint:  #164 (line in Coconut source)
        return TryToBatch()  #164 (line in Coconut source)


    @staticmethod  #166 (line in Coconut source)
    def __classifyFailure__(  #167 (line in Coconut source)
        user: T.Any,  #168 (line in Coconut source)
        req: T.Any,  #169 (line in Coconut source)
        exc: BaseException  #170 (line in Coconut source)
        ) -> FailureClassification:  #171 (line in Coconut source)
        return StandardFailure()  #171 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def __action__(self) -> T.Any:  #173 (line in Coconut source)
        from prelude.Haxl.Core.Fetch import dataFetch  #174 (line in Coconut source)
        return _coconut_tail_call_of(dataFetch)(self)  #175 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #177 (line in Coconut source)
        return _coconut_tail_call_of(self.__action__().__fmap__)(func)  #177 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #179 (line in Coconut source)
        return _coconut_tail_call_of(self.__action__().__bind__)(func)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __ap__(self, xs: T.Any) -> T.Any:  #181 (line in Coconut source)
        return _coconut_tail_call_of(self.__action__().__ap__)(xs)  #181 (line in Coconut source)


    @_coconut_tco  #183 (line in Coconut source)
    def __catch__(self, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #183 (line in Coconut source)
        return _coconut_tail_call_of(self.__action__().__catch__)(  #183 (line in Coconut source)
            handler)  #184 (line in Coconut source)


    @_coconut_tco  #187 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #187 (line in Coconut source)
        return _coconut_tail_call_of(self.__action__().__mappend__)(other)  #187 (line in Coconut source)


    @staticmethod  #189 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def __pure__(x: T.Any) -> T.Any:  #190 (line in Coconut source)
        from prelude.Haxl.Core.Monad import nullHaxl  #191 (line in Coconut source)
        return _coconut_tail_call_of(nullHaxl.__pure__)(x)  #192 (line in Coconut source)


    @staticmethod  #194 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def __fail__(msg: str) -> T.Any:  #195 (line in Coconut source)
        from prelude.Haxl.Core.Monad import nullHaxl  #196 (line in Coconut source)
        return _coconut_tail_call_of(nullHaxl.__fail__)(msg)  #197 (line in Coconut source)


    @staticmethod  #199 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def __throwM__(exc: BaseException) -> T.Any:  #200 (line in Coconut source)
        from prelude.Haxl.Core.Monad import nullHaxl  #201 (line in Coconut source)
        return _coconut_tail_call_of(nullHaxl.__throwM__)(exc)  #202 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #202 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #202 (line in Coconut source)

def sourceOf(req: type) -> type:  #205 (line in Coconut source)
    """The data source that a type of request belongs to: the class that says how to fetch it."""  #206 (line in Coconut source)
    return next((cls for cls in req.__mro__ if "__fetch__" in vars(cls)), req)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceOf)  #205 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def dataSourceName(source: type) -> str:  #210 (line in Coconut source)
    """
    dataSourceName :: DataSourceName req => Proxy req -> Text
    """  #213 (line in Coconut source)
    _coconut_where_named_0 = getattr(source, "__dataSourceName__", None)  #215 (line in Coconut source)


    # Results:


    if _coconut_where_named_0 is not None:  #214 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_named_0)()  #214 (line in Coconut source)
    return source.__name__  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataSourceName)  #210 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def except_(exc: BaseException) -> Either[BaseException, T.Any]:  #221 (line in Coconut source)
    """
    except :: Exception e => e -> Either SomeException a
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(Left)(exc)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #221 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def putResult(var: ResultVar[_coconut_typevar_A_5], result: Either[BaseException, _coconut_typevar_A_5]) -> IO[Unit]:  #228 (line in Coconut source)
    """
    putResult :: ResultVar a -> Either SomeException a -> IO ()
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(var.put)(result, nothing)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putResult)  #228 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def putSuccess(var: ResultVar[_coconut_typevar_A_6], x: _coconut_typevar_A_6) -> IO[Unit]:  #235 (line in Coconut source)
    """
    putSuccess :: ResultVar a -> a -> IO ()
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(putResult)(var, Right(x))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putSuccess)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def putFailure(var: ResultVar[T.Any], exc: BaseException) -> IO[Unit]:  #242 (line in Coconut source)
    """
    putFailure :: Exception e => ResultVar a -> e -> IO ()
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(putResult)(var, except_(exc))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFailure)  #242 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def putResultWithStats(  #249 (line in Coconut source)
    var: ResultVar[_coconut_typevar_A_7],  #250 (line in Coconut source)
    result: Either[BaseException, _coconut_typevar_A_7],  #251 (line in Coconut source)
    stats: DataSourceStats  #252 (line in Coconut source)
    ) -> IO[Unit]:  #253 (line in Coconut source)
    """
    putResultWithStats :: ResultVar a -> Either SomeException a -> DataSourceStats -> IO ()
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(var.put)(result, (asActionOf)(pure(stats), nothing))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putResultWithStats)  #249 (line in Coconut source)


putResultFromChildThread = putResult  #260 (line in Coconut source)
putResultWithStatsFromChildThread = putResultWithStats  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def setError(func: _coconut.typing.Callable[[T.Any], BaseException], fetch: BlockedFetch[T.Any]) -> IO[Unit]:  #264 (line in Coconut source)
    """
    setError :: Exception e => (forall a. r a -> e) -> BlockedFetch r -> IO ()
    -- makes a request fail, with the exception that func gives for it
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(putFailure)(fetch.result, func(fetch.req))  #269 (line in Coconut source)


# Ways of fetching, which Haskell's __fetch__ would pass its three arguments on to:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setError)  #264 (line in Coconut source)


def stubFetch(func: _coconut.typing.Callable[[T.Any], BaseException]) -> PerformFetch:  #275 (line in Coconut source)
    """
    stubFetch :: Exception e => (forall a. r a -> e) -> PerformFetch r
    -- fetches nothing: every request fails
    """  #279 (line in Coconut source)
    return SyncFetch(_coconut_partial(mapM_, _coconut_partial(setError, func)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stubFetch)  #275 (line in Coconut source)


if TYPE_CHECKING:  #283 (line in Coconut source)
    _Enqueue = _coconut.TypeAliasType("_Enqueue", '_coconut.typing.Callable[[T.Any, T.Any], IO[IO[Either[BaseException, T.Any]]]]')  # type: _coconut.typing.TypeAlias  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    _Enqueue = _coconut_type_alias('_Enqueue', '_coconut.typing.Callable[[T.Any, T.Any], IO[IO[Either[BaseException, T.Any]]]]', _coconut.globals())  #283 (line in Coconut source)



@_coconut_tco  #286 (line in Coconut source)
def _submitFetch(  #286 (line in Coconut source)
    service: T.Any,  #287 (line in Coconut source)
    enqueue: _Enqueue,  #288 (line in Coconut source)
    fetch: BlockedFetch[T.Any]  #289 (line in Coconut source)
    ) -> IO[IO[Unit]]:  #290 (line in Coconut source)
    return _coconut_tail_call_of((bind))(enqueue(service, fetch.req),  #290 (line in Coconut source)
        (lambda getResult: IO(lambda: (bind)(asIO(getResult), _coconut_partial(putResult, fetch.result)))))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_submitFetch)  #286 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _submitAll(  #295 (line in Coconut source)
    service: T.Any,  #296 (line in Coconut source)
    enqueue: _Enqueue,  #297 (line in Coconut source)
    fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]]  #298 (line in Coconut source)
    ) -> IO[T.Any]:  #299 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(mapM(_coconut_partial(_submitFetch, service, enqueue), list(fetches)), _unit)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_submitAll)  #295 (line in Coconut source)


_unit: IO[T.Any] = IO(lambda: ())  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)


def syncFetch(  #305 (line in Coconut source)
    withService: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[Unit]]], IO[Unit]],  #306 (line in Coconut source)
    dispatch: _coconut.typing.Callable[[T.Any], IO[Unit]],  #307 (line in Coconut source)
    enqueue: _Enqueue  #308 (line in Coconut source)
    ) -> PerformFetch:  #309 (line in Coconut source)
    """
    syncFetch
        :: ((service -> IO ()) -> IO ())
        -> (service -> IO ())
        -> (forall a. service -> request a -> IO (IO (Either SomeException a)))
        -> PerformFetch request
    -- for a service whose requests are put into a queue, which results in the
    --  action that gets the answer, and which dispatch sends all of
    """  #318 (line in Coconut source)

    @do  #320 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and BlockedFetch, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #321 (line in Coconut source)
    async def run(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], service: T.Any) -> IO[Unit]:  #321 (line in Coconut source)
        getResults = await _submitAll(service, enqueue, fetches)  #322 (line in Coconut source)
        await dispatch(service)  #323 (line in Coconut source)
        return sequence_(getResults)  #324 (line in Coconut source)


    return SyncFetch(lambda fetches: withService(_coconut_partial(run, fetches)))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(syncFetch)  #305 (line in Coconut source)


def asyncFetchWithDispatch(  #329 (line in Coconut source)
    withService: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[Unit]]], IO[Unit]],  #330 (line in Coconut source)
    dispatch: _coconut.typing.Callable[[T.Any], IO[Unit]],  #331 (line in Coconut source)
    wait: _coconut.typing.Callable[[T.Any], IO[Unit]],  #332 (line in Coconut source)
    enqueue: _Enqueue  #333 (line in Coconut source)
    ) -> PerformFetch:  #334 (line in Coconut source)
    """
    asyncFetchWithDispatch
        :: ((service -> IO ()) -> IO ())
        -> (service -> IO ())
        -> (service -> IO ())
        -> (forall a. service -> request a -> IO (IO (Either SomeException a)))
        -> PerformFetch request
    -- syncFetch for a service that has to be waited for, for its answers
    """  #343 (line in Coconut source)

    @do  #345 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and  #346 (line in Coconut source)
        BlockedFetch, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #347 (line in Coconut source)
    async def run(  #346 (line in Coconut source)
        fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]],  #347 (line in Coconut source)
        inner: IO[Unit],  #348 (line in Coconut source)
        service: T.Any  #349 (line in Coconut source)
        ) -> IO[Unit]:  #350 (line in Coconut source)
        getResults = await _submitAll(service, enqueue, fetches)  #351 (line in Coconut source)
        await dispatch(service)  #352 (line in Coconut source)
        await inner  #353 (line in Coconut source)
        await wait(service)  #354 (line in Coconut source)
        return sequence_(getResults)  #355 (line in Coconut source)


    return AsyncFetch(lambda fetches, inner: withService(_coconut_partial(run, fetches, inner)))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncFetchWithDispatch)  #329 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def asyncFetch(  #360 (line in Coconut source)
    withService: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[Unit]]], IO[Unit]],  #361 (line in Coconut source)
    wait: _coconut.typing.Callable[[T.Any], IO[Unit]],  #362 (line in Coconut source)
    enqueue: _Enqueue  #363 (line in Coconut source)
    ) -> PerformFetch:  #364 (line in Coconut source)
    """
    asyncFetch
        :: ((service -> IO ()) -> IO ())
        -> (service -> IO ())
        -> (forall a. service -> request a -> IO (IO (Either SomeException a)))
        -> PerformFetch request
    -- asyncFetchWithDispatch for a service that sends requests as they come
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(asyncFetchWithDispatch)(withService, const(_unit), wait, enqueue)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncFetch)  #360 (line in Coconut source)


def asyncFetchAcquireRelease(  #376 (line in Coconut source)
    acquire: IO[T.Any],  #377 (line in Coconut source)
    release: _coconut.typing.Callable[[T.Any], IO[Unit]],  #378 (line in Coconut source)
    dispatch: _coconut.typing.Callable[[T.Any], IO[Unit]],  #379 (line in Coconut source)
    wait: _coconut.typing.Callable[[T.Any], IO[Unit]],  #380 (line in Coconut source)
    enqueue: _Enqueue  #381 (line in Coconut source)
    ) -> PerformFetch:  #382 (line in Coconut source)
    """
    asyncFetchAcquireRelease
        :: IO service
        -> (service -> IO ())
        -> (service -> IO ())
        -> (service -> IO ())
        -> (forall a. service -> request a -> IO (IO (Either SomeException a)))
        -> PerformFetch request
    -- asyncFetchWithDispatch, where everything else still gets done if one of
    --  the steps fails
    """  #393 (line in Coconut source)

    @do  #395 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and BlockedFetch, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #396 (line in Coconut source)
    async def submit(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], service: T.Any) -> IO[T.Any]:  #396 (line in Coconut source)
        getResults = await _submitAll(service, enqueue, fetches)  #397 (line in Coconut source)
        await dispatch(service)  #398 (line in Coconut source)
        return pure(getResults)  #399 (line in Coconut source)


    @do  #401 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and  #402 (line in Coconut source)
        BlockedFetch, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #403 (line in Coconut source)
    async def use(  #402 (line in Coconut source)
        fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]],  #403 (line in Coconut source)
        inner: IO[Unit],  #404 (line in Coconut source)
        service: T.Any  #405 (line in Coconut source)
        ) -> IO[Unit]:  #406 (line in Coconut source)
        submitted = await tryWithRethrow(submit(fetches, service))  #407 (line in Coconut source)
        await inner  #408 (line in Coconut source)
        getResults = await _orThrow(submitted)  #409 (line in Coconut source)
        await wait(service)  #410 (line in Coconut source)
        return sequence_(getResults)  #411 (line in Coconut source)


    @do  #413 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and  #414 (line in Coconut source)
        BlockedFetch, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #416 (line in Coconut source)
    async def run(  #414 (line in Coconut source)
        restore: T.Any,  #415 (line in Coconut source)
        fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]],  #416 (line in Coconut source)
        inner: IO[Unit]  #417 (line in Coconut source)
        ) -> IO[Unit]:  #418 (line in Coconut source)
        acquired = await tryWithRethrow(acquire)  #419 (line in Coconut source)
        await (restore(inner) if (isinstance)(acquired, Left) else _unit)  #420 (line in Coconut source)
        service = await _orThrow(acquired)  #421 (line in Coconut source)
        return (finally_)(restore(_calling(use, fetches, inner, service)), release(  #422 (line in Coconut source)
            service))  #423 (line in Coconut source)


    return AsyncFetch(lambda fetches, inner: mask(lambda restore: run(restore, fetches, inner)))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncFetchAcquireRelease)  #376 (line in Coconut source)


if TYPE_CHECKING:  #429 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    def _orThrow(result: Either[BaseException, _coconut_typevar_A_8]) -> IO[_coconut_typevar_A_8]:  #429 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #429 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #429 (line in Coconut source)
                pass  #429 (line in Coconut source)
            else:  #429 (line in Coconut source)
                _coconut.match_must_be_total(result)  #429 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #431 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #431 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #431 (line in Coconut source)
            return IO(lambda: x)  #431 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #432 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #432 (line in Coconut source)
            return throwIO(exc)  #432 (line in Coconut source)


        raise _coconut.NotImplementedError  #429 (line in Coconut source)
else:  #429 (line in Coconut source)
    @_coconut_tco  #429 (line in Coconut source)
    @_coconut_match_params('1 result')  #429 (line in Coconut source)
    def _orThrow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #429 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #429 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #429 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #429 (line in Coconut source)
        if not _coconut_match_check_0:  #431 (line in Coconut source)
            if _coconut_match_args_len == 1:  #431 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #431 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #431 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #431 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #431 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #431 (line in Coconut source)
                        if not _coconut_match_kwargs:  #431 (line in Coconut source)
                            _coconut_match_check_0 = True  #431 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #431 (line in Coconut source)
                        _coconut_match_check_0 = None  #431 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Right, 'Right', 1, ())  #431 (line in Coconut source)
            if _coconut_match_check_0:  #431 (line in Coconut source)
                x = _coconut_match_set_name_x  #431 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: x)  #431 (line in Coconut source)

        if not _coconut_match_check_0:  #432 (line in Coconut source)
            if _coconut_match_args_len == 1:  #432 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #432 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #432 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #432 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #432 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_3[0]  #432 (line in Coconut source)
                        if not _coconut_match_kwargs:  #432 (line in Coconut source)
                            _coconut_match_check_0 = True  #432 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #432 (line in Coconut source)
                        _coconut_match_check_0 = None  #432 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #432 (line in Coconut source)
            if _coconut_match_check_0:  #432 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #432 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(exc)  #432 (line in Coconut source)



        if not _coconut_match_check_0:  #429 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _orThrow[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #429 (line in Coconut source)




@_coconut_tco  #435 (line in Coconut source)
def _rethrowFromBg(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], exc: BaseException) -> IO[Unit]:  #435 (line in Coconut source)
    return _coconut_tail_call_of((bind))((asActionOf)(mapM_(lambda fetch: putFailure(fetch.result, exc), fetches), _unit), (  #436 (line in Coconut source)
        const(rethrowAsyncExceptions(exc))))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rethrowFromBg)  #435 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def _runInBackground(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], io: IO[T.Any]) -> IO[Unit]:  #441 (line in Coconut source)
    """Runs io in another thread, where the requests fail if it does."""  #442 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #443 (line in Coconut source)
        if TYPE_CHECKING:  #443 (line in Coconut source)
            restore = _coconut.typing.cast(_coconut.typing.Any, None)  #443 (line in Coconut source)
        else:  #443 (line in Coconut source)
            try: restore = _coconut_lambda_locals_0['restore'] if 'restore' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #443 (line in Coconut source)
            except _coconut.NameError: pass  #443 (line in Coconut source)
        @_coconut_tco  #443 (line in Coconut source)
        def _coconut_lambda_0(e: BaseException):  #445 (line in Coconut source)
            return _coconut_tail_call_of(_rethrowFromBg)(fetches, e)  #445 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #443 (line in Coconut source)
                lambda: {"BaseException": lambda: BaseException})  #445 (line in Coconut source)




        return _coconut_lambda_0  #443 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #443 (line in Coconut source)
        lambda restore:  #444 (line in Coconut source)
        (bind)(  #446 (line in Coconut source)
        forkIO(  #444 (line in Coconut source)
            (catch)(restore(io), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: restore, )))))),  #445 (line in Coconut source)
        const(_unit)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runInBackground)  #441 (line in Coconut source)


def backgroundFetchSeq(run: _coconut.typing.Callable[[T.Any], IO[Either[BaseException, T.Any]]]) -> PerformFetch:  #450 (line in Coconut source)
    """
    backgroundFetchSeq
        :: (forall a. request a -> IO (Either SomeException a))
        -> PerformFetch request
    -- fetches a batch's requests one after another, in another thread
    """  #456 (line in Coconut source)
    return BackgroundFetch(  #457 (line in Coconut source)
        lambda fetches: _runInBackground(  #458 (line in Coconut source)
            fetches, (asActionOf)(mapM_(_coconut_partial(_runOne, run), fetches), _unit)))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backgroundFetchSeq)  #450 (line in Coconut source)


def backgroundFetchPar(run: _coconut.typing.Callable[[T.Any], IO[Either[BaseException, T.Any]]]) -> PerformFetch:  #464 (line in Coconut source)
    """
    backgroundFetchPar
        :: (forall a. request a -> IO (Either SomeException a))
        -> PerformFetch request
    -- fetches a batch's requests all at the same time, each in a thread of its own
    """  #470 (line in Coconut source)
    return BackgroundFetch(  #471 (line in Coconut source)
        lambda fetches:  #472 (line in Coconut source)
        (asActionOf)(  #475 (line in Coconut source)
        mapM_(  #472 (line in Coconut source)
            lambda fetch: _runInBackground([fetch,], _runOne(run, fetch)),  #473 (line in Coconut source)
            fetches),  #474 (line in Coconut source)
        _unit))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backgroundFetchPar)  #464 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def _runOne(  #479 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any], IO[Either[BaseException, T.Any]]],  #480 (line in Coconut source)
    fetch: BlockedFetch[T.Any]  #481 (line in Coconut source)
    ) -> IO[Unit]:  #482 (line in Coconut source)
    return _coconut_tail_call_of((bind))(run(fetch.req), _coconut_partial(putResult, fetch.result))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runOne)  #479 (line in Coconut source)


def backgroundFetchAcquireReleaseMVar(  #485 (line in Coconut source)
    acquire: IO[T.Any],  #486 (line in Coconut source)
    release: _coconut.typing.Callable[[T.Any], IO[Unit]],  #487 (line in Coconut source)
    dispatch: _coconut.typing.Callable[[T.Any, MVar[Unit]], IO[Unit]],  #488 (line in Coconut source)
    process: _coconut.typing.Callable[[T.Any], IO[Unit]],  #489 (line in Coconut source)
    enqueue: _Enqueue  #490 (line in Coconut source)
    ) -> PerformFetch:  #491 (line in Coconut source)
    """
    backgroundFetchAcquireReleaseMVar
        :: IO service
        -> (service -> IO ())
        -> (service -> MVar () -> IO ())
        -> (service -> IO ())
        -> (forall a. service -> request a -> IO (IO (Either SomeException a)))
        -> PerformFetch request
    -- for a service that does its work in the background, and fills the MVar when
    --  it's done, which is when process and the actions that get the answers are run
    """  #502 (line in Coconut source)

    @do  #504 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and  #505 (line in Coconut source)
        BlockedFetch, "T": lambda: not TYPE_CHECKING and T, "MVar": lambda: not TYPE_CHECKING and  #506 (line in Coconut source)
        MVar, "Unit": lambda: not TYPE_CHECKING and Unit, "IO": lambda: not TYPE_CHECKING and  #509 (line in Coconut source)
        IO})  #510 (line in Coconut source)
    async def submit(  #505 (line in Coconut source)
        fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]],  #506 (line in Coconut source)
        restore: T.Any,  #507 (line in Coconut source)
        service: T.Any,  #508 (line in Coconut source)
        done: MVar[Unit]  #509 (line in Coconut source)
        ) -> IO[T.Any]:  #510 (line in Coconut source)
        getResults = await restore(_submitAll(service, enqueue, fetches))  #511 (line in Coconut source)
        await dispatch(service, done)  #512 (line in Coconut source)
        return pure((asActionOf)(sequence_(getResults), _unit))  #513 (line in Coconut source)


    @do  #515 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and  #516 (line in Coconut source)
        BlockedFetch, "T": lambda: not TYPE_CHECKING and T, "MVar": lambda: not TYPE_CHECKING and  #517 (line in Coconut source)
        MVar, "Unit": lambda: not TYPE_CHECKING and Unit, "IO": lambda: not TYPE_CHECKING and IO})  #520 (line in Coconut source)
    async def answer(  #516 (line in Coconut source)
        fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]],  #517 (line in Coconut source)
        restore: T.Any,  #518 (line in Coconut source)
        service: T.Any,  #519 (line in Coconut source)
        done: MVar[Unit],  #520 (line in Coconut source)
        getResults: IO[Unit]  #521 (line in Coconut source)
        ) -> IO[Unit]:  #522 (line in Coconut source)
        await takeMVar(done)  #523 (line in Coconut source)
        @_coconut_tco  #528 (line in Coconut source)
        def _coconut_lambda_1(e: BaseException):  #528 (line in Coconut source)
            return _coconut_tail_call_of(_rethrowFromBg)(fetches, e)  #528 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"BaseException": lambda: BaseException})  #528 (line in Coconut source)



        _coconut_where_handler_0 = _coconut_lambda_1  #528 (line in Coconut source)

        return ((  #524 (line in Coconut source)
            finally_)(  #526 (line in Coconut source)
            ((catch)(restore((bind)(process(service), const(getResults))), _coconut_where_handler_0)),  #525 (line in Coconut source)
            ((catch)(release(service), _coconut_where_handler_0))))  #526 (line in Coconut source)


    @do  #530 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "BlockedFetch": lambda: not TYPE_CHECKING and BlockedFetch, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #531 (line in Coconut source)
    async def run(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], restore: T.Any) -> IO[Unit]:  #531 (line in Coconut source)
        done: MVar[Unit] = await newEmptyMVar  #532 (line in Coconut source)
        service = await acquire  #533 (line in Coconut source)
        getResults = await (  #534 (line in Coconut source)
            (onException)(submit(fetches, restore, service, done), release(service)))  #535 (line in Coconut source)
        await forkIO(answer(fetches, restore, service, done, getResults))  #537 (line in Coconut source)
        return pure(())  #538 (line in Coconut source)


    return BackgroundFetch(lambda fetches: mask(_coconut_partial(run, fetches)))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backgroundFetchAcquireReleaseMVar)  #485 (line in Coconut source)


__all__ = [  #543 (line in Coconut source)
    "SchedulerHint",  #544 (line in Coconut source)
    "TryToBatch",  #545 (line in Coconut source)
    "SubmitImmediately",  #546 (line in Coconut source)
    "FailureClassification",  #547 (line in Coconut source)
    "StandardFailure",  #548 (line in Coconut source)
    "IgnoredForStatsFailure",  #549 (line in Coconut source)
    "ResultVar",  #550 (line in Coconut source)
    "mkResultVar",  #551 (line in Coconut source)
    "BlockedFetch",  #552 (line in Coconut source)
    "PerformFetch",  #553 (line in Coconut source)
    "SyncFetch",  #554 (line in Coconut source)
    "AsyncFetch",  #555 (line in Coconut source)
    "BackgroundFetch",  #556 (line in Coconut source)
    "Computation",  #557 (line in Coconut source)
    "DataSource",  #558 (line in Coconut source)
    "sourceOf",  #559 (line in Coconut source)
    "dataSourceName",  #560 (line in Coconut source)
    "except_",  #561 (line in Coconut source)
    "putResult",  #562 (line in Coconut source)
    "putSuccess",  #563 (line in Coconut source)
    "putFailure",  #564 (line in Coconut source)
    "putResultWithStats",  #565 (line in Coconut source)
    "putResultFromChildThread",  #566 (line in Coconut source)
    "putResultWithStatsFromChildThread",  #567 (line in Coconut source)
    "setError",  #568 (line in Coconut source)
    "stubFetch",  #569 (line in Coconut source)
    "syncFetch",  #570 (line in Coconut source)
    "asyncFetchWithDispatch",  #571 (line in Coconut source)
    "asyncFetch",  #572 (line in Coconut source)
    "asyncFetchAcquireRelease",  #573 (line in Coconut source)
    "backgroundFetchSeq",  #574 (line in Coconut source)
    "backgroundFetchPar",  #575 (line in Coconut source)
    "backgroundFetchAcquireReleaseMVar"]  #576 (line in Coconut source)
