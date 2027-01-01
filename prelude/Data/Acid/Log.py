#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf454908f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Acid/Log.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acid.Log: entries in files, that are only announced as written once
they're really on the disk.

One thread does the writing. While it waits for the disk, more entries come
together in the queue, and those are written at once. The files are called
events-0000000000.log and so on, by the number of their first entry.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import os as _os  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.foldable import mapM_  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import ErrorCall  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #19 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #19 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #29 (line in Coconut source)
from prelude.Control.Exception import throwIO  #32 (line in Coconut source)
from prelude.Control.Exception import try_  #32 (line in Coconut source)
from prelude.Data.Acid.Archive import Archiver  #33 (line in Coconut source)
from prelude.Data.Acid.Archive import entriesToList  #33 (line in Coconut source)
from prelude.Data.Acid.Common import Serialiser  #34 (line in Coconut source)
from prelude.Data.Acid.Common import _right  #34 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #35 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #35 (line in Coconut source)
from prelude.System.Directory import listDirectory  #35 (line in Coconut source)
from prelude.System.Directory import removeFile  #35 (line in Coconut source)
from prelude.System.Directory import renameFile  #35 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    EntryId = _coconut.TypeAliasType("EntryId", 'int')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    EntryId = _coconut_type_alias('EntryId', 'int', _coconut.globals())  #39 (line in Coconut source)


