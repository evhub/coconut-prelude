#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46b2c139

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Acid/Local.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acid.Local: a state in memory, whose events are in files.

There's a directory with two logs, events and checkpoints. An update changes
the state in memory at once, so that the next one can go on from there, but
its result, and what queries see, only follow once it's on the disk.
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



import os as _os  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Exception import finally_  #15 (line in Coconut source)
from prelude.Control.Exception import onException  #15 (line in Coconut source)
from prelude.Control.Exception import throwIO  #15 (line in Coconut source)
from prelude.Data.Acid.Abstract import AcidState  #16 (line in Coconut source)
from prelude.Data.Acid.Abstract import Outcome  #16 (line in Coconut source)
from prelude.Data.Acid.Archive import Archiver  #17 (line in Coconut source)
from prelude.Data.Acid.Archive import defaultArchiver  #17 (line in Coconut source)
from prelude.Data.Acid.Common import MethodMap  #18 (line in Coconut source)
from prelude.Data.Acid.Common import Query  #18 (line in Coconut source)
from prelude.Data.Acid.Common import Serialiser  #18 (line in Coconut source)
from prelude.Data.Acid.Common import Tagged  #18 (line in Coconut source)
from prelude.Data.Acid.Common import Update  #18 (line in Coconut source)
from prelude.Data.Acid.Common import _event_of  #18 (line in Coconut source)
from prelude.Data.Acid.Common import _lookup  #18 (line in Coconut source)
from prelude.Data.Acid.Common import _right  #18 (line in Coconut source)
from prelude.Data.Acid.Common import _state_type  #18 (line in Coconut source)
from prelude.Data.Acid.Common import _step  #18 (line in Coconut source)
from prelude.Data.Acid.Common import acidEvents  #18 (line in Coconut source)
from prelude.Data.Acid.Common import runQuery  #18 (line in Coconut source)
from prelude.Data.Acid.Common import runUpdate  #18 (line in Coconut source)
from prelude.Data.Acid.Core import Core  #33 (line in Coconut source)
from prelude.Data.Acid.Core import closeCore  #33 (line in Coconut source)
from prelude.Data.Acid.Core import closeCore_  #33 (line in Coconut source)
from prelude.Data.Acid.Core import mkCore  #33 (line in Coconut source)
from prelude.Data.Acid.Core import modifyCoreState_  #33 (line in Coconut source)
from prelude.Data.Acid.Core import withCoreState  #33 (line in Coconut source)
from prelude.Data.Acid.Log import EntryId  #41 (line in Coconut source)
from prelude.Data.Acid.Log import FileLog  #41 (line in Coconut source)
from prelude.Data.Acid.Log import LogKey  #41 (line in Coconut source)
from prelude.Data.Acid.Log import _when_written  #41 (line in Coconut source)
from prelude.Data.Acid.Log import archiveFileLog  #41 (line in Coconut source)
from prelude.Data.Acid.Log import askCurrentEntryId  #41 (line in Coconut source)
from prelude.Data.Acid.Log import closeFileLog  #41 (line in Coconut source)
from prelude.Data.Acid.Log import cutFileLog  #41 (line in Coconut source)
from prelude.Data.Acid.Log import ensureLeastEntryId  #41 (line in Coconut source)
from prelude.Data.Acid.Log import newestEntry  #41 (line in Coconut source)
from prelude.Data.Acid.Log import openFileLog  #41 (line in Coconut source)
from prelude.Data.Acid.Log import pushEntry  #41 (line in Coconut source)
from prelude.Data.Acid.Log import readEntriesFrom  #41 (line in Coconut source)
from prelude.Data.IORef import IORef  #56 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #56 (line in Coconut source)
from prelude.Data.IORef import newIORef  #56 (line in Coconut source)
from prelude.Data.IORef import readIORef  #56 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #56 (line in Coconut source)
from prelude.Data.Int import Int  #57 (line in Coconut source)
from prelude.Data.SafeCopy import safeGet  #58 (line in Coconut source)
from prelude.Data.SafeCopy import safePut  #58 (line in Coconut source)
from prelude.Data.Serialize import Get  #59 (line in Coconut source)
from prelude.Data.Serialize import Put  #59 (line in Coconut source)
from prelude.Data.Serialize import runGet  #59 (line in Coconut source)
from prelude.Data.Serialize import runPut  #59 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #60 (line in Coconut source)
from prelude.System.FileLock import Exclusive  #61 (line in Coconut source)
from prelude.System.FileLock import FileLock  #61 (line in Coconut source)
from prelude.System.FileLock import tryLockFile  #61 (line in Coconut source)
from prelude.System.FileLock import unlockFile  #61 (line in Coconut source)


class StateIsLocked(Exception):  #64 (line in Coconut source)
    """
    newtype StateIsLocked = StateIsLocked FilePath
    -- another program, or another part of this one, has the state open
    """  #68 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #71 (line in Coconut source)
