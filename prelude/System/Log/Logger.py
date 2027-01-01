#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb172fdc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/System/Log/Logger.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Log.Logger (the hslogger package): logging from anywhere in a program,
without passing anything around.

    await updateGlobalLogger("MyApp.Database", setLevel$(DEBUG()))
    await debugM("MyApp.Database", "connecting")

Loggers' names are a hierarchy, by their dots. A message of MyApp.Database goes to its
handlers, those of MyApp, and those of the root logger, which is rootLoggerName: that has one
for stderr from the start. A logger without a level of its own takes the nearest one above it,
which starts out as the root's WARNING.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #20 (line in Coconut source)
from prelude.Control.Exception import catch  #21 (line in Coconut source)
from prelude.Control.Exception import SomeException  #21 (line in Coconut source)
from prelude.Control.Exception import throwIO  #21 (line in Coconut source)
from prelude.Control.Monad import mapM_  #22 (line in Coconut source)
from prelude.Control.Monad import unless  #22 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #23 (line in Coconut source)
from prelude.System.IO import stderr  #24 (line in Coconut source)
from prelude.System.Log import ALERT  #25 (line in Coconut source)
from prelude.System.Log import CRITICAL  #25 (line in Coconut source)
from prelude.System.Log import DEBUG  #25 (line in Coconut source)
from prelude.System.Log import EMERGENCY  #25 (line in Coconut source)
from prelude.System.Log import ERROR  #25 (line in Coconut source)
from prelude.System.Log import INFO  #25 (line in Coconut source)
from prelude.System.Log import LogRecord  #25 (line in Coconut source)
from prelude.System.Log import NOTICE  #25 (line in Coconut source)
from prelude.System.Log import Priority  #25 (line in Coconut source)
from prelude.System.Log import WARNING  #25 (line in Coconut source)
from prelude.System.Log.Handler import close  #28 (line in Coconut source)
from prelude.System.Log.Handler import handle  #28 (line in Coconut source)
from prelude.System.Log.Handler import LogHandler  #28 (line in Coconut source)
from prelude.System.Log.Handler.Simple import streamHandler  #29 (line in Coconut source)


class Logger(_coconut.NamedTuple("Logger", [("level", 'Maybe[Priority]'), ("handlers", 'T.Tuple[LogHandler, ...]'), ("name", 'str')])):  #32 (line in Coconut source)
    """
    data Logger -- a logger's level (or Nothing for the one above it) and handlers
    """  #35 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('level', 'handlers', 'name')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        level: Maybe[Priority]  #32 (line in Coconut source)
        handlers: T.Tuple[LogHandler, ...]  #32 (line in Coconut source)
        name: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, handlers, name,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'handlers', 'name'))  #32 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    _LogTree = _coconut.TypeAliasType("_LogTree", 'T.Mapping[str, Logger]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _LogTree = _coconut_type_alias('_LogTree', 'T.Mapping[str, Logger]', _coconut.globals())  #38 (line in Coconut source)


#: rootLoggerName :: String
rootLoggerName = ""  #41 (line in Coconut source)

_tree: MVar[_LogTree] = unIO(  #43 (line in Coconut source)
    streamHandler(stderr, DEBUG()).__bind__(  #44 (line in Coconut source)
        lambda handler: newMVar(  #45 (line in Coconut source)
            frozendict(  #46 (line in Coconut source)
                {rootLoggerName: Logger(Just(WARNING()), (handler,), rootLoggerName)}))))  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