#: what's done once an entry is written, or can't be
if TYPE_CHECKING:  #42 (line in Coconut source)
    Done = _coconut.TypeAliasType("Done", '_coconut.typing.Callable[[Either[BaseException, Unit]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    Done = _coconut_type_alias('Done', '_coconut.typing.Callable[[Either[BaseException, Unit]], IO[Unit]]', _coconut.globals())  #42 (line in Coconut source)


#: entries to write, and what to do afterwards, from the last to the first
if TYPE_CHECKING:  #45 (line in Coconut source)
    _Queue = _coconut.TypeAliasType("_Queue", '_coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[Maybe[bytes], Done]), T.Any])]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _Queue = _coconut_type_alias('_Queue', '_coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[Maybe[bytes], Done]), T.Any])]', _coconut.globals())  #45 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_LogKey(_coconut.typing.Tuple['str', 'str', 'Serialiser[_coconut_typevar_A_0]', 'Archiver'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
        __match_args__ = ('logDirectory', 'logPrefix', 'logSerialiser', 'logArchiver')  #48 (line in Coconut source)
        def __new__(cls,  #48 (line in Coconut source)
            logDirectory: 'str',  #49 (line in Coconut source)
            logPrefix: 'str',  #50 (line in Coconut source)
            logSerialiser: 'Serialiser[_coconut_typevar_A_0]',  #51 (line in Coconut source)
            logArchiver: 'Archiver'):  #52 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def logDirectory(self) -> 'str':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def logPrefix(self) -> 'str':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def logSerialiser(self) -> 'Serialiser[_coconut_typevar_A_0]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def logArchiver(self) -> 'Archiver':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_LogKey(_coconut.NamedTuple("LogKey", [("logDirectory", 'str'), ("logPrefix", 'str'), ("logSerialiser", 'Serialiser[_coconut_typevar_A_0]'), ("logArchiver", 'Archiver')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class LogKey(_coconut_data_fields_LogKey[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
    """
    data LogKey object = LogKey
        { logDirectory :: FilePath
        , logPrefix :: String
        , logSerialiser :: Serialiser object
        , logArchiver :: Archiver
        }
    """  #61 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('logDirectory', 'logPrefix', 'logSerialiser', 'logArchiver')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        logDirectory: str  #48 (line in Coconut source)
        logPrefix: str  #48 (line in Coconut source)
        logSerialiser: Serialiser[_coconut_typevar_A_0]  #48 (line in Coconut source)
        logArchiver: Archiver  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logDirectory, logPrefix, logSerialiser, logArchiver,) = _coconut.data_field_getters(4)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logDirectory', 'logPrefix', 'logSerialiser', 'logArchiver'))  #48 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_fields_FileLog(_coconut.typing.Tuple['LogKey[_coconut_typevar_A_1]', 'MVar[int]', 'TVar[EntryId]', 'TVar[_Queue]', 'TVar[Maybe[BaseException]]', 'ThreadId'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #64 (line in Coconut source)
        __match_args__ = ('logIdentifier', 'logCurrent', 'logNextEntryId', 'logQueue', 'logProblem', 'logThread')  #64 (line in Coconut source)
        def __new__(cls,  #64 (line in Coconut source)
            logIdentifier: 'LogKey[_coconut_typevar_A_1]',  #65 (line in Coconut source)
            logCurrent: 'MVar[int]',  #66 (line in Coconut source)
            logNextEntryId: 'TVar[EntryId]',  #67 (line in Coconut source)
            logQueue: 'TVar[_Queue]',  #68 (line in Coconut source)
            logProblem: 'TVar[Maybe[BaseException]]',  #69 (line in Coconut source)
            logThread: 'ThreadId'):  #70 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def logIdentifier(self) -> 'LogKey[_coconut_typevar_A_1]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def logCurrent(self) -> 'MVar[int]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def logNextEntryId(self) -> 'TVar[EntryId]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def logQueue(self) -> 'TVar[_Queue]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def logProblem(self) -> 'TVar[Maybe[BaseException]]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def logThread(self) -> 'ThreadId':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_FileLog(_coconut.NamedTuple("FileLog", [("logIdentifier", 'LogKey[_coconut_typevar_A_1]'), ("logCurrent", 'MVar[int]'), ("logNextEntryId", 'TVar[EntryId]'), ("logQueue", 'TVar[_Queue]'), ("logProblem", 'TVar[Maybe[BaseException]]'), ("logThread", 'ThreadId')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class FileLog(_coconut_data_fields_FileLog[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #64 (line in Coconut source)
    """
    data FileLog object
    -- a log that's open. If something can't be written, neither can anything
    --  after it, so what's in the files is always what happened up to
    --  some time.
    """  #77 (line in Coconut source)


    # Files:


    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('logIdentifier', 'logCurrent', 'logNextEntryId', 'logQueue', 'logProblem', 'logThread')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        logIdentifier: LogKey[_coconut_typevar_A_1]  #64 (line in Coconut source)
        logCurrent: MVar[int]  #64 (line in Coconut source)
        logNextEntryId: TVar[EntryId]  #64 (line in Coconut source)
        logQueue: TVar[_Queue]  #64 (line in Coconut source)
        logProblem: TVar[Maybe[BaseException]]  #64 (line in Coconut source)
        logThread: ThreadId  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logIdentifier, logCurrent, logNextEntryId, logQueue, logProblem, logThread,) = _coconut.data_field_getters(6)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logIdentifier', 'logCurrent', 'logNextEntryId', 'logQueue', 'logProblem', 'logThread'))  #64 (line in Coconut source)

def _name(prefix: str, first: EntryId) -> str:  #83 (line in Coconut source)
    return f"{prefix}-{first:010d}.log"  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _path(key: LogKey[T.Any], first: EntryId) -> str:  #86 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(key.logDirectory, _name(key.logPrefix, first))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #86 (line in Coconut source)