if TYPE_CHECKING:  #71 (line in Coconut source)
    class _coconut_data_fields_Checkpoint(_coconut.typing.Tuple['EntryId', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #71 (line in Coconut source)
        __match_args__ = ('eventCutOff', 'content')  #71 (line in Coconut source)
        def __new__(cls, eventCutOff: 'EntryId', content: '_coconut_typevar_S_0'):  #71 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def eventCutOff(self) -> 'EntryId':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
        @_coconut.property  #71 (line in Coconut source)
        def content(self) -> '_coconut_typevar_S_0':  #71 (line in Coconut source)
            raise _coconut.NotImplementedError()  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    class _coconut_data_fields_Checkpoint(_coconut.NamedTuple("Checkpoint", [("eventCutOff", 'EntryId'), ("content", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #71 (line in Coconut source)
        __slots__ = ()  #71 (line in Coconut source)
class Checkpoint(_coconut_data_fields_Checkpoint[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #71 (line in Coconut source)
    """
    data Checkpoint s = Checkpoint EntryId s
    -- a state, and the number of the first event that isn't part of it
    """  #75 (line in Coconut source)


    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('eventCutOff', 'content')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        eventCutOff: EntryId  #71 (line in Coconut source)
        content: _coconut_typevar_S_0  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventCutOff, content,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventCutOff', 'content'))  #71 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def _checkpoint_serialiser(tp: T.Any) -> Serialiser[Checkpoint[T.Any]]:  #78 (line in Coconut source)
    return _coconut_tail_call_of(Serialiser)(  #78 (line in Coconut source)
        lambda checkpoint: runPut(_put_checkpoint(tp, checkpoint)),  #79 (line in Coconut source)
        _coconut_partial(runGet, _get_checkpoint(tp)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checkpoint_serialiser)  #78 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _put_checkpoint(tp: T.Any, checkpoint: Checkpoint[T.Any]) -> Put:  #84 (line in Coconut source)
    return _coconut_tail_call_of(safePut(Int(checkpoint.eventCutOff)).__mappend__)(  #85 (line in Coconut source)
        safePut(runPut(safePut(checkpoint.content, tp))))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_checkpoint)  #84 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _get_checkpoint(tp: T.Any) -> Get[Checkpoint[T.Any]]:  #90 (line in Coconut source)
    return _coconut_tail_call_of(safeGet(Int).__bind__)(lambda cut_off: safeGet(bytes).__fmap__(  #91 (line in Coconut source)
        lambda bs: Checkpoint(int(cut_off), _right(  #92 (line in Coconut source)
            "Could not parse saved checkpoint due to the following error",  #93 (line in Coconut source)
            runGet(safeGet(tp), bs)))))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_checkpoint)  #90 (line in Coconut source)


class SerialisationLayer(_coconut.NamedTuple("SerialisationLayer", [("checkpointSerialiser", 'Serialiser[Checkpoint[T.Any]]'), ("eventSerialiser", 'Serialiser[Tagged]'), ("archiver", 'Archiver')])):  #99 (line in Coconut source)
    """
    data SerialisationLayer st = SerialisationLayer
        { checkpointSerialiser :: Serialiser (Checkpoint st)
        , eventSerialiser :: Serialiser (Tagged ByteString)
        , archiver :: Archiver
        }
    -- how everything is written
    """  #111 (line in Coconut source)


    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('checkpointSerialiser', 'eventSerialiser', 'archiver')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        checkpointSerialiser: Serialiser[Checkpoint[T.Any]]  #99 (line in Coconut source)
        eventSerialiser: Serialiser[Tagged]  #99 (line in Coconut source)
        archiver: Archiver  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (checkpointSerialiser, eventSerialiser, archiver,) = _coconut.data_field_getters(3)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('checkpointSerialiser', 'eventSerialiser', 'archiver'))  #99 (line in Coconut source)

def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        bs = _coconut.typing.cast(_coconut.typing.Any, None)  #116 (line in Coconut source)
    else:  #114 (line in Coconut source)
        try: bs = _coconut_lambda_locals_0['bs'] if 'bs' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #114 (line in Coconut source)
        except _coconut.NameError: pass  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((tag.decode("utf-8"), content)) for [tag, content] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #117 (line in Coconut source)
    else:  #114 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut.unmatched  #114 (line in Coconut source)
                _coconut_match_set_name_content = _coconut.unmatched  #114 (line in Coconut source)
                tag = _coconut.unmatched  #117 (line in Coconut source)
                content = _coconut.unmatched  #117 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((tag, content))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #114 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((tag, content))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_0[0]  #114 (line in Coconut source)
            _coconut_match_set_name_content = _coconut_match_temp_0[1]  #114 (line in Coconut source)
            if _coconut_match_kwargs:  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((tag, content))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #114 (line in Coconut source)
            content = _coconut_match_set_name_content  #114 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #114 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((tag, content))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
            return (tag.decode("utf-8"), content)  #117 (line in Coconut source)

    return _coconut_lambda_0  #114 (line in Coconut source)
_tagged: Serialiser[Tagged] = Serialiser(  #114 (line in Coconut source)
    lambda tagged: runPut(safePut((tagged[0].encode("utf-8"), tagged[1]))),  #115 (line in Coconut source)
    lambda bs: runGet(safeGet(T.Tuple[bytes, bytes]), bs).__fmap__(  #116 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((tag.decode("utf-8"), content)) for [tag, content] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #117 (line in Coconut source)
    (lambda: (lambda: bs, ))))))  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


def defaultSerialisationLayer(tp: T.Any) -> SerialisationLayer:  #122 (line in Coconut source)
    """
    defaultSerialisationLayer :: SafeCopy st => SerialisationLayer st
    -- given the state's type
    """  #126 (line in Coconut source)
    return SerialisationLayer(_checkpoint_serialiser(tp), _tagged, defaultArchiver)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultSerialisationLayer)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def mkEventsLogKey(directory: str, layer: SerialisationLayer) -> LogKey[Tagged]:  #130 (line in Coconut source)
    """
    mkEventsLogKey :: FilePath -> SerialisationLayer object -> LogKey (Tagged ByteString)
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(LogKey)(directory, "events", layer.eventSerialiser, layer.archiver)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEventsLogKey)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def mkCheckpointsLogKey(  #137 (line in Coconut source)
    directory: str,  #138 (line in Coconut source)
    layer: SerialisationLayer  #139 (line in Coconut source)
    ) -> LogKey[Checkpoint[T.Any]]:  #140 (line in Coconut source)
    """
    mkCheckpointsLogKey :: FilePath -> SerialisationLayer object -> LogKey (Checkpoint object)
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(LogKey)(directory, "checkpoints", layer.checkpointSerialiser, layer.archiver)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkCheckpointsLogKey)  #137 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_data_fields_LocalState(_coconut.typing.Tuple['Core[_coconut_typevar_S_1]', 'IORef[_coconut_typevar_S_1]', 'FileLog[Tagged]', 'FileLog[Checkpoint[_coconut_typevar_S_1]]', 'FileLock', 'IORef[Maybe[EntryId]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #147 (line in Coconut source)
        __match_args__ = ('localCore', 'localCopy', 'localEvents', 'localCheckpoints', 'localLock', 'localLastCheckpoint')  #147 (line in Coconut source)
        def __new__(cls,  #147 (line in Coconut source)
            localCore: 'Core[_coconut_typevar_S_1]',  #148 (line in Coconut source)
            localCopy: 'IORef[_coconut_typevar_S_1]',  #149 (line in Coconut source)
            localEvents: 'FileLog[Tagged]',  #150 (line in Coconut source)
            localCheckpoints: 'FileLog[Checkpoint[_coconut_typevar_S_1]]',  #151 (line in Coconut source)
            localLock: 'FileLock',  #152 (line in Coconut source)
            localLastCheckpoint: 'IORef[Maybe[EntryId]]'):  #153 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def localCore(self) -> 'Core[_coconut_typevar_S_1]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def localCopy(self) -> 'IORef[_coconut_typevar_S_1]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def localEvents(self) -> 'FileLog[Tagged]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def localCheckpoints(self) -> 'FileLog[Checkpoint[_coconut_typevar_S_1]]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def localLock(self) -> 'FileLock':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def localLastCheckpoint(self) -> 'IORef[Maybe[EntryId]]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    class _coconut_data_fields_LocalState(_coconut.NamedTuple("LocalState", [("localCore", 'Core[_coconut_typevar_S_1]'), ("localCopy", 'IORef[_coconut_typevar_S_1]'), ("localEvents", 'FileLog[Tagged]'), ("localCheckpoints", 'FileLog[Checkpoint[_coconut_typevar_S_1]]'), ("localLock", 'FileLock'), ("localLastCheckpoint", 'IORef[Maybe[EntryId]]')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #147 (line in Coconut source)
        __slots__ = ()  #147 (line in Coconut source)
class LocalState(_coconut_data_fields_LocalState[_coconut_typevar_S_1], _coconut.typing.Generic[_coconut_typevar_S_1]):  #147 (line in Coconut source)
    """data LocalState st"""  #155 (line in Coconut source)

    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('localCore', 'localCopy', 'localEvents', 'localCheckpoints', 'localLock', 'localLastCheckpoint')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        localCore: Core[_coconut_typevar_S_1]  #147 (line in Coconut source)
        localCopy: IORef[_coconut_typevar_S_1]  #147 (line in Coconut source)
        localEvents: FileLog[Tagged]  #147 (line in Coconut source)
        localCheckpoints: FileLog[Checkpoint[_coconut_typevar_S_1]]  #147 (line in Coconut source)
        localLock: FileLock  #147 (line in Coconut source)
        localLastCheckpoint: IORef[Maybe[EntryId]]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localCore, localCopy, localEvents, localCheckpoints, localLock, localLastCheckpoint,) = _coconut.data_field_getters(6)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)

    def __repr__(self) -> str:  #157 (line in Coconut source)
        return (f"<LocalState {self.localEvents.logIdentifier.logDirectory!r}>")  #158 (line in Coconut source)


    # Events:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localCore', 'localCopy', 'localEvents', 'localCheckpoints', 'localLock', 'localLastCheckpoint'))  #157 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def _schedule(  #165 (line in Coconut source)
    local: LocalState[T.Any],  #166 (line in Coconut source)
    tagged: Tagged,  #167 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #168 (line in Coconut source)
    done: Outcome[T.Any]  #169 (line in Coconut source)
    ) -> IO[Unit]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(modifyCoreState_)(local.localCore, lambda s: _after(local, tagged, step(s), done))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule)  #165 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _after(  #174 (line in Coconut source)
    local: LocalState[T.Any],  #175 (line in Coconut source)
    tagged: Tagged,  #176 (line in Coconut source)
    stepped: (_coconut.typing.Tuple[T.Any, T.Any]),  #177 (line in Coconut source)
    done: Outcome[T.Any]  #178 (line in Coconut source)
    ) -> IO[T.Any]:  #179 (line in Coconut source)
    _coconut_where_result_0, _coconut_where_s_0 = stepped  #185 (line in Coconut source)


    return _coconut_tail_call_of(pushEntry(local.localEvents, tagged, lambda outcome: (  #180 (line in Coconut source)
        done(outcome)  #181 (line in Coconut source)
        if (isinstance)(outcome, Left)  #182 (line in Coconut source)
        else writeIORef(local.localCopy, _coconut_where_s_0).__bind__(lambda _: done(Right(_coconut_where_result_0)))  #183 (line in Coconut source)
        )).__fmap__)(const(_coconut_where_s_0))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #174 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _schedule_hot(  #188 (line in Coconut source)
    local: LocalState[T.Any],  #189 (line in Coconut source)
    m: Update[T.Any, T.Any],  #190 (line in Coconut source)
    done: Outcome[T.Any]  #191 (line in Coconut source)
    ) -> IO[Unit]:  #192 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _known(local.localCore, _event_of(m, Update)).encoded()).__bind__)(  #193 (line in Coconut source)
        lambda tagged: _schedule(local, tagged, _coconut_partial(runUpdate, m), done))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule_hot)  #188 (line in Coconut source)


