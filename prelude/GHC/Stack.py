#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5cfa7520

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/GHC/Stack.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
GHC.Stack: call stacks as values.

Every Python function has a call stack, so there's no HasCallStack: calling
callStack() anywhere gives the stack there, from the innermost call out,
without the frames of Coconut's own runtime. In a module compiled from
Coconut, locations are lines of the Coconut source. A function that made a
tail call isn't on the stack, since Coconut optimizes tail calls (use
--no-tco to see them all).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
import linecache as _linecache  #13 (line in Coconut source)
import re as _re  #14 (line in Coconut source)
import sys as _sys  #15 (line in Coconut source)
import types as _types  #16 (line in Coconut source)

from prelude.base.types import ErrorCall  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.masking import _unwind  #20 (line in Coconut source)
from prelude.base.deriving import _is_library  #21 (line in Coconut source)


class SrcLoc(_coconut.NamedTuple("SrcLoc", [("srcLocModule", 'str'), ("srcLocFile", 'str'), ("srcLocStartLine", 'int')])):  #24 (line in Coconut source)
    """
    data SrcLoc
    -- a place in the source (Python doesn't record packages or columns)
    """  #28 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('srcLocModule', 'srcLocFile', 'srcLocStartLine')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        srcLocModule: str  #24 (line in Coconut source)
        srcLocFile: str  #24 (line in Coconut source)
        srcLocStartLine: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (srcLocModule, srcLocFile, srcLocStartLine,) = _coconut.data_field_getters(3)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('srcLocModule', 'srcLocFile', 'srcLocStartLine'))  #24 (line in Coconut source)

class CallStack(_coconut.NamedTuple("CallStack", [("calls", 'T.Tuple[(_coconut.typing.Tuple[str, SrcLoc]), ...]')])):  #31 (line in Coconut source)
    """
    data CallStack
    -- the name of each function that was called and where it was called
    --  from, innermost first
    """  #36 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('calls',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        calls: T.Tuple[(_coconut.typing.Tuple[str, SrcLoc]), ...]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (calls,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls, calls: T.Tuple[(_coconut.typing.Tuple[str, SrcLoc]), ...]=()):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (calls,))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #31 (line in Coconut source)
        _field_defaults = {"calls": __new__.__defaults__[0]}  #31 (line in Coconut source)

    @_coconut_tco  #37 (line in Coconut source)
    def __show__(self) -> str:  #37 (line in Coconut source)
        return _coconut_tail_call_of(prettyCallStack)(self)  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('calls',))  #37 (line in Coconut source)

emptyCallStack = CallStack()  #40 (line in Coconut source)

_source_line = _re.compile(r"#.*?(\d+) \(line in Coconut source\)$")  #42 (line in Coconut source)


def _location(frame: _types.FrameType, line: int) -> SrcLoc:  #45 (line in Coconut source)
    """Where in the source line of frame's code is."""  #46 (line in Coconut source)
    path = frame.f_code.co_filename  #47 (line in Coconut source)
    module = frame.f_globals.get("__name__", "?")  #48 (line in Coconut source)
    found = _source_line.search(_linecache.getline(path, line).rstrip())  #49 (line in Coconut source)
    return (  #50 (line in Coconut source)
        SrcLoc(module, path.removesuffix(".py") + ".coco", int(found.group(1))) if found  #51 (line in Coconut source)
        else SrcLoc(module, path, line))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_location)  #45 (line in Coconut source)


def _is_runtime(frame: _types.FrameType) -> bool:  #56 (line in Coconut source)
    """Whether frame is in Coconut's runtime (the header, or the __coconut__ module)."""  #57 (line in Coconut source)
    return (  #58 (line in Coconut source)
        frame.f_globals.get("__name__", "").rpartition(".")[2] == "__coconut__"  #59 (line in Coconut source)
        or frame.f_code.co_name.startswith(("_coconut", "tail_call_optimized_func"))  #60 (line in Coconut source)
        and not frame.f_code.co_name.startswith("_coconut_where_"))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_runtime)  #56 (line in Coconut source)


def _frames(innermost: _types.FrameType) -> _coconut.typing.Sequence[_types.FrameType]:  #65 (line in Coconut source)
    """The frames from innermost out, without Coconut's."""  #66 (line in Coconut source)
    return (  #67 (line in Coconut source)
        (list)(  #70 (line in Coconut source)
        (filter)(lambda frame: not _is_runtime(frame),  #69 (line in Coconut source)
        unfold(_unwind, innermost))))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frames)  #65 (line in Coconut source)


def _stack_from(innermost: _types.FrameType) -> CallStack:  #74 (line in Coconut source)
    """The calls that led to innermost, each with where it was called from."""  #75 (line in Coconut source)
    _coconut_where_frames_0 = _frames(innermost)  #80 (line in Coconut source)


    return CallStack(tuple(  #76 (line in Coconut source)
        ((callee.f_code.co_name, _location(caller, caller.f_lineno))  #77 (line in Coconut source)
        for callee, caller in zip(_coconut_where_frames_0, _coconut_where_frames_0[1:]))))  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack_from)  #74 (line in Coconut source)


def _is_program(frame: _types.FrameType) -> bool:  #83 (line in Coconut source)
    """Whether frame is in a program that uses the prelude."""  #84 (line in Coconut source)
    return not _is_runtime(frame) and not _is_library(frame.f_globals.get("__name__", ""))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_program)  #83 (line in Coconut source)


