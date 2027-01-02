#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7633b09

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/LSP/Server/Progress.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Server.Progress: telling whoever uses the client how far something
is that takes long, which they may be able to cancel.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelWith  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import race_  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEither  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newTMVarIO  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryReadTMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import writeTMVar  #22 (line in Coconut source)
from prelude.Control.Exception import finally_  #32 (line in Coconut source)
from prelude.Control.Monad import forever  #33 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #34 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #35 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #35 (line in Coconut source)
from prelude.Control.Monad.STM import stateTVar  #35 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Methods import SMethod_Progress  #36 (line in Coconut source)
from prelude.Language.LSP.Protocol.Message.Methods import SMethod_WindowWorkDoneProgressCreate  #36 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import ClientCapabilities  #40 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import ProgressParams  #40 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import ProgressToken  #40 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import WorkDoneProgressBegin  #40 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import WorkDoneProgressCreateParams  #40 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import WorkDoneProgressEnd  #40 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types import WorkDoneProgressReport  #40 (line in Coconut source)
from prelude.Language.LSP.Protocol.Types.Common import encoded  #49 (line in Coconut source)
from prelude.Language.LSP.Server.Core import LanguageContextEnv  #50 (line in Coconut source)
from prelude.Language.LSP.Server.Core import getLspEnv  #50 (line in Coconut source)
from prelude.Language.LSP.Server.Core import runLspT  #50 (line in Coconut source)
from prelude.Language.LSP.Server.Core import sendNotification  #50 (line in Coconut source)
from prelude.Language.LSP.Server.Core import sendRequest  #50 (line in Coconut source)


class ProgressAmount(_coconut.NamedTuple("ProgressAmount", [("percentage", 'Maybe[int]'), ("message", 'Maybe[str]')])):  #59 (line in Coconut source)
    """
    data ProgressAmount = ProgressAmount (Maybe UInt) (Maybe Text)
    """  #62 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('percentage', 'message')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        percentage: Maybe[int]  #59 (line in Coconut source)
        message: Maybe[str]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (percentage, message,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    def __new__(cls, percentage: Maybe[int]=nothing, message: Maybe[str]=nothing):  #59 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (percentage, message))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #59 (line in Coconut source)
        _field_defaults = {"percentage": __new__.__defaults__[0], "message": __new__.__defaults__[1]}  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('percentage', 'message'))  #59 (line in Coconut source)

class ProgressCancelledException(Exception):  #65 (line in Coconut source)
    """
    data ProgressCancelledException = ProgressCancelledException
    -- what's raised in an action whose progress was cancelled
    """  #69 (line in Coconut source)

    def __str__(self) -> str:  #71 (line in Coconut source)
        return "ProgressCancelledException"  #71 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #71 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #71 (line in Coconut source)

class _coconut_union_ProgressCancellable(_coconut.union_base):  #74 (line in Coconut source)
    """
    data ProgressCancellable = Cancellable | NotCancellable
    """  #77 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cancellable], _coconut.typing.Type[NotCancellable]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ProgressCancellable]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('Cancellable', 'NotCancellable')  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ProgressCancellable = _coconut.class_named(_coconut_py_str('ProgressCancellable'))(_coconut_union_ProgressCancellable)  #74 (line in Coconut source)