def _first_of(prefix: str, name: str) -> T.List[EntryId]:  #90 (line in Coconut source)
    """The number in the name of a log file, if it is one."""  #91 (line in Coconut source)
    _coconut_where_digits_0 = name[len(prefix) + 1:-len(".log")]  #95 (line in Coconut source)


    return [int(_coconut_where_digits_0),] if (  #92 (line in Coconut source)
        name.startswith(prefix + "-") and name.endswith(".log") and _coconut_where_digits_0.isdecimal()  #93 (line in Coconut source)
        ) else []  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_of)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def findLogFiles(key: LogKey[T.Any]) -> IO[T.List[(_coconut.typing.Tuple[EntryId, str])]]:  #98 (line in Coconut source)
    """
    findLogFiles :: LogKey object -> IO [(EntryId, FilePath)]
    -- in order, with the number of the first entry in each
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(createDirectoryIfMissing(True, key.logDirectory).__bind__(  #103 (line in Coconut source)
        lambda _: listDirectory(key.logDirectory)  #104 (line in Coconut source)
        ).__fmap__)(lambda names: sorted(  #105 (line in Coconut source)
        ((first, _os.path.join(key.logDirectory, name))  #106 (line in Coconut source)
        for name in names  #107 (line in Coconut source)
        for first in _first_of(key.logPrefix, name))))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findLogFiles)  #98 (line in Coconut source)


def _read_file(path: str) -> bytes:  #112 (line in Coconut source)
    with open(path, "rb") as file:  #113 (line in Coconut source)
        return file.read()  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #112 (line in Coconut source)


def _write_file(path: str, bs: bytes) -> Unit:  #117 (line in Coconut source)
    with open(path, "wb") as file:  #118 (line in Coconut source)
        file.write(bs)  #119 (line in Coconut source)
        file.flush()  #120 (line in Coconut source)
        _os.fsync(file.fileno())  #121 (line in Coconut source)
    return ()  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _entries_in(key: LogKey[T.Any], path: str) -> IO[T.List[bytes]]:  #125 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: entriesToList(key.logArchiver.archiveRead(_read_file(path))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries_in)  #125 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _open_new(key: LogKey[T.Any], first: EntryId) -> int:  #129 (line in Coconut source)
    # (if it's there, it's empty)
    return _coconut_tail_call_of(_os.open)(  #131 (line in Coconut source)
        _path(key, first),  #132 (line in Coconut source)
        _os.O_WRONLY | _os.O_CREAT | getattr(_os, "O_BINARY", 0),  #133 (line in Coconut source)
        0o644)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_new)  #129 (line in Coconut source)


def _write_all(fd: int, bs: bytes) -> None:  #138 (line in Coconut source)
    if bs:  #139 (line in Coconut source)
        _write_all(fd, bs[_os.write(fd, bs):])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #138 (line in Coconut source)


def _write_to_disk(fd: int, bs: bytes) -> Unit:  #143 (line in Coconut source)
    if not bs:  #144 (line in Coconut source)
        return ()  #145 (line in Coconut source)
    start = _os.lseek(fd, 0, _os.SEEK_CUR)  #146 (line in Coconut source)
    try:  #147 (line in Coconut source)
        _write_all(fd, bs)  #148 (line in Coconut source)
        _os.fsync(fd)  #149 (line in Coconut source)
    except OSError:  #150 (line in Coconut source)
        # (the disk may be full: half of an entry would have to be repaired)
        safe_call(_os.ftruncate, fd, start)  #152 (line in Coconut source)
        raise  #153 (line in Coconut source)
    return ()  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_to_disk)  #143 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def _decoded(key: LogKey[_coconut_typevar_A_2], bs: bytes) -> _coconut_typevar_A_2:  #157 (line in Coconut source)
    return _coconut_tail_call_of(_right)("Data.Acid.Log", key.logSerialiser.serialiserDecode(bs))  #158 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #157 (line in Coconut source)


def _in_order(queue: _Queue) -> T.List[(_coconut.typing.Tuple[Maybe[bytes], Done])]:  #164 (line in Coconut source)
    return list(unfold(ident, queue))[::-1]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #164 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _take_queue(queue: TVar[_Queue]) -> STM[T.List[(_coconut.typing.Tuple[Maybe[bytes], Done])]]:  #168 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(queue).__bind__)(lambda items:  #169 (line in Coconut source)
        retry if items is None else writeTVar(queue, None).__fmap__(  #170 (line in Coconut source)
            lambda _: _in_order(items)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take_queue)  #168 (line in Coconut source)


@do  #176 (line in Coconut source)
@_coconut_lazy_annotated  #177 (line in Coconut source)
async def _writer(  #177 (line in Coconut source)
    archiver: Archiver,  #178 (line in Coconut source)
    current: MVar[int],  #179 (line in Coconut source)
    queue: TVar[_Queue],  #180 (line in Coconut source)
    problem: TVar[Maybe[BaseException]]  #181 (line in Coconut source)
    ) -> IO[Unit]:  #182 (line in Coconut source)
    items = await atomically(_take_queue(queue))  #183 (line in Coconut source)
    before = await readTVarIO(problem)  #184 (line in Coconut source)
    bs = archiver.archiveWrite(  #185 (line in Coconut source)
        [entry.x for entry, _ in items if (isinstance)(entry, Just)])  #186 (line in Coconut source)
    outcome: Either[BaseException, Unit] = await (  #188 (line in Coconut source)
        IO.__pure__(Left(before.x))  #189 (line in Coconut source)
        if (isinstance)(before, Just)  #190 (line in Coconut source)
        else try_(withMVar(current, lambda fd: IO(lambda: _write_to_disk(fd, bs))), OSError))  #191 (line in Coconut source)
    if (isinstance)(outcome, Left):  #193 (line in Coconut source)
        await atomically(writeTVar(problem, Just(outcome.x)))  #194 (line in Coconut source)
    await mapM_(lambda item: item[1](outcome), items)  #195 (line in Coconut source)
    return _writer(archiver, current, queue, problem)  #196 (line in Coconut source)



@_coconut_tco  #199 (line in Coconut source)
def _push(queue: TVar[_Queue], entry: Maybe[bytes], done: Done) -> STM[Unit]:  #199 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(queue, lambda items: ((entry, done), items))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #199 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _push_bytes(log: FileLog[T.Any], bs: bytes, done: Done) -> IO[Unit]:  #203 (line in Coconut source)
    return _coconut_tail_call_of(atomically(readTVar(log.logProblem).__bind__(lambda problem:  #204 (line in Coconut source)
        STM.__pure__(problem)  #205 (line in Coconut source)
        if (isinstance)(problem, Just)  #206 (line in Coconut source)
        else (  #207 (line in Coconut source)
            modifyTVar(log.logNextEntryId, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #208 (line in Coconut source)
            .__bind__(lambda _: _push(log.logQueue, Just(bs), done))  #209 (line in Coconut source)
            .__fmap__(lambda _: nothing))  #210 (line in Coconut source)
        )).__bind__)(lambda problem: (  #212 (line in Coconut source)
        throwIO(problem.x) if (isinstance)(problem, Just) else IO.__pure__(())))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push_bytes)  #203 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def pushEntry(log: FileLog[_coconut_typevar_A_3], entry: _coconut_typevar_A_3, done: Done) -> IO[Unit]:  #217 (line in Coconut source)
    """
    pushEntry :: FileLog object -> object -> IO () -> IO ()
    -- returns before it's written, and does something once it is; that's
    --  given Left, with what's wrong, if it can't be
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: log.logIdentifier.logSerialiser.serialiserEncode(entry)).__bind__)(  #223 (line in Coconut source)
        lambda bs: _push_bytes(log, bs, done))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushEntry)  #217 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def pushAction(log: FileLog[T.Any], done: Done) -> IO[Unit]:  #228 (line in Coconut source)
    """
    pushAction :: FileLog object -> IO () -> IO ()
    -- does something once everything before it is written
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_push(log.logQueue, nothing, done))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushAction)  #228 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def _result(mvar: MVar[Either[BaseException, _coconut_typevar_A_4]]) -> IO[_coconut_typevar_A_4]:  #236 (line in Coconut source)
    return _coconut_tail_call_of(takeMVar(mvar).__bind__)(  #237 (line in Coconut source)
        lambda found: T.cast(IO[_coconut_typevar_A_4], either(throwIO, IO.__pure__, found)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #236 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #243 (line in Coconut source)

@do  #242 (line in Coconut source)
@_coconut_lazy_annotated  #243 (line in Coconut source)
async def _when_written(log: FileLog[T.Any], action: IO[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #243 (line in Coconut source)
    """Does something in the thread that writes, once everything before it is written, and waits for it."""  #244 (line in Coconut source)
    mvar: MVar[Either[BaseException, _coconut_typevar_A_5]] = await newEmptyMVar  #245 (line in Coconut source)
    await pushAction(log, lambda outcome: (  #246 (line in Coconut source)
        putMVar(mvar, Left(outcome.x))  #247 (line in Coconut source)
        if (isinstance)(outcome, Left)  #248 (line in Coconut source)
        else try_(action).__bind__(_coconut_partial(putMVar, mvar))))  #249 (line in Coconut source)
    return _result(mvar)  #251 (line in Coconut source)


# Logs:



_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #258 (line in Coconut source)

@do  #257 (line in Coconut source)
@_coconut_lazy_annotated  #258 (line in Coconut source)
async def openFileLog(key: LogKey[_coconut_typevar_A_6]) -> IO[FileLog[_coconut_typevar_A_6]]:  #258 (line in Coconut source)
    """
    openFileLog :: LogKey object -> IO (FileLog object)
    -- what's written goes into a new file
    """  #262 (line in Coconut source)
    files = await findLogFiles(key)  #263 (line in Coconut source)
    await _save_version(key)  #264 (line in Coconut source)
    first = 0 if not files else files[-1][0] + len(  #265 (line in Coconut source)
        await _entries_in(key, files[-1][1]))  #266 (line in Coconut source)
    fd = await IO(lambda: _open_new(key, first))  #268 (line in Coconut source)
    current = await newMVar(fd)  #269 (line in Coconut source)
    next_id = await newTVarIO(first)  #270 (line in Coconut source)
    queue: TVar[_Queue] = await newTVarIO(None)  #271 (line in Coconut source)
    problem: TVar[Maybe[BaseException]] = await newTVarIO(nothing)  #272 (line in Coconut source)
    thread = await forkIO(_writer(key.logArchiver, current, queue, problem))  #273 (line in Coconut source)
    return IO.__pure__(FileLog(key, current, next_id, queue, problem, thread))  #274 (line in Coconut source)



@do  #277 (line in Coconut source)
@_coconut_lazy_annotated  #278 (line in Coconut source)
async def _save_version(key: LogKey[T.Any]) -> IO[Unit]:  #278 (line in Coconut source)
    path = _os.path.join(key.logDirectory, key.logPrefix + ".version")  #279 (line in Coconut source)
    there = await doesFileExist(path)  #280 (line in Coconut source)
    return IO.__pure__(()) if there else IO(lambda: _write_file(path, _VERSION))  #281 (line in Coconut source)


#: that of the acid-state package whose format this is

_VERSION = b"0.17.0"  #285 (line in Coconut source)


@do  #288 (line in Coconut source)
@_coconut_lazy_annotated  #289 (line in Coconut source)
async def closeFileLog(log: FileLog[T.Any]) -> IO[Unit]:  #289 (line in Coconut source)
    """
    closeFileLog :: FileLog object -> IO ()
    -- after everything that's waiting is written
    """  #293 (line in Coconut source)
    mvar: MVar[Either[BaseException, Unit]] = await newEmptyMVar  #294 (line in Coconut source)
    await pushAction(log, lambda outcome: (  #295 (line in Coconut source)
        withMVar(log.logCurrent, lambda fd: IO(lambda: _os.close(fd)))  #296 (line in Coconut source)
        .__bind__(lambda _: atomically(writeTVar(log.logProblem, Just(_CLOSED))))  #297 (line in Coconut source)
        .__bind__(lambda _: putMVar(mvar, outcome))))  #298 (line in Coconut source)
    outcome = await takeMVar(mvar)  #300 (line in Coconut source)
    await killThread(log.logThread)  #301 (line in Coconut source)
    return throwIO(outcome.x) if (isinstance)(outcome, Left) else IO.__pure__(())  #302 (line in Coconut source)



_CLOSED = ErrorCall("Data.Acid.Log: FileLog has been closed")  #305 (line in Coconut source)


def _count(queue: _Queue) -> int:  #308 (line in Coconut source)
    return sum((1 for entry, _ in _in_order(queue) if (isinstance)(entry, Just)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #308 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _next_durable(log: FileLog[T.Any]) -> STM[EntryId]:  #312 (line in Coconut source)
    """The number of the first entry that isn't written yet."""  #313 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(log.logQueue).__bind__)(  #314 (line in Coconut source)
        lambda queue: readTVar(log.logNextEntryId).__fmap__(_coconut_complex_partial(_coconut_minus, {1: _count(queue)}, 2, ())))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_durable)  #312 (line in Coconut source)