def _calling_frame(inside: str, start: _types.FrameType) -> _coconut.typing.Optional[_types.FrameType]:  #88 (line in Coconut source)
    """
    The frame that the modules whose names start with inside were called
    from, if that's not in the prelude (which it is if the function that
    called them was optimized away as a tail call).
    """  #93 (line in Coconut source)
    frame = next((  #94 (line in Coconut source)
            f for f in unfold(_unwind, start)  #96 (line in Coconut source)
            if not _is_runtime(f) and not f.f_globals.get("__name__", "").startswith(  #97 (line in Coconut source)
                inside)),  #98 (line in Coconut source)
        None)  #101 (line in Coconut source)
    return frame if frame is not None and _is_program(frame) else None  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calling_frame)  #88 (line in Coconut source)


def _called_from(inside: str) -> Maybe[SrcLoc]:  #106 (line in Coconut source)
    """Where the modules whose names start with inside were called from (see _calling_frame)."""  #107 (line in Coconut source)
    frame = _calling_frame(inside, _sys._getframe(1))  #108 (line in Coconut source)
    return nothing if frame is None else Just(_location(frame, frame.f_lineno))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_called_from)  #106 (line in Coconut source)


def callStack() -> CallStack:  #112 (line in Coconut source)
    """
    callStack :: HasCallStack => CallStack
    -- the calls that led to the function that calls this
    """  #116 (line in Coconut source)
    return _stack_from(_sys._getframe(1))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callStack)  #112 (line in Coconut source)


def getCallStack(stack: CallStack) -> T.List[(_coconut.typing.Tuple[str, SrcLoc])]:  #120 (line in Coconut source)
    """
    getCallStack :: CallStack -> [([Char], SrcLoc)]
    """  #123 (line in Coconut source)
    return list(stack.calls)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCallStack)  #120 (line in Coconut source)


def fromCallSiteList(calls: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, SrcLoc])]) -> CallStack:  #127 (line in Coconut source)
    """
    fromCallSiteList :: [([Char], SrcLoc)] -> CallStack
    """  #130 (line in Coconut source)
    return CallStack(tuple(calls))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromCallSiteList)  #127 (line in Coconut source)


def pushCallStack(call_site: (_coconut.typing.Tuple[str, SrcLoc]), stack: CallStack) -> CallStack:  #134 (line in Coconut source)
    """
    pushCallStack :: ([Char], SrcLoc) -> CallStack -> CallStack
    """  #137 (line in Coconut source)
    return CallStack((call_site,) + stack.calls)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushCallStack)  #134 (line in Coconut source)


def popCallStack(stack: CallStack) -> CallStack:  #141 (line in Coconut source)
    """
    popCallStack :: CallStack -> CallStack
    -- without the innermost call
    """  #145 (line in Coconut source)
    return CallStack(stack.calls[1:])  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popCallStack)  #141 (line in Coconut source)


def prettySrcLoc(loc: SrcLoc) -> str:  #149 (line in Coconut source)
    """
    prettySrcLoc :: SrcLoc -> String
    """  #152 (line in Coconut source)
    return f"{loc.srcLocFile}:{loc.srcLocStartLine} in {loc.srcLocModule}"  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettySrcLoc)  #149 (line in Coconut source)


def prettyCallStack(stack: CallStack) -> str:  #156 (line in Coconut source)
    """
    prettyCallStack :: CallStack -> String
    """  #159 (line in Coconut source)
    return "\n".join(  #160 (line in Coconut source)
        ["CallStack (from HasCallStack):",]  #161 (line in Coconut source)
        + [f"  {name}, called at {prettySrcLoc(loc)}" for name, loc in stack.calls]  #162 (line in Coconut source)
        ) if stack.calls else ""  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyCallStack)  #156 (line in Coconut source)


def _current() -> T.List[str]:  #166 (line in Coconut source)
    return [  #167 (line in Coconut source)
        f"{name} ({prettySrcLoc(loc)})"  #168 (line in Coconut source)
        for name, loc in reversed(_stack_from(_sys._getframe(1)).calls)]  #169 (line in Coconut source)


#: currentCallStack :: IO [String]
#: -- from the outermost call in
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_current)  #166 (line in Coconut source)


currentCallStack: IO[T.List[str]] = IO(_current)  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


def errorWithStackTrace(msg: str) -> T.NoReturn:  #178 (line in Coconut source)
    """
    errorWithStackTrace :: String -> a
    """  #181 (line in Coconut source)
    raise ErrorCall(msg + "\n" + prettyCallStack(_stack_from(_sys._getframe(1))))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorWithStackTrace)  #178 (line in Coconut source)


__all__ = [  #185 (line in Coconut source)
    "SrcLoc",  #186 (line in Coconut source)
    "CallStack",  #187 (line in Coconut source)
    "emptyCallStack",  #188 (line in Coconut source)
    "callStack",  #189 (line in Coconut source)
    "getCallStack",  #190 (line in Coconut source)
    "fromCallSiteList",  #191 (line in Coconut source)
    "pushCallStack",  #192 (line in Coconut source)
    "popCallStack",  #193 (line in Coconut source)
    "prettySrcLoc",  #194 (line in Coconut source)
    "prettyCallStack",  #195 (line in Coconut source)
    "currentCallStack",  #196 (line in Coconut source)
    "errorWithStackTrace"]  #197 (line in Coconut source)
