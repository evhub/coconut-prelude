#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d28e011

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_hslogger.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.Log (the hslogger package), base32-bytestring, and random-shuffle."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import os  #3 (line in Coconut source)
import re  #4 (line in Coconut source)
import socket as python_socket  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.types import ErrorCall  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Control.Monad.Random import evalRand  #14 (line in Coconut source)
from prelude.Data.ByteString import Base32  #15 (line in Coconut source)
from prelude.Data.ByteString.Base32 import Hex  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #18 (line in Coconut source)
from prelude.System.IO import WriteMode  #19 (line in Coconut source)
from prelude.System.IO import hClose  #19 (line in Coconut source)
from prelude.System.IO import hSetEncoding  #19 (line in Coconut source)
from prelude.System.IO import mkTextEncoding  #19 (line in Coconut source)
from prelude.System.IO import openFile  #19 (line in Coconut source)
from prelude.System.Log.Formatter import LogFormatter  #20 (line in Coconut source)
from prelude.System.Log.Formatter import nullFormatter  #20 (line in Coconut source)
from prelude.System.Log.Formatter import simpleLogFormatter  #20 (line in Coconut source)
from prelude.System.Log.Formatter import tfLogFormatter  #20 (line in Coconut source)
from prelude.System.Log.Formatter import varFormatter  #20 (line in Coconut source)
from prelude.System.Log.Handler import LogHandler  #23 (line in Coconut source)
from prelude.System.Log.Handler import close  #23 (line in Coconut source)
from prelude.System.Log.Handler import getFormatter  #23 (line in Coconut source)
from prelude.System.Log.Handler import handle  #23 (line in Coconut source)
from prelude.System.Log.Handler import setFormatter  #23 (line in Coconut source)
from prelude.System.Log.Handler import getLevel as handlerLevel  #30 (line in Coconut source)
from prelude.System.Log.Handler import setLevel as setHandlerLevel  #30 (line in Coconut source)
from prelude.System.Log.Handler.Log4jXML import log4jFileHandler  #34 (line in Coconut source)
from prelude.System.Log.Handler.Log4jXML import log4jFileHandler_  #34 (line in Coconut source)
from prelude.System.Log.Handler.Simple import fileHandler  #35 (line in Coconut source)
from prelude.System.Log.Handler.Simple import verboseStreamHandler  #35 (line in Coconut source)
from prelude.System.Log.Handler.Syslog import LOCAL0  #36 (line in Coconut source)
from prelude.System.Log.Handler.Syslog import openlog_local  #36 (line in Coconut source)
from prelude.System.Log.Handler.Syslog import openlog_remote  #36 (line in Coconut source)
from prelude.System.Log.Handler.Syslog import PERROR  #36 (line in Coconut source)
from prelude.System.Log.Handler.Syslog import PID  #36 (line in Coconut source)
from prelude.System.Log.Handler.Syslog import USER  #36 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.Log.Logger")  # NOQA (all of it is tested)  #39 (line in Coconut source)
from prelude.System.Log.Logger import *  # NOQA (all of it is tested)  #39 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #39 (line in Coconut source)
from prelude.System.Random import mkStdGen  #40 (line in Coconut source)
from prelude.System.Random.Shuffle import shuffle  #41 (line in Coconut source)
from prelude.System.Random.Shuffle import shuffle_  #41 (line in Coconut source)
from prelude.System.Random.Shuffle import shuffleM  #41 (line in Coconut source)
from prelude.tests.helpers import raised  #42 (line in Coconut source)

needs_unix = pytest.mark.skipif(  #44 (line in Coconut source)
    not (hasattr)(python_socket, "AF_UNIX"), reason="there are no such sockets here")  #45 (line in Coconut source)


class Remember(_coconut.NamedTuple("Remember", [("priority", 'Priority'), ("formatter", 'LogFormatter'), ("ref", 'T.Any')]), LogHandler):  #49 (line in Coconut source)
    """A handler that keeps the messages."""  #50 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('priority', 'formatter', 'ref')  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        priority: Priority  #49 (line in Coconut source)
        formatter: LogFormatter  #49 (line in Coconut source)
        ref: T.Any  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (priority, formatter, ref,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

    @_coconut_tco  #52 (line in Coconut source)
    def __emit__(self, record: T.Any, name: str) -> IO[T.Any]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(modifyIORef)(self.ref, (_coconut_complex_partial(_coconut.operator.add, {1: [(record[1], name),]}, 2, ())))  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('priority', 'formatter', 'ref'))  #53 (line in Coconut source)