@do  #319 (line in Coconut source)
@_coconut_lazy_annotated  #320 (line in Coconut source)
async def _cut(log: FileLog[T.Any]) -> IO[EntryId]:  #320 (line in Coconut source)
    first = await atomically(_next_durable(log))  #321 (line in Coconut source)
    await modifyMVar_(  #322 (line in Coconut source)
        log.logCurrent,  #323 (line in Coconut source)
        lambda fd: IO(lambda: _reopened(log.logIdentifier, fd, first)))  #324 (line in Coconut source)
    return IO.__pure__(first)  #326 (line in Coconut source)



def _reopened(key: LogKey[T.Any], fd: int, first: EntryId) -> int:  #329 (line in Coconut source)
    after = _open_new(key, first)  #330 (line in Coconut source)
    _os.close(fd)  #331 (line in Coconut source)
    return after  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reopened)  #329 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def cutFileLog(log: FileLog[T.Any]) -> IO[EntryId]:  #335 (line in Coconut source)
    """
    cutFileLog :: FileLog object -> IO EntryId
    -- goes on in a new file, and gives the number of its first entry
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(_when_written)(log, _cut(log))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutFileLog)  #335 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def ensureLeastEntryId(log: FileLog[T.Any], least: EntryId) -> IO[Unit]:  #343 (line in Coconut source)
    """
    ensureLeastEntryId :: FileLog object -> EntryId -> IO ()
    -- the numbers of new entries are at least that
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(atomically(modifyTVar(log.logNextEntryId, _coconut_complex_partial(max, {1: least}, 2, ()))).__bind__(  #348 (line in Coconut source)
        lambda _: cutFileLog(log)  #349 (line in Coconut source)
        ).__fmap__)(const(()))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensureLeastEntryId)  #343 (line in Coconut source)