def _known(core: Core[T.Any], event: T.Any) -> T.Any:  #198 (line in Coconut source)
    """An event, if it's one of this state's."""  #199 (line in Coconut source)
    _lookup(core.coreMethods, event.method.tag)  #200 (line in Coconut source)
    return event  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known)  #198 (line in Coconut source)


def _encoding(methods: MethodMap, tagged: Tagged) -> _coconut.typing.Callable[[T.Any], bytes]:  #204 (line in Coconut source)
    """How the result of an event is written."""  #205 (line in Coconut source)
    return _lookup(methods, tagged[0]).serialiser.resultSerialiser.serialiserEncode  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoding)  #204 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _schedule_cold(  #209 (line in Coconut source)
    local: LocalState[T.Any],  #210 (line in Coconut source)
    tagged: Tagged,  #211 (line in Coconut source)
    done: Outcome[bytes]  #212 (line in Coconut source)
    ) -> IO[Unit]:  #213 (line in Coconut source)
    _coconut_where_methods_0 = local.localCore.coreMethods  #219 (line in Coconut source)


    if TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_schedule(  #215 (line in Coconut source)
                local, tagged, step, lambda outcome: done(fmap(encode, outcome)))) for  #216 (line in Coconut source)
            [step, encode] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #215 (line in Coconut source)
    else:  #214 (line in Coconut source)
        @_coconut_tco  #214 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #214 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #214 (line in Coconut source)
                _coconut_match_set_name_encode = _coconut.unmatched  #214 (line in Coconut source)
                step = _coconut.unmatched  #214 (line in Coconut source)
                encode = _coconut.unmatched  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((step, encode))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #214 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((step, encode))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_1[0]  #214 (line in Coconut source)
            _coconut_match_set_name_encode = _coconut_match_temp_1[1]  #214 (line in Coconut source)
            if _coconut_match_kwargs:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((step, encode))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            step = _coconut_match_set_name_step  #214 (line in Coconut source)
            encode = _coconut_match_set_name_encode  #214 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #214 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((step, encode))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)
            return _coconut_tail_call_of(_schedule)(  #215 (line in Coconut source)
                    local, tagged, step, lambda outcome: done(fmap(encode, outcome)))  #216 (line in Coconut source)

    return _coconut_tail_call_of(IO(lambda: (_step(_coconut_where_methods_0, tagged), _encoding(_coconut_where_methods_0, tagged))).__bind__)(  #214 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_schedule(  #215 (line in Coconut source)
            local, tagged, step, lambda outcome: done(fmap(encode, outcome)))) for  #216 (line in Coconut source)
        [step, encode] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule_cold)  #209 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _query_cold(  #222 (line in Coconut source)
    methods: MethodMap,  #223 (line in Coconut source)
    current: IORef[T.Any],  #224 (line in Coconut source)
    tagged: Tagged  #225 (line in Coconut source)
    ) -> IO[bytes]:  #226 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(current).__bind__)(  #227 (line in Coconut source)
        lambda s: IO(lambda: _encoding(methods, tagged)(_step(methods, tagged)(s)[0])))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_cold)  #222 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def _query_hot(current: IORef[T.Any], m: Query[T.Any, T.Any]) -> IO[T.Any]:  #232 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(current).__bind__)(lambda s: IO(lambda: _queried(m, s)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_hot)  #232 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _queried(m: Query[T.Any, T.Any], s: T.Any) -> T.Any:  #236 (line in Coconut source)
    _event_of(m, Query)  #237 (line in Coconut source)
    return _coconut_tail_call_of(runQuery)(m, s)  #238 (line in Coconut source)