class Cancellable(_coconut_union_ProgressCancellable, _coconut.collections.namedtuple("Cancellable", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class NotCancellable(_coconut_union_ProgressCancellable, _coconut.collections.namedtuple("NotCancellable", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)



if TYPE_CHECKING:  #74 (line in Coconut source)
    ProgressCancellable: _coconut.typing.TypeAlias = Cancellable | NotCancellable  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_ProgressCancellable.__union_variants__ = (Cancellable, NotCancellable)  #74 (line in Coconut source)
    _coconut_union_ProgressCancellable.__union__ = _coconut_union_ProgressCancellable  #74 (line in Coconut source)
    ProgressCancellable = _coconut_union_ProgressCancellable  #74 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    _Update = _coconut.TypeAliasType("_Update", '_coconut.typing.Callable[[ProgressAmount], T.Any]')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _Update = _coconut_type_alias('_Update', '_coconut.typing.Callable[[ProgressAmount], T.Any]', _coconut.globals())  #82 (line in Coconut source)



@_coconut_tco  #85 (line in Coconut source)
def _with_progress(  #85 (line in Coconut source)
    first: ProgressAmount,  #86 (line in Coconut source)
    title: str,  #87 (line in Coconut source)
    clientToken: Maybe[ProgressToken],  #88 (line in Coconut source)
    cancellable: ProgressCancellable,  #89 (line in Coconut source)
    func: _coconut.typing.Callable[[_Update], T.Any]  #90 (line in Coconut source)
    ) -> T.Any:  #91 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLspEnv,  #92 (line in Coconut source)
        (lambda env: withRunInIO(  #93 (line in Coconut source)
            lambda run: _running(  #94 (line in Coconut source)
                env,  #95 (line in Coconut source)
                clientToken,  #96 (line in Coconut source)
                WorkDoneProgressBegin(  #97 (line in Coconut source)
                    title,  #98 (line in Coconut source)
                    cancellable=Just((_coconut.isinstance)(cancellable, Cancellable)),  #99 (line in Coconut source)
                    message=first.message,  #100 (line in Coconut source)
                    percentage=first.percentage),  #101 (line in Coconut source)
                _coconut_base_compose(func, (run, 0, False))))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_progress)  #85 (line in Coconut source)


@do  #109 (line in Coconut source)
@_coconut_lazy_annotated  #110 (line in Coconut source)
async def _running(  #110 (line in Coconut source)
    env: LanguageContextEnv[T.Any],  #111 (line in Coconut source)
    clientToken: Maybe[ProgressToken],  #112 (line in Coconut source)
    begin: WorkDoneProgressBegin,  #113 (line in Coconut source)
    action: _coconut.typing.Callable[[_Update], IO[T.Any]]  #114 (line in Coconut source)
    ) -> IO[T.Any]:  #115 (line in Coconut source)
    token: TMVar[ProgressToken] = await newEmptyTMVarIO  #116 (line in Coconut source)
    report = await newTMVarIO(ProgressAmount(begin.percentage, begin.message))  #117 (line in Coconut source)
    ended = await newEmptyMVar  #118 (line in Coconut source)
    main = withAsync(  #119 (line in Coconut source)
        action(lambda amount: liftIO(atomically(writeTMVar(report, amount)))),  #120 (line in Coconut source)
        lambda job: withAsync(  #121 (line in Coconut source)
            race_(  #122 (line in Coconut source)
                finally_(  #123 (line in Coconut source)
                    (bind)(  #130 (line in Coconut source)
                    (seqM)(  #129 (line in Coconut source)
                    _get_token(  #124 (line in Coconut source)
                        env,  #125 (line in Coconut source)
                        clientToken,  #126 (line in Coconut source)
                        _coconut_partial(_register, env, token, tryPutMVar(ended, ()))),  #127 (line in Coconut source)
                    atomically(readTMVar(token))),  #129 (line in Coconut source)
                    _coconut_partial(_sending, env, begin, report)),  #130 (line in Coconut source)
                    _unregister(env, token)),  #131 (line in Coconut source)
                readMVar(ended)),  #133 (line in Coconut source)
            lambda reports: (bind)(waitEither(job, reports), _coconut_lambda_partial(either,  #135 (line in Coconut source)
                pure,  #136 (line in Coconut source)
                lambda _: (seqM)(cancelWith(job, ProgressCancelledException()), wait(job))))))  #137 (line in Coconut source)
    return main  #141 (line in Coconut source)



@_coconut_tco  #144 (line in Coconut source)
def _register(  #144 (line in Coconut source)
    env: LanguageContextEnv[T.Any],  #145 (line in Coconut source)
    var: TMVar[ProgressToken],  #146 (line in Coconut source)
    cancel: IO[T.Any],  #147 (line in Coconut source)
    token: ProgressToken  #148 (line in Coconut source)
    ) -> IO[Unit]:  #149 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #150 (line in Coconut source)
        (seqM)  #151 (line in Coconut source)
        (  #150 (line in Coconut source)
        putTMVar(var, token), modifyTVar(  #151 (line in Coconut source)
            env.resState.resProgressCancel,  #152 (line in Coconut source)
            lambda cancels: frozendict({**cancels, token: cancel}))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #144 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _unregister(env: LanguageContextEnv[T.Any], var: TMVar[ProgressToken]) -> IO[Unit]:  #158 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #159 (line in Coconut source)
        (bind)  #160 (line in Coconut source)
        (  #159 (line in Coconut source)
        tryReadTMVar(var), _coconut_lambda_partial(mapM_,  #160 (line in Coconut source)
            lambda token: modifyTVar(  #161 (line in Coconut source)
                env.resState.resProgressCancel,  #162 (line in Coconut source)
                lambda cancels: frozendict({t: c for t, c in cancels.items() if t != token})))))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregister)  #158 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def _get_token(env: LanguageContextEnv[T.Any], clientToken: Maybe[ProgressToken], register: _coconut.typing.Callable[[ProgressToken], IO[Unit]]) -> IO[T.Any]:  #169 (line in Coconut source)
        """
    The name of some progress. The client can have given one, or has to agree
    to ours, if it can show progress that it didn't ask for.
    """  #169 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #169 (line in Coconut source)
            if _coconut.isinstance(clientToken, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(clientToken, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #169 (line in Coconut source)
                pass  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(clientToken)  #169 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        if _coconut.isinstance(clientToken, Just):  #179 (line in Coconut source)
            _coconut_case_token_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(clientToken))[0]  #179 (line in Coconut source)
            return (seqM)(threadDelay(env.resProgressStartDelay), register(_coconut_case_token_0))  #180 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #181 (line in Coconut source)
        if _coconut.is_instance(clientToken, _coconut_case_instance_0):  #184 (line in Coconut source)
            return ((bind)(  #184 (line in Coconut source)
                (seqM)(  #183 (line in Coconut source)
                threadDelay(env.resProgressStartDelay),  #182 (line in Coconut source)
                atomically(stateTVar(env.resState.resProgressNextId, lambda n: (n, n + 1)))),  #183 (line in Coconut source)
                    (lambda token: runLspT(  #185 (line in Coconut source)
                        env,  #186 (line in Coconut source)
                        sendRequest(  #187 (line in Coconut source)
                            SMethod_WindowWorkDoneProgressCreate,  #188 (line in Coconut source)
                            WorkDoneProgressCreateParams(token),  #189 (line in Coconut source)
                            _coconut_lambda_partial(either, const(pure(())), lambda _: liftIO(register(token)))))  #190 (line in Coconut source)
                    if _shows_progress(env.resClientCapabilities)  #193 (line in Coconut source)
                    else pure(()))))  #194 (line in Coconut source)


        raise _coconut.NotImplementedError  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('2 env, clientToken, register', {"env": 'LanguageContextEnv[T.Any]', "clientToken": 'Maybe[ProgressToken]', "register": '_coconut.typing.Callable[[ProgressToken], IO[Unit]]', "return": 'IO[T.Any]'})  #169 (line in Coconut source)
    def _get_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """
    The name of some progress. The client can have given one, or has to agree
    to ours, if it can show progress that it didn't ask for.
    """  #169 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
        if not _coconut_match_check_0:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("env" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("register" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #179 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("register")  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #179 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    _coconut_match_set_name_register = _coconut_match_temp_1  #179 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_token = _coconut_match_temp_2[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_0 = True  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #179 (line in Coconut source)
                        _coconut_match_check_0 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                env = _coconut_match_set_name_env  #179 (line in Coconut source)
                token = _coconut_match_set_name_token  #179 (line in Coconut source)
                register = _coconut_match_set_name_register  #179 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(threadDelay(env.resProgressStartDelay), register(token))  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("env" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("register" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #181 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("register")  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #181 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    _coconut_match_set_name_register = _coconut_match_temp_4  #181 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #181 (line in Coconut source)
                        _coconut_match_check_0 = None  #181 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                env = _coconut_match_set_name_env  #181 (line in Coconut source)
                register = _coconut_match_set_name_register  #181 (line in Coconut source)

                return _coconut_tail_call_of((bind))(  #184 (line in Coconut source)
                    (seqM)(  #183 (line in Coconut source)
                    threadDelay(env.resProgressStartDelay),  #182 (line in Coconut source)
                    atomically(stateTVar(env.resState.resProgressNextId, lambda n: (n, n + 1)))),  #183 (line in Coconut source)
                        (lambda token: runLspT(  #185 (line in Coconut source)
                            env,  #186 (line in Coconut source)
                            sendRequest(  #187 (line in Coconut source)
                                SMethod_WindowWorkDoneProgressCreate,  #188 (line in Coconut source)
                                WorkDoneProgressCreateParams(token),  #189 (line in Coconut source)
                                _coconut_lambda_partial(either, const(pure(())), lambda _: liftIO(register(token)))))  #190 (line in Coconut source)
                        if _shows_progress(env.resClientCapabilities)  #193 (line in Coconut source)
                        else pure(())))  #194 (line in Coconut source)



        if not _coconut_match_check_0:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_token', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #169 (line in Coconut source)




def _shows_progress(caps: ClientCapabilities) -> bool:  #199 (line in Coconut source)
    return caps.window.__bind__(((lambda _coconut_obj: _coconut_obj.workDoneProgress) if TYPE_CHECKING else _coconut.operator.attrgetter("workDoneProgress"))) == Just(True)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shows_progress)  #199 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _sending(  #203 (line in Coconut source)
    env: LanguageContextEnv[T.Any],  #204 (line in Coconut source)
    begin: WorkDoneProgressBegin,  #205 (line in Coconut source)
    report: TMVar[ProgressAmount],  #206 (line in Coconut source)
    token: ProgressToken  #207 (line in Coconut source)
    ) -> IO[T.Any]:  #208 (line in Coconut source)
    _coconut_where_next_amount_0 = atomically(takeTMVar(report))  #229 (line in Coconut source)

    @_coconut_tco  #231 (line in Coconut source)
    def _coconut_where_send_0(x: T.Any) -> IO[T.Any]:  #231 (line in Coconut source)
        return _coconut_tail_call_of(runLspT)(  #231 (line in Coconut source)
            env,  #232 (line in Coconut source)
            sendNotification(SMethod_Progress, ProgressParams(token, encoded(x))))  #233 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_send_0, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #231 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(  #209 (line in Coconut source)
        (bind)(  #210 (line in Coconut source)
            _coconut_where_next_amount_0, (lambda amount: _coconut_where_send_0(  #211 (line in Coconut source)
                begin._replace(percentage=amount.percentage, message=amount.message)))),  #212 (line in Coconut source)
        finally_(  #214 (line in Coconut source)
            forever(  #215 (line in Coconut source)
                (bind)(  #218 (line in Coconut source)
                (seqM)(  #217 (line in Coconut source)
                threadDelay(env.resProgressUpdateDelay), _coconut_where_next_amount_0),  #216 (line in Coconut source)
                    (lambda amount: _coconut_where_send_0(  #219 (line in Coconut source)
                        WorkDoneProgressReport(  #220 (line in Coconut source)
                            percentage=amount.percentage, message=amount.message))))),  #221 (line in Coconut source)
            _coconut_where_send_0(WorkDoneProgressEnd())))  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sending)  #203 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def withProgress(  #237 (line in Coconut source)
    title: str,  #238 (line in Coconut source)
    clientToken: Maybe[ProgressToken],  #239 (line in Coconut source)
    cancellable: ProgressCancellable,  #240 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[ProgressAmount], T.Any]], T.Any]  #241 (line in Coconut source)
    ) -> T.Any:  #242 (line in Coconut source)
    """
    withProgress :: MonadLsp c m => Text -> Maybe ProgressToken -> ProgressCancellable -> ((ProgressAmount -> m ()) -> m a) -> m a
    -- func gets a function that says how far it is
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(_with_progress)(ProgressAmount(Just(0)), title, clientToken, cancellable, func)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProgress)  #237 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def withIndefiniteProgress(  #250 (line in Coconut source)
    title: str,  #251 (line in Coconut source)
    clientToken: Maybe[ProgressToken],  #252 (line in Coconut source)
    cancellable: ProgressCancellable,  #253 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[str], T.Any]], T.Any]  #254 (line in Coconut source)
    ) -> T.Any:  #255 (line in Coconut source)
    """
    withIndefiniteProgress :: MonadLsp c m => Text -> Maybe ProgressToken -> ProgressCancellable -> ((Text -> m ()) -> m a) -> m a
    -- without saying how much there is left to do
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(_with_progress)(  #260 (line in Coconut source)
        ProgressAmount(),  #261 (line in Coconut source)
        title,  #262 (line in Coconut source)
        clientToken,  #263 (line in Coconut source)
        cancellable,  #264 (line in Coconut source)
        lambda update: func(lambda message: update(ProgressAmount(message=Just(message)))))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withIndefiniteProgress)  #250 (line in Coconut source)


__all__ = [  #269 (line in Coconut source)
    "Cancellable",  #270 (line in Coconut source)
    "NotCancellable",  #271 (line in Coconut source)
    "ProgressAmount",  #272 (line in Coconut source)
    "ProgressCancellable",  #273 (line in Coconut source)
    "ProgressCancelledException",  #274 (line in Coconut source)
    "withIndefiniteProgress",  #275 (line in Coconut source)
    "withProgress"]  #276 (line in Coconut source)