def _relevant(  #353 (line in Coconut source)
    least: Maybe[EntryId],  #354 (line in Coconut source)
    limit: Maybe[EntryId],  #355 (line in Coconut source)
    files: T.List[(_coconut.typing.Tuple[EntryId, str])]  #356 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[EntryId, str])]:  #357 (line in Coconut source)
    """The files that have any entries from the least one up to, but not including, the limit."""  #358 (line in Coconut source)
    _coconut_where_firsts_0: T.List[T.Any] = [first for first, _ in files]  #365 (line in Coconut source)


    return [  #359 (line in Coconut source)
        (first, path)  #360 (line in Coconut source)
        for (first, path), after in zip(files, [*_coconut_where_firsts_0[1:], None])  #361 (line in Coconut source)
        if not ((isinstance)(least, Just) and after is not None and after <= least.x)  #362 (line in Coconut source)
        and not ((isinstance)(limit, Just) and first >= limit.x)]  #363 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relevant)  #353 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #369 (line in Coconut source)

@do  #368 (line in Coconut source)
@_coconut_lazy_annotated  #369 (line in Coconut source)
async def readEntriesFrom(log: FileLog[_coconut_typevar_A_7], least: EntryId) -> IO[T.List[_coconut_typevar_A_7]]:  #369 (line in Coconut source)
    """
    readEntriesFrom :: FileLog object -> EntryId -> IO [object]
    -- all entries that are at least that new
    """  #373 (line in Coconut source)
    key = log.logIdentifier  #374 (line in Coconut source)
    limit = await cutFileLog(log)  #375 (line in Coconut source)
    files = _relevant(Just(least), Just(limit), await findLogFiles(key))  #376 (line in Coconut source)
    found = await IO(lambda: [  #377 (line in Coconut source)
        entry  #378 (line in Coconut source)
        for _, path in files  #379 (line in Coconut source)
        for entry in entriesToList(key.logArchiver.archiveRead(_read_file(path)))])  #380 (line in Coconut source)
    start = files[0][0] if files else 0  #382 (line in Coconut source)
    return IO(lambda: [  #383 (line in Coconut source)
        _decoded(key, bs)  #384 (line in Coconut source)
        for bs in found[max(0, least - start):][:max(0, limit - least)]])  #385 (line in Coconut source)



_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #390 (line in Coconut source)

@do  #389 (line in Coconut source)
@_coconut_lazy_annotated  #390 (line in Coconut source)
async def newestEntry(key: LogKey[_coconut_typevar_A_8]) -> IO[Maybe[_coconut_typevar_A_8]]:  #390 (line in Coconut source)
    """
    newestEntry :: LogKey object -> IO (Maybe object)
    """  #393 (line in Coconut source)
    files = await findLogFiles(key)  #394 (line in Coconut source)
    return IO(lambda: _newest(key, [path for _, path in files]))  #395 (line in Coconut source)



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def _newest(key: LogKey[_coconut_typevar_A_9], paths: T.List[str]) -> Maybe[_coconut_typevar_A_9]:  #398 (line in Coconut source)
    while True:  #398 (line in Coconut source)
        if not paths:  #399 (line in Coconut source)
            return nothing  #400 (line in Coconut source)
        entries = entriesToList(key.logArchiver.archiveRead(_read_file(paths[-1])))  #401 (line in Coconut source)
        if entries:  #402 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_decoded(key, entries[-1]))  #402 (line in Coconut source)
        try:  #402 (line in Coconut source)
            _coconut_tre_check_0 = _newest is _coconut_recursive_func_0  #402 (line in Coconut source)
        except _coconut.NameError:  #402 (line in Coconut source)
            _coconut_tre_check_0 = False  #402 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #402 (line in Coconut source)
            (key, paths,) = (key, paths[:-1],)  #402 (line in Coconut source)
            continue  #402 (line in Coconut source)
        else:  #402 (line in Coconut source)
            return _coconut_tail_call_of(_newest)(key, paths[:-1])  #402 (line in Coconut source)
        return None  #398 (line in Coconut source)


_coconut_recursive_func_0 = _newest  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newest)  #398 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def askCurrentEntryId(log: FileLog[T.Any]) -> IO[EntryId]:  #405 (line in Coconut source)
    """
    askCurrentEntryId :: FileLog object -> IO EntryId
    -- the number that the next entry will have
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(readTVarIO)(log.logNextEntryId)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(askCurrentEntryId)  #405 (line in Coconut source)


@do  #413 (line in Coconut source)
@_coconut_lazy_annotated  #414 (line in Coconut source)
async def archiveFileLog(log: FileLog[T.Any], limit: EntryId) -> IO[Unit]:  #414 (line in Coconut source)
    """
    archiveFileLog :: FileLog object -> EntryId -> IO ()
    -- moves the files that only have entries older than that to a directory
    --  called Archive
    """  #419 (line in Coconut source)
    key = log.logIdentifier  #420 (line in Coconut source)
    files = await findLogFiles(key)  #421 (line in Coconut source)
    needed = _relevant(Just(limit), Just(limit + 1), files)  #422 (line in Coconut source)
    old = [file for file in _relevant(nothing, Just(limit), files) if file not in needed]  #423 (line in Coconut source)
    archive = _os.path.join(key.logDirectory, "Archive")  #424 (line in Coconut source)
    await createDirectoryIfMissing(True, archive)  #425 (line in Coconut source)
    return mapM_(  #426 (line in Coconut source)
        lambda path: renameFile(path, _os.path.join(archive, _os.path.basename(path))),  #427 (line in Coconut source)
        [path for _, path in old])  #428 (line in Coconut source)


# Logs that aren't open:



def _keep(key: LogKey[T.Any], path: str, entries: T.List[bytes]) -> Unit:  #435 (line in Coconut source)
    """Shortens a file to its first entries."""  #436 (line in Coconut source)
    _os.truncate(path, len(key.logArchiver.archiveWrite(entries)))  #437 (line in Coconut source)
    return ()  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #435 (line in Coconut source)


@do  #441 (line in Coconut source)
@_coconut_lazy_annotated  #442 (line in Coconut source)
async def rollbackTo(key: LogKey[T.Any], first: EntryId) -> IO[Unit]:  #442 (line in Coconut source)
    """
    rollbackTo :: LogKey object -> EntryId -> IO ()
    -- removes the entry with that number, and all those after it
    """  #446 (line in Coconut source)
    files = await findLogFiles(key)  #447 (line in Coconut source)
    return mapM_(_coconut_partial(_roll_back, key, first), files[::-1])  #448 (line in Coconut source)



@_coconut_tco  #451 (line in Coconut source)
def _roll_back(key: LogKey[T.Any], first: EntryId, file: (_coconut.typing.Tuple[EntryId, str])) -> IO[Unit]:  #451 (line in Coconut source)
    _coconut_where_start_0, _coconut_where_path_0 = file  #455 (line in Coconut source)


    if _coconut_where_start_0 >= first:  #452 (line in Coconut source)
        return _coconut_tail_call_of(removeFile)(_coconut_where_path_0)  #452 (line in Coconut source)
    return _coconut_tail_call_of(_entries_in(key, _coconut_where_path_0).__bind__)(  #452 (line in Coconut source)
        lambda entries: IO(lambda: _keep(key, _coconut_where_path_0, entries[:first - _coconut_where_start_0])))  #453 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_roll_back)  #451 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #459 (line in Coconut source)

@do  #458 (line in Coconut source)
@_coconut_lazy_annotated  #459 (line in Coconut source)
async def rollbackWhile(key: LogKey[_coconut_typevar_A_10], pred: _coconut.typing.Callable[[_coconut_typevar_A_10], bool]) -> IO[Unit]:  #459 (line in Coconut source)
    """
    rollbackWhile :: LogKey object -> (object -> Bool) -> IO ()
    -- removes entries from the end for as long as pred is true of them
    """  #463 (line in Coconut source)
    files = await findLogFiles(key)  #464 (line in Coconut source)
    return _roll_back_while(key, pred, [path for _, path in files])  #465 (line in Coconut source)



@do  #468 (line in Coconut source)
@_coconut_lazy_annotated  #469 (line in Coconut source)
async def _roll_back_while(  #469 (line in Coconut source)
    key: LogKey[T.Any],  #470 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #471 (line in Coconut source)
    paths: T.List[str]  #472 (line in Coconut source)
    ) -> IO[Unit]:  #473 (line in Coconut source)
    entries: T.List[bytes] = (await _entries_in(key, paths[-1])) if paths else []  #474 (line in Coconut source)
    unwanted = (  #475 (line in Coconut source)
        (len)(  #480 (line in Coconut source)
        (list)(  #479 (line in Coconut source)
        (takewhile)(_coconut_base_compose(_coconut_partial(_decoded, key), (pred, 0, False)),  #478 (line in Coconut source)
        (reversed)(entries)))))  #477 (line in Coconut source)
    return (  #482 (line in Coconut source)
        IO.__pure__(())  #483 (line in Coconut source)
        if not paths  #484 (line in Coconut source)
        else IO(lambda: _keep(key, paths[-1], entries[:len(entries) - unwanted]))  #485 (line in Coconut source)
        if unwanted < len(entries)  #486 (line in Coconut source)
        else removeFile(paths[-1]).__bind__(  #487 (line in Coconut source)
            lambda _: _roll_back_while(key, pred, paths[:-1])))  #488 (line in Coconut source)



__all__ = [  #493 (line in Coconut source)
    "EntryId",  #494 (line in Coconut source)
    "Done",  #495 (line in Coconut source)
    "LogKey",  #496 (line in Coconut source)
    "FileLog",  #497 (line in Coconut source)
    "findLogFiles",  #498 (line in Coconut source)
    "pushEntry",  #499 (line in Coconut source)
    "pushAction",  #500 (line in Coconut source)
    "openFileLog",  #501 (line in Coconut source)
    "closeFileLog",  #502 (line in Coconut source)
    "cutFileLog",  #503 (line in Coconut source)
    "ensureLeastEntryId",  #504 (line in Coconut source)
    "readEntriesFrom",  #505 (line in Coconut source)
    "newestEntry",  #506 (line in Coconut source)
    "askCurrentEntryId",  #507 (line in Coconut source)
    "archiveFileLog",  #508 (line in Coconut source)
    "rollbackTo",  #509 (line in Coconut source)
    "rollbackWhile"]  #510 (line in Coconut source)