# Checkpoints:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_queried)  #236 (line in Coconut source)


@do  #244 (line in Coconut source)
@_coconut_lazy_annotated  #245 (line in Coconut source)
async def _write_checkpoint(  #245 (line in Coconut source)
    local: LocalState[T.Any],  #246 (line in Coconut source)
    cut_off: EntryId,  #247 (line in Coconut source)
    s: T.Any  #248 (line in Coconut source)
    ) -> IO[Unit]:  #249 (line in Coconut source)
    """Writes a state, but not until all of its events are written."""  #250 (line in Coconut source)
    await _when_written(local.localEvents, IO.__pure__(()))  #251 (line in Coconut source)
    # (so that it's in a file, whatever is in the queue after it)
    await pushEntry(local.localCheckpoints, Checkpoint(cut_off, s), lambda _: IO.__pure__(()))  #253 (line in Coconut source)
    await _when_written(local.localCheckpoints, IO.__pure__(()))  #254 (line in Coconut source)
    return atomicModifyIORef(  #255 (line in Coconut source)
        local.localLastCheckpoint,  #256 (line in Coconut source)
        lambda old: (Just(max(cut_off, old.x) if (isinstance)(old, Just) else cut_off), ()))  #257 (line in Coconut source)



@do  #261 (line in Coconut source)
@_coconut_lazy_annotated  #262 (line in Coconut source)
async def _create_checkpoint(local: LocalState[T.Any]) -> IO[Unit]:  #262 (line in Coconut source)
    await cutFileLog(local.localEvents)  #263 (line in Coconut source)
    cut_off, s = await withCoreState(  #264 (line in Coconut source)
        local.localCore,  #265 (line in Coconut source)
        lambda now: askCurrentEntryId(local.localEvents).__fmap__(lambda n: (n, now)))  #266 (line in Coconut source)
    return _write_checkpoint(local, cut_off, s)  #268 (line in Coconut source)