def _lineage(name: str) -> T.List[str]:  #54 (line in Coconut source)
    """The names of the logger and of those above it, from the root to itself."""  #55 (line in Coconut source)
    return [  #56 (line in Coconut source)
        rootLoggerName,  #57 (line in Coconut source)
        *scan(lambda above, part: f"{above}.{part}", name.split(".") if name else [])]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lineage)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _grown(tree: _LogTree, names: T.List[str]) -> _LogTree:  #62 (line in Coconut source)
    """The tree, with loggers of these names if there weren't any."""  #63 (line in Coconut source)
    _coconut_where_missing_0 = {n: Logger(nothing, (), n) for n in names if n not in tree}  #65 (line in Coconut source)


    if not _coconut_where_missing_0:  #64 (line in Coconut source)
        return tree  #64 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({**tree, **_coconut_where_missing_0})  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grown)  #62 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def getLogger(name: str) -> IO[Logger]:  #68 (line in Coconut source)
    """
    getLogger :: String -> IO Logger
    -- the logger of this name, which is made if there isn't one
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar)(_tree, lambda tree: IO(lambda: _with_logger(name, tree)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLogger)  #68 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #76 (line in Coconut source)

def _twice(x: _coconut_typevar_A_0) -> (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0]):  #76 (line in Coconut source)
    return (x, x)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_twice)  #76 (line in Coconut source)


def _with_logger(name: str, tree: _LogTree) -> (_coconut.typing.Tuple[_LogTree, Logger]):  #79 (line in Coconut source)
    _coconut_where_grown_0 = _grown(tree, _lineage(name))  #81 (line in Coconut source)


    #: getRootLogger :: IO Logger
    return (_coconut_where_grown_0, _coconut_where_grown_0[name])  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_logger)  #79 (line in Coconut source)


getRootLogger: IO[Logger] = getLogger(rootLoggerName)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def logM(name: str, priority: Priority, msg: str) -> IO[Unit]:  #88 (line in Coconut source)
    """
    logM :: String -> Priority -> String -> IO ()
    -- logs a message with the logger of a name
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(getLogger(name).__bind__)(_coconut_complex_partial(logL, {1: priority, 2: msg}, 3, ()))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logM)  #88 (line in Coconut source)


@do  #96 (line in Coconut source)
@_coconut_lazy_annotated  #97 (line in Coconut source)
async def logL(logger: Logger, priority: Priority, msg: str) -> IO[Unit]:  #97 (line in Coconut source)
    """
    logL :: Logger -> Priority -> String -> IO ()
    """  #100 (line in Coconut source)
    names = _lineage(logger.name)[:-1]  #101 (line in Coconut source)
    tree = await modifyMVar(_tree, lambda tree: IO(lambda: _twice(_grown(tree, names))))  #102 (line in Coconut source)
    above = [tree[name] for name in reversed(names)]  #103 (line in Coconut source)
    least, *_ = [*catMaybes((l.level for l in [logger, *above])), DEBUG()]  #104 (line in Coconut source)
    handlers = [h for l in [*above, logger] for h in l.handlers]  #105 (line in Coconut source)
    record: LogRecord = (priority, msg)  #106 (line in Coconut source)
    return unless(priority < least, mapM_(_coconut_complex_partial(handle, {1: record, 2: logger.name}, 3, ()), handlers))  #107 (line in Coconut source)