@pytest.fixture  #56 (line in Coconut source)
@_coconut_lazy_annotated  #57 (line in Coconut source)
def log() -> T.Any:  #57 (line in Coconut source)
    """What's logged, by loggers that are as they were in the beginning (without the handler for stderr)."""  #58 (line in Coconut source)
    ref = unIO(newIORef([]))  #59 (line in Coconut source)
    root = unIO(getRootLogger)  #60 (line in Coconut source)
    unIO(saveGlobalLogger(setHandlers([Remember(DEBUG(), nullFormatter, ref),], root)))  #61 (line in Coconut source)
    yield ref  #62 (line in Coconut source)
    unIO(saveGlobalLogger(root))  #63 (line in Coconut source)



def _logged(ref: T.Any) -> T.List[str]:  #66 (line in Coconut source)
    return [msg for msg, _ in unIO(readIORef(ref))]  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #66 (line in Coconut source)


def test_levels(log: T.Any) -> None:  #69 (line in Coconut source)
    @do  #70 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #71 (line in Coconut source)
    async def program() -> IO[T.Any]:  #71 (line in Coconut source)
        await debugM("Levels", "no")  #72 (line in Coconut source)
        await warningM("Levels", "yes")  #73 (line in Coconut source)
        await updateGlobalLogger("Levels", _coconut_partial(setLevel, INFO()))  #74 (line in Coconut source)
        await infoM("Levels.Below", "now")  #75 (line in Coconut source)
        await debugM("Levels.Below", "still not")  #76 (line in Coconut source)
        await updateGlobalLogger("Levels.Below", _coconut_partial(setLevel, ERROR()))  #77 (line in Coconut source)
        await warningM("Levels.Below", "not any more")  #78 (line in Coconut source)
        await updateGlobalLogger("Levels.Below", clearLevel)  #79 (line in Coconut source)
        await noticeM("Levels.Below", "again")  #80 (line in Coconut source)
        levels = await getLogger("Levels"), await getLogger("Levels.Below")  #81 (line in Coconut source)
        return pure([getLevel(l) for l in levels])  #82 (line in Coconut source)


    assert unIO(program()) == [Just(INFO()), nothing]  #84 (line in Coconut source)
    assert _logged(log) == ["yes", "now", "again"]  #85 (line in Coconut source)
    assert [name for _, name in unIO(readIORef(log))] == [  #86 (line in Coconut source)
        "Levels",  #87 (line in Coconut source)
        "Levels.Below",  #88 (line in Coconut source)
        "Levels.Below"]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_levels)  #69 (line in Coconut source)


def test_each_priority(log: T.Any) -> None:  #93 (line in Coconut source)
    unIO(updateGlobalLogger("Each", _coconut_partial(setLevel, DEBUG())))  #94 (line in Coconut source)
    functions = [debugM, infoM, noticeM, warningM, errorM, criticalM, alertM, emergencyM]  #95 (line in Coconut source)
    unIO(updateGlobalLogger(rootLoggerName, _coconut_partial(addHandler,  #96 (line in Coconut source)
        Remember(ERROR(), simpleLogFormatter("$prio"), log))))  #97 (line in Coconut source)
    consume(map(lambda f: unIO(f("Each", "-")), functions))  #99 (line in Coconut source)
    shown = _logged(log)  #100 (line in Coconut source)
    assert shown[3:5] == ["-", "ERROR"] or shown[3:5] == ["-", "-"]  #101 (line in Coconut source)
    assert [x for x in shown if x != "-"] == ["ERROR", "CRITICAL", "ALERT", "EMERGENCY"]  #102 (line in Coconut source)
    assert shown.count("-") == 8  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_each_priority)  #93 (line in Coconut source)


def test_handlers(log: T.Any) -> None:  #106 (line in Coconut source)
    own = unIO(newIORef([]))  #107 (line in Coconut source)
    logger = unIO(getLogger("Handlers.One"))  #108 (line in Coconut source)
    handler = Remember(INFO(), nullFormatter, own)  #109 (line in Coconut source)
    with_two = (  #110 (line in Coconut source)
        (addHandler)(setHandlerLevel(handler, ERROR()),  #113 (line in Coconut source)
        (addHandler)(handler, logger)))  #112 (line in Coconut source)
    assert [handlerLevel(h) for h in with_two.handlers] == [ERROR(), INFO()]  #115 (line in Coconut source)
    unIO(logL(with_two, ERROR(), "a"))  #116 (line in Coconut source)
    unIO(logL(removeHandler(with_two), ERROR(), "b"))  #117 (line in Coconut source)
    assert (_logged(own), _logged(log)) == (["a", "a", "b"], ["a", "b"])  #118 (line in Coconut source)
    assert removeHandler(logger) == logger  #119 (line in Coconut source)
    # (it wasn't saved)
    unIO(errorM("Handlers.One", "c"))  #121 (line in Coconut source)
    assert _logged(own) == ["a", "a", "b"]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handlers)  #106 (line in Coconut source)