@do  #271 (line in Coconut source)
@_coconut_lazy_annotated  #272 (line in Coconut source)
async def _create_archive(local: LocalState[T.Any]) -> IO[Unit]:  #272 (line in Coconut source)
    newest = (await cutFileLog(local.localCheckpoints)) - 1  #273 (line in Coconut source)
    checkpoints = await readEntriesFrom(local.localCheckpoints, newest)  #274 (line in Coconut source)
    if checkpoints:  #275 (line in Coconut source)
        await archiveFileLog(local.localEvents, checkpoints[0].eventCutOff)  #276 (line in Coconut source)
        await archiveFileLog(local.localCheckpoints, newest)  #277 (line in Coconut source)
    return IO.__pure__(())  #278 (line in Coconut source)



@_coconut_tco  #281 (line in Coconut source)
def _close_files(local: LocalState[T.Any]) -> IO[Unit]:  #281 (line in Coconut source)
    """Closes all of them, even if one of them can't be written to."""  #282 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(closeFileLog(local.localEvents),  #283 (line in Coconut source)
        ((finally_)(closeFileLog(local.localCheckpoints), unlockFile(local.localLock))))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_files)  #281 (line in Coconut source)


@do  #288 (line in Coconut source)
@_coconut_lazy_annotated  #289 (line in Coconut source)
async def _close(local: LocalState[T.Any]) -> IO[Unit]:  #289 (line in Coconut source)
    await closeCore(local.localCore)  #290 (line in Coconut source)
    return _close_files(local)  #291 (line in Coconut source)