@_coconut_tco  #110 (line in Coconut source)
def debugM(name: str, msg: str) -> IO[Unit]:  #110 (line in Coconut source)
    """
    debugM :: String -> String -> IO ()
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, DEBUG(), msg)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(debugM)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def infoM(name: str, msg: str) -> IO[Unit]:  #117 (line in Coconut source)
    """
    infoM :: String -> String -> IO ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, INFO(), msg)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infoM)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def noticeM(name: str, msg: str) -> IO[Unit]:  #124 (line in Coconut source)
    """
    noticeM :: String -> String -> IO ()
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, NOTICE(), msg)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noticeM)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def warningM(name: str, msg: str) -> IO[Unit]:  #131 (line in Coconut source)
    """
    warningM :: String -> String -> IO ()
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, WARNING(), msg)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(warningM)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def errorM(name: str, msg: str) -> IO[Unit]:  #138 (line in Coconut source)
    """
    errorM :: String -> String -> IO ()
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, ERROR(), msg)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorM)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def criticalM(name: str, msg: str) -> IO[Unit]:  #145 (line in Coconut source)
    """
    criticalM :: String -> String -> IO ()
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, CRITICAL(), msg)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(criticalM)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def alertM(name: str, msg: str) -> IO[Unit]:  #152 (line in Coconut source)
    """
    alertM :: String -> String -> IO ()
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, ALERT(), msg)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alertM)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def emergencyM(name: str, msg: str) -> IO[Unit]:  #159 (line in Coconut source)
    """
    emergencyM :: String -> String -> IO ()
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(logM)(name, EMERGENCY(), msg)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emergencyM)  #159 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def traplogging(  #166 (line in Coconut source)
    name: str,  #167 (line in Coconut source)
    priority: Priority,  #168 (line in Coconut source)
    description: str,  #169 (line in Coconut source)
    action: IO[_coconut_typevar_A_1]  #170 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #171 (line in Coconut source)
    """
    traplogging :: String -> Priority -> String -> IO a -> IO a
    -- logs an exception, after what it says about it, and raises it again
    """  #175 (line in Coconut source)
    @_coconut_tco  #176 (line in Coconut source)
    def _coconut_lambda_0(e: SomeException) -> IO[_coconut_typevar_A_1]:  #177 (line in Coconut source)
        return _coconut_tail_call_of(logM(  #177 (line in Coconut source)
                name, priority, f"{description}: {show(e)}" if description else show(e)  #178 (line in Coconut source)
            ).__bind__)(lambda _: throwIO(e))  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #176 (line in Coconut source)
        lambda: {"SomeException": lambda: SomeException, "IO": lambda: IO, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #177 (line in Coconut source)



    return _coconut_tail_call_of(catch)(action, (_coconut_lambda_0))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traplogging)  #166 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def addHandler(handler: LogHandler, logger: Logger) -> Logger:  #183 (line in Coconut source)
    """
    addHandler :: LogHandler a => a -> Logger -> Logger
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(logger._replace)(handlers=(handler, *logger.handlers))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHandler)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def removeHandler(logger: Logger) -> Logger:  #190 (line in Coconut source)
    """
    removeHandler :: Logger -> Logger
    -- removes the handler that was added last
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(logger._replace)(handlers=logger.handlers[1:])  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeHandler)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def setHandlers(handlers: _coconut.typing.Sequence[LogHandler], logger: Logger) -> Logger:  #198 (line in Coconut source)
    """
    setHandlers :: LogHandler a => [a] -> Logger -> Logger
    -- which can be of different types here
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(logger._replace)(handlers=tuple(handlers))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setHandlers)  #198 (line in Coconut source)


def getLevel(logger: Logger) -> Maybe[Priority]:  #206 (line in Coconut source)
    """
    getLevel :: Logger -> Maybe Priority
    """  #209 (line in Coconut source)
    return logger.level  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLevel)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def setLevel(priority: Priority, logger: Logger) -> Logger:  #213 (line in Coconut source)
    """
    setLevel :: Priority -> Logger -> Logger
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(logger._replace)(level=Just(priority))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setLevel)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def clearLevel(logger: Logger) -> Logger:  #220 (line in Coconut source)
    """
    clearLevel :: Logger -> Logger
    -- goes back to the level of the logger above it
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(logger._replace)(level=nothing)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearLevel)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def saveGlobalLogger(logger: Logger) -> IO[Unit]:  #228 (line in Coconut source)
    """
    saveGlobalLogger :: Logger -> IO ()
    -- makes a logger that was changed the one of its name
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar_)(_tree, lambda tree: IO(lambda: frozendict({**tree, logger.name: logger})))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveGlobalLogger)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def updateGlobalLogger(name: str, func: _coconut.typing.Callable[[Logger], Logger]) -> IO[Unit]:  #236 (line in Coconut source)
    """
    updateGlobalLogger :: String -> (Logger -> Logger) -> IO ()
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(getLogger(name).__bind__)(_coconut_base_compose(func, (saveGlobalLogger, 0, False)))  #240 (line in Coconut source)


#: removeAllHandlers :: IO ()
#: -- closes and removes the handlers of all loggers, such as before the program ends
if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateGlobalLogger)  #236 (line in Coconut source)


removeAllHandlers: IO[Unit] = modifyMVar_(_tree, lambda tree: (  #245 (line in Coconut source)
    mapM_(close, [h for logger in tree.values() for h in logger.handlers])  #246 (line in Coconut source)
    .__fmap__(lambda _: frozendict({n: l._replace(handlers=()) for n, l in tree.items()}))))  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)


__all__ = [  #251 (line in Coconut source)
    "Logger",  #252 (line in Coconut source)
    "Priority",  #253 (line in Coconut source)
    "DEBUG",  #254 (line in Coconut source)
    "INFO",  #255 (line in Coconut source)
    "NOTICE",  #256 (line in Coconut source)
    "WARNING",  #257 (line in Coconut source)
    "ERROR",  #258 (line in Coconut source)
    "CRITICAL",  #259 (line in Coconut source)
    "ALERT",  #260 (line in Coconut source)
    "EMERGENCY", "logM", "debugM", "infoM", "noticeM", "warningM", "errorM", "criticalM",  #261 (line in Coconut source)
    "alertM", "emergencyM", "removeAllHandlers", "traplogging", "logL", "getLogger",  #262 (line in Coconut source)
    "getRootLogger",  #263 (line in Coconut source)
    "rootLoggerName",  #264 (line in Coconut source)
    "addHandler",  #265 (line in Coconut source)
    "removeHandler",  #266 (line in Coconut source)
    "setHandlers",  #267 (line in Coconut source)
    "getLevel",  #268 (line in Coconut source)
    "setLevel", "clearLevel", "saveGlobalLogger", "updateGlobalLogger"]  #269 (line in Coconut source)