def test_traplogging(log: T.Any) -> None:  #125 (line in Coconut source)
    failing = IO(lambda: {}["key"])  #126 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        (isinstance)(  #129 (line in Coconut source)
        raised(lambda: unIO(traplogging("Trap", ERROR(), "oh no", failing))),  #128 (line in Coconut source)
        KeyError))  #129 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        (isinstance)(  #133 (line in Coconut source)
        raised(lambda: unIO(traplogging("Trap", ERROR(), "", failing))),  #132 (line in Coconut source)
        KeyError))  #133 (line in Coconut source)
    assert unIO(traplogging("Trap", ERROR(), "", IO(lambda: 1))) == 1  #135 (line in Coconut source)
    first, second = _logged(log)  #136 (line in Coconut source)
    assert first == "oh no: " + second and "key" in second  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traplogging)  #125 (line in Coconut source)


def test_formatters() -> None:  #140 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def shown(formatter: T.Any) -> str:  #141 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(  #141 (line in Coconut source)
            formatter(None, (NOTICE(), "hi $prio"), "A.B"))  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"T": lambda: T, "str": lambda: str})  #141 (line in Coconut source)


    assert shown(nullFormatter) == "hi $prio"  #145 (line in Coconut source)
    assert shown(simpleLogFormatter("$loggername/$prio: $msg $nothing$")) == (  #146 (line in Coconut source)
        "A.B/NOTICE: hi $prio $nothing$")  #147 (line in Coconut source)
    assert shown(simpleLogFormatter("$pid")) == str(os.getpid())  #149 (line in Coconut source)
    assert re.fullmatch(  #150 (line in Coconut source)
        r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d \S.*", shown(simpleLogFormatter("$time")))  #151 (line in Coconut source)
    assert re.fullmatch(  #153 (line in Coconut source)
        r"\d{4} ThreadId \d+", shown(tfLogFormatter("%Y", "$utcTime $tid")))  #154 (line in Coconut source)
    own = [("prio", IO(lambda: "!")), ("pr", IO(lambda: "?"))]  #156 (line in Coconut source)
    assert shown(varFormatter(own, "$prio$pr$prior$msg")) == "!?!rhi $prio"  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_formatters)  #140 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #160 (line in Coconut source)
    path = str(tmp_path / "log.txt")  #161 (line in Coconut source)

    @do  #163 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #164 (line in Coconut source)
    async def program() -> IO[T.Any]:  #164 (line in Coconut source)
        handler = await fileHandler(path, INFO())  #165 (line in Coconut source)
        named = setFormatter(handler, simpleLogFormatter("$loggername: $msg"))  #166 (line in Coconut source)
        assert getFormatter(handler) is nullFormatter  #167 (line in Coconut source)
        await handle(handler, (INFO(), "one"), "x")  #168 (line in Coconut source)
        await handle(handler, (DEBUG(), "two"), "x")  #169 (line in Coconut source)
        await handle(named, (ALERT(), "three"), "x")  #170 (line in Coconut source)
        await close(handler)  #171 (line in Coconut source)
        again = await fileHandler(path, INFO())  #172 (line in Coconut source)
        await handle(again, (INFO(), "four"), "x")  #173 (line in Coconut source)
        return close(again)  #174 (line in Coconut source)


    unIO(program())  #176 (line in Coconut source)
    assert (tmp_path / "log.txt").read_text(encoding="utf-8") == "one\nx: three\nfour\n"  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #160 (line in Coconut source)


def test_encodings(tmp_path: T.Any) -> None:  #180 (line in Coconut source)
    @do  #181 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #182 (line in Coconut source)
    async def program() -> IO[T.Any]:  #182 (line in Coconut source)
        file = await openFile(str(tmp_path / "ascii.txt"), WriteMode())  #183 (line in Coconut source)
        await hSetEncoding(file, await mkTextEncoding("ascii"))  #184 (line in Coconut source)
        handler = await verboseStreamHandler(file, DEBUG())  #185 (line in Coconut source)
        await handle(handler, (INFO(), "fine"), "x")  #186 (line in Coconut source)
        await handle(handler, (INFO(), "caf\xe9"), "x")  #187 (line in Coconut source)
        await close(handler)  #188 (line in Coconut source)
        return hClose(file)  #189 (line in Coconut source)


    unIO(program())  #191 (line in Coconut source)
    fine, broken = (tmp_path / "ascii.txt").read_text(encoding="ascii").splitlines()  #192 (line in Coconut source)
    assert fine == "[x/INFO] fine", TYPE_CHECKING or _coconut_assert_msg('fine == "[x/INFO] fine"', 'fine', fine)  #193 (line in Coconut source)
    assert broken.startswith("Error writing log message: ")  #194 (line in Coconut source)
    assert broken.endswith("(original message: [x/INFO] caf\\233)")  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encodings)  #180 (line in Coconut source)