@do  #294 (line in Coconut source)
@_coconut_lazy_annotated  #295 (line in Coconut source)
async def createCheckpointAndClose(acid: AcidState[T.Any]) -> IO[Unit]:  #295 (line in Coconut source)
    """
    createCheckpointAndClose :: (IsAcidic st, Typeable st) => AcidState st -> IO ()
    -- the two at once, so that no event can come in between. There's no
    --  checkpoint if nothing has happened since createCheckpoint; if that
    --  hasn't been used since the state was opened, there always is one, with
    --  the state's newest version.
    """  #302 (line in Coconut source)
    local = acid.acidSubState  #303 (line in Coconut source)
    if not (_coconut.isinstance)(local, LocalState):  #304 (line in Coconut source)
        raise TypeError(  #305 (line in Coconut source)
            f"createCheckpointAndClose is only for a local state, not {acid!r}")  #306 (line in Coconut source)
    await closeCore_(local.localCore, _coconut_partial(_last_checkpoint, local))  #308 (line in Coconut source)
    return _close_files(local)  #309 (line in Coconut source)



@do  #312 (line in Coconut source)
@_coconut_lazy_annotated  #313 (line in Coconut source)
async def _last_checkpoint(local: LocalState[T.Any], s: T.Any) -> IO[Unit]:  #313 (line in Coconut source)
    cut_off = await askCurrentEntryId(local.localEvents)  #314 (line in Coconut source)
    last = await readIORef(local.localLastCheckpoint)  #315 (line in Coconut source)
    return (  #316 (line in Coconut source)
        IO.__pure__(())  #317 (line in Coconut source)
        if last == Just(cut_off)  #318 (line in Coconut source)
        else _write_checkpoint(local, cut_off, s))  #319 (line in Coconut source)


# Opening:



@_coconut_tco  #326 (line in Coconut source)
def defaultStateDirectory(initial: T.Any) -> str:  #326 (line in Coconut source)
    """
    defaultStateDirectory :: Typeable st => st -> FilePath
    -- "state", and the name of its type
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)("state", type(initial).__name__)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultStateDirectory)  #326 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def openLocalState(initial: _coconut_typevar_S_2) -> IO[AcidState[_coconut_typevar_S_2]]:  #334 (line in Coconut source)
    """
    openLocalState :: (Typeable st, IsAcidic st, SafeCopy st) => st -> IO (AcidState st)
    -- opens the state in defaultStateDirectory, or makes it, with an initial
    --  value
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(openLocalStateFrom)(defaultStateDirectory(initial), initial)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openLocalState)  #334 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def openLocalStateFrom(directory: str, initial: _coconut_typevar_S_3) -> IO[AcidState[_coconut_typevar_S_3]]:  #343 (line in Coconut source)
    """
    openLocalStateFrom :: (IsAcidic st, SafeCopy st) => FilePath -> st -> IO (AcidState st)
    -- the initial value has to stay the same until there's a checkpoint,
    --  since the events are done to it again
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_default_layer(initial).__bind__)(_coconut_partial(  #349 (line in Coconut source)
        openLocalStateWithSerialiser, directory, initial))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openLocalStateFrom)  #343 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _default_layer(initial: T.Any) -> IO[SerialisationLayer]:  #354 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: defaultSerialisationLayer(_state_type(initial, acidEvents(initial))))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_layer)  #354 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def openLocalStateWithSerialiser(  #358 (line in Coconut source)
    directory: str,  #359 (line in Coconut source)
    initial: _coconut_typevar_S_4,  #360 (line in Coconut source)
    layer: SerialisationLayer  #361 (line in Coconut source)
    ) -> IO[AcidState[_coconut_typevar_S_4]]:  #362 (line in Coconut source)
    """
    openLocalStateWithSerialiser :: IsAcidic st => FilePath -> st -> SerialisationLayer st -> IO (AcidState st)
    """  #365 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            lock = _coconut.typing.cast(_coconut.typing.Any, None)  #366 (line in Coconut source)
        else:  #366 (line in Coconut source)
            try: lock = _coconut_lambda_locals_1['lock'] if 'lock' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #366 (line in Coconut source)
            except _coconut.NameError: pass  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_replay(directory, layer, lock, n, s)) for [n, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #368 (line in Coconut source)
        else:  #366 (line in Coconut source)
            @_coconut_tco  #366 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #366 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)
                if TYPE_CHECKING:  #366 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #366 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #366 (line in Coconut source)
                    n = _coconut.unmatched  #368 (line in Coconut source)
                    s = _coconut.unmatched  #368 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #366 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, s))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #366 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #366 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, s))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2[0]  #366 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_2[1]  #366 (line in Coconut source)
                if _coconut_match_kwargs:  #366 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((n, s))', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)
                n = _coconut_match_set_name_n  #366 (line in Coconut source)
                s = _coconut_match_set_name_s  #366 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #366 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #366 (line in Coconut source)
                return _coconut_tail_call_of(_replay)(directory, layer, lock, n, s)  #368 (line in Coconut source)

        return _coconut_lambda_2  #366 (line in Coconut source)
    return _coconut_tail_call_of(_lock(directory).__bind__)(lambda lock:  #366 (line in Coconut source)
        (onException)((  #369 (line in Coconut source)
        _load(directory, initial, layer)  #367 (line in Coconut source)
        .__bind__(((lambda _coconut_lambda_arg_0: ([(_replay(directory, layer, lock, n, s)) for [n, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: lock, )))))),  #368 (line in Coconut source)
        unlockFile(lock)))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openLocalStateWithSerialiser)  #358 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def prepareLocalState(initial: _coconut_typevar_S_5) -> IO[IO[AcidState[_coconut_typevar_S_5]]]:  #372 (line in Coconut source)
    """
    prepareLocalState :: (Typeable st, IsAcidic st, SafeCopy st) => st -> IO (IO (AcidState st))
    -- reads the checkpoint, and gives an action that opens the state, for
    --  taking over from another program with less of a pause: only that
    --  action locks the state
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(prepareLocalStateFrom)(defaultStateDirectory(initial), initial)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareLocalState)  #372 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #385 (line in Coconut source)
def prepareLocalStateFrom(directory: str, initial: _coconut_typevar_S_6) -> IO[IO[AcidState[_coconut_typevar_S_6]]]:  #382 (line in Coconut source)
    """
    prepareLocalStateFrom :: (IsAcidic st, SafeCopy st) => FilePath -> st -> IO (IO (AcidState st))
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(_default_layer(initial).__bind__)(_coconut_partial(  #386 (line in Coconut source)
        prepareLocalStateWithSerialiser, directory, initial))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareLocalStateFrom)  #382 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #391 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def prepareLocalStateWithSerialiser(  #391 (line in Coconut source)
    directory: str,  #392 (line in Coconut source)
    initial: _coconut_typevar_S_7,  #393 (line in Coconut source)
    layer: SerialisationLayer  #394 (line in Coconut source)
    ) -> IO[IO[AcidState[_coconut_typevar_S_7]]]:  #395 (line in Coconut source)
    """
    prepareLocalStateWithSerialiser :: IsAcidic st => FilePath -> st -> SerialisationLayer st -> IO (IO (AcidState st))
    """  #398 (line in Coconut source)
    if TYPE_CHECKING:  #399 (line in Coconut source)
        _coconut_lambda_3 = (  #400 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #399 (line in Coconut source)
            _lock(directory).__bind__(  #400 (line in Coconut source)
                lambda lock: (onException)(_replay(directory, layer, lock, n, s), unlockFile(lock))))) for  #401 (line in Coconut source)
            [n, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #399 (line in Coconut source)
    else:  #399 (line in Coconut source)
        @_coconut_tco  #399 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #399 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #399 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #399 (line in Coconut source)
                n = _coconut.unmatched  #399 (line in Coconut source)
                s = _coconut.unmatched  #399 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #400 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #399 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, s))', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #399 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #399 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, s))', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_3[0]  #399 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_3[1]  #399 (line in Coconut source)
            if _coconut_match_kwargs:  #399 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((n, s))', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)
            n = _coconut_match_set_name_n  #399 (line in Coconut source)
            s = _coconut_match_set_name_s  #399 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #399 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)
            return _coconut_tail_call_of(_lock(directory).__bind__)(  #400 (line in Coconut source)
                    lambda lock: (onException)(_replay(directory, layer, lock, n, s), unlockFile(lock)))  #401 (line in Coconut source)

    return _coconut_tail_call_of(_load(directory, initial, layer).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #399 (line in Coconut source)
        _lock(directory).__bind__(  #400 (line in Coconut source)
            lambda lock: (onException)(_replay(directory, layer, lock, n, s), unlockFile(lock))))) for  #401 (line in Coconut source)
        [n, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareLocalStateWithSerialiser)  #391 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _load(  #406 (line in Coconut source)
    directory: str,  #407 (line in Coconut source)
    initial: T.Any,  #408 (line in Coconut source)
    layer: SerialisationLayer  #409 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[EntryId, T.Any])]:  #410 (line in Coconut source)
    """The last checkpoint, or the initial state."""  #411 (line in Coconut source)
    return _coconut_tail_call_of(newestEntry(mkCheckpointsLogKey(directory, layer)).__fmap__)(  #412 (line in Coconut source)
        lambda found: (found.x.eventCutOff, found.x.content)  #413 (line in Coconut source)
        if (isinstance)(found, Just)  #414 (line in Coconut source)
        else (0, initial))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #406 (line in Coconut source)


@do  #419 (line in Coconut source)
@_coconut_lazy_annotated  #420 (line in Coconut source)
async def _lock(directory: str) -> IO[FileLock]:  #420 (line in Coconut source)
    path = _os.path.join(directory, "open.lock")  #421 (line in Coconut source)
    await createDirectoryIfMissing(True, directory)  #422 (line in Coconut source)
    found = await tryLockFile(path, Exclusive())  #423 (line in Coconut source)
    return IO.__pure__(found.x) if (isinstance)(found, Just) else throwIO(  #424 (line in Coconut source)
        StateIsLocked(path))  #425 (line in Coconut source)



@do  #429 (line in Coconut source)
@_coconut_lazy_annotated  #430 (line in Coconut source)
async def _replay(  #430 (line in Coconut source)
    directory: str,  #431 (line in Coconut source)
    layer: SerialisationLayer,  #432 (line in Coconut source)
    lock: FileLock,  #433 (line in Coconut source)
    start: EntryId,  #434 (line in Coconut source)
    s: T.Any  #435 (line in Coconut source)
    ) -> IO[AcidState[T.Any]]:  #436 (line in Coconut source)
    """Does the events since a checkpoint again."""  #437 (line in Coconut source)
    events = await openFileLog(mkEventsLogKey(directory, layer))  #438 (line in Coconut source)
    return (  #439 (line in Coconut source)
        (onException)(  #441 (line in Coconut source)
        _replay_from(directory, layer, lock, events, start, s),  #440 (line in Coconut source)
        closeFileLog(events)))  #441 (line in Coconut source)



@do  #445 (line in Coconut source)
@_coconut_lazy_annotated  #446 (line in Coconut source)
async def _replay_from(  #446 (line in Coconut source)
    directory: str,  #447 (line in Coconut source)
    layer: SerialisationLayer,  #448 (line in Coconut source)
    lock: FileLock,  #449 (line in Coconut source)
    events: FileLog[T.Any],  #450 (line in Coconut source)
    start: EntryId,  #451 (line in Coconut source)
    s: T.Any  #452 (line in Coconut source)
    ) -> IO[AcidState[T.Any]]:  #453 (line in Coconut source)
    methods = acidEvents(s)  #454 (line in Coconut source)
    entries = await readEntriesFrom(events, start)  #455 (line in Coconut source)
    now = await IO(  #456 (line in Coconut source)
        lambda: reduce(lambda before, tagged: _step(methods, tagged)(before)[1], entries, s))  #457 (line in Coconut source)
    await ensureLeastEntryId(events, start)  #459 (line in Coconut source)
    checkpoints = await openFileLog(mkCheckpointsLogKey(directory, layer))  #460 (line in Coconut source)
    core = await mkCore(methods, now)  #461 (line in Coconut source)
    current = await newIORef(now)  #462 (line in Coconut source)
    last: IORef[Maybe[EntryId]] = await newIORef(nothing)  #463 (line in Coconut source)
    return IO.__pure__(_acid_state(  #464 (line in Coconut source)
        LocalState(core, current, events, checkpoints, lock, last)))  #465 (line in Coconut source)



@_coconut_tco  #469 (line in Coconut source)
def _acid_state(local: LocalState[T.Any]) -> AcidState[T.Any]:  #469 (line in Coconut source)
    return _coconut_tail_call_of(AcidState)(  #469 (line in Coconut source)
        scheduleWith=_coconut_partial(_schedule_hot, local),  #470 (line in Coconut source)
        scheduleColdWith=_coconut_partial(_schedule_cold, local),  #471 (line in Coconut source)
        queryWith=_coconut_partial(_query_hot, local.localCopy),  #472 (line in Coconut source)
        queryCold=_coconut_partial(_query_cold, local.localCore.coreMethods, local.localCopy),  #473 (line in Coconut source)
        checkpoint=_create_checkpoint(local),  #474 (line in Coconut source)
        archive=_create_archive(local),  #475 (line in Coconut source)
        close=_close(local),  #476 (line in Coconut source)
        acidSubState=local)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acid_state)  #469 (line in Coconut source)


__all__ = [  #481 (line in Coconut source)
    "StateIsLocked",  #482 (line in Coconut source)
    "Checkpoint",  #483 (line in Coconut source)
    "SerialisationLayer",  #484 (line in Coconut source)
    "defaultSerialisationLayer",  #485 (line in Coconut source)
    "mkEventsLogKey",  #486 (line in Coconut source)
    "mkCheckpointsLogKey",  #487 (line in Coconut source)
    "LocalState",  #488 (line in Coconut source)
    "createCheckpointAndClose",  #489 (line in Coconut source)
    "defaultStateDirectory",  #490 (line in Coconut source)
    "openLocalState",  #491 (line in Coconut source)
    "openLocalStateFrom",  #492 (line in Coconut source)
    "openLocalStateWithSerialiser",  #493 (line in Coconut source)
    "prepareLocalState",  #494 (line in Coconut source)
    "prepareLocalStateFrom",  #495 (line in Coconut source)
    "prepareLocalStateWithSerialiser"]  #496 (line in Coconut source)