def test_log4j(tmp_path: T.Any) -> None:  #198 (line in Coconut source)
    @do  #199 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str, "IO": lambda: not TYPE_CHECKING and IO})  #200 (line in Coconut source)
    async def program(make: T.Any, path: str) -> IO[T.Any]:  #200 (line in Coconut source)
        handler = await make(path, DEBUG())  #201 (line in Coconut source)
        await handle(handler, (EMERGENCY(), "a < b ]]>"), 'x"<')  #202 (line in Coconut source)
        return close(handler)  #203 (line in Coconut source)


    @_coconut_tco  #205 (line in Coconut source)
    def written(make: T.Any, name: str) -> str:  #205 (line in Coconut source)
        unIO(program(make, str(tmp_path / name)))  #206 (line in Coconut source)
        return _coconut_tail_call_of((tmp_path / name).read_text)(encoding="utf-8")  #207 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(written, None, lambda: {"T": lambda: T, "str": lambda: str})  #205 (line in Coconut source)


    assert re.fullmatch(  #209 (line in Coconut source)
        r'<log4j:event logger="x&quot;&lt;" timestamp="\d{13}" level="EMERGENCY" '  #210 (line in Coconut source)
        + r'thread="ThreadId \d+"><log4j:message><!\[CDATA\[a < b \]\]&lt;\]\]>'  #211 (line in Coconut source)
        + r"</log4j:message></log4j:event>\n",  #212 (line in Coconut source)
        written(log4jFileHandler, "a.xml"))  #213 (line in Coconut source)
    assert 'level="FATAL"' in written(log4jFileHandler_, "b.xml")  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_log4j)  #198 (line in Coconut source)


def test_syslog() -> None:  #218 (line in Coconut source)
    server = python_socket.socket(python_socket.AF_INET, python_socket.SOCK_DGRAM)  #219 (line in Coconut source)
    server.bind(("127.0.0.1", 0))  #220 (line in Coconut source)
    server.settimeout(10)  #221 (line in Coconut source)

    @do  #223 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #224 (line in Coconut source)
    async def program() -> IO[T.Any]:  #224 (line in Coconut source)
        port = server.getsockname()[1]  #225 (line in Coconut source)
        handler = await openlog_remote(  #226 (line in Coconut source)
            AF_INET, "127.0.0.1", port, "me", [PID(),], LOCAL0(), INFO())  #227 (line in Coconut source)
        await handle(handler, (WARNING(), "caf\xe9"), "x")  #229 (line in Coconut source)
        return close(handler)  #230 (line in Coconut source)


    unIO(program())  #232 (line in Coconut source)
    # (16 * 8 + 4)
    assert server.recv(1000).decode() == f"<132>me[{os.getpid()}]: [x/WARNING] caf\xe9\0"  #234 (line in Coconut source)
    server.close()  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_syslog)  #218 (line in Coconut source)


@needs_unix  #238 (line in Coconut source)
@pytest.mark.parametrize("kind", ["SOCK_DGRAM", "SOCK_STREAM"])  #239 (line in Coconut source)
@_coconut_lazy_annotated  #240 (line in Coconut source)
def test_local_syslog(kind: str, capfd: T.Any) -> None:  #240 (line in Coconut source)
    from tempfile import TemporaryDirectory  #241 (line in Coconut source)
    with TemporaryDirectory() as folder:  #242 (line in Coconut source)
        path = os.path.join(folder, "log")  #243 (line in Coconut source)
        server = python_socket.socket(  #244 (line in Coconut source)
            python_socket.AF_UNIX, (getattr)(python_socket, kind))  #245 (line in Coconut source)
        server.bind(path)  #247 (line in Coconut source)
        server.settimeout(10)  #248 (line in Coconut source)
        if kind == "SOCK_STREAM":  #249 (line in Coconut source)
            server.listen(1)  #250 (line in Coconut source)

        @do  #252 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #253 (line in Coconut source)
        async def program() -> IO[T.Any]:  #253 (line in Coconut source)
            handler = await openlog_local(path, "me", [PERROR(),], USER(), DEBUG())  #254 (line in Coconut source)
            await handle(handler, (EMERGENCY(), "hello"), "x")  #255 (line in Coconut source)
            return close(handler)  #256 (line in Coconut source)


        unIO(program())  #258 (line in Coconut source)
        connection = server.accept()[0] if kind == "SOCK_STREAM" else server  #259 (line in Coconut source)
        assert connection.recv(1000) == b"<8>me: [x/EMERGENCY] hello\0"  #260 (line in Coconut source)
        connection.close()  #261 (line in Coconut source)
        server.close()  #262 (line in Coconut source)



def test_removing_all_handlers() -> None:  #265 (line in Coconut source)
    root = unIO(getRootLogger)  #266 (line in Coconut source)
    assert root.level == Just(WARNING()) and len(root.handlers) == 1  #267 (line in Coconut source)
    unIO(removeAllHandlers)  #268 (line in Coconut source)
    assert unIO(getRootLogger).handlers == ()  #269 (line in Coconut source)
    unIO(saveGlobalLogger(root))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_removing_all_handlers)  #265 (line in Coconut source)


def test_base32() -> None:  #273 (line in Coconut source)
    words = [b"foobar"[:n] for n in range(7)]  #274 (line in Coconut source)
    encoded = [  #275 (line in Coconut source)
        b"",  #276 (line in Coconut source)
        b"MY======",  #277 (line in Coconut source)
        b"MZXQ====",  #278 (line in Coconut source)
        b"MZXW6===",  #279 (line in Coconut source)
        b"MZXW6YQ=",  #280 (line in Coconut source)
        b"MZXW6YTB",  #281 (line in Coconut source)
        b"MZXW6YTBOI======"]  #282 (line in Coconut source)
    in_hex = [  #284 (line in Coconut source)
        b"",  #285 (line in Coconut source)
        b"CO======",  #286 (line in Coconut source)
        b"CPNG====",  #287 (line in Coconut source)
        b"CPNMU===",  #288 (line in Coconut source)
        b"CPNMUOG=",  #289 (line in Coconut source)
        b"CPNMUOJ1",  #290 (line in Coconut source)
        b"CPNMUOJ1E8======"]  #291 (line in Coconut source)
    assert (  #293 (line in Coconut source)
        list(map(Base32.encode, words)) == encoded  #294 (line in Coconut source)
        and list(map(Hex.encode, words)) == in_hex)  #295 (line in Coconut source)
    ways = [ident, _coconut.operator.methodcaller("rstrip", b"="), ((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))]  #297 (line in Coconut source)
    assert all(  #298 (line in Coconut source)
        (Base32.decode(way(b)) == Right(w) == Hex.decode(way(h))  #299 (line in Coconut source)
        for way in ways for w, b, h in zip(words, encoded, in_hex)))  #300 (line in Coconut source)
    assert Base32.decode(b"MZ1W") == Left("'1' is not base32 character")  #302 (line in Coconut source)
    assert Hex.decode(b"CPZ") == Left("'Z' is not base32 character")  #303 (line in Coconut source)
    assert Base32.decodeLenient(b"MZ-XW 6YTB 1") == Right(b"fooba")  #304 (line in Coconut source)
    assert Hex.decodeLenient(b"CP\nNM U-OG") == Right(b"foob")  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_base32)  #273 (line in Coconut source)


def test_shuffling() -> None:  #308 (line in Coconut source)
    assert shuffle("abcde", [3, 0, 2, 1]) == ["d", "a", "e", "c", "b"]  #309 (line in Coconut source)
    assert shuffle([], []) == [] and shuffle([1,], []) == [1,]  #310 (line in Coconut source)
    assert (isinstance)(raised(lambda: shuffle([1, 2], [])), ErrorCall)  #311 (line in Coconut source)
    xs = list(range(50))  #312 (line in Coconut source)
    ours = shuffle_(xs, 50, mkStdGen(1))  #313 (line in Coconut source)
    assert ours != xs and sorted(ours) == xs  #314 (line in Coconut source)
    # (it takes the same numbers)
    assert evalRand(shuffleM(xs), mkStdGen(1)) == ours  #316 (line in Coconut source)
    firsts = {evalRand(shuffleM("abc"), mkStdGen(n))[0] for n in range(40)}  #317 (line in Coconut source)
    assert firsts == set("abc")  #318 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shuffling)  #308 (line in Coconut source)
