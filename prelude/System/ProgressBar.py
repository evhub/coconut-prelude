#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe170fcab

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/System/ProgressBar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.ProgressBar (the terminal-progress-bar package): a bar that shows how
much of some work is done, on one line of a terminal.

    @do
    async def main() -> IO[Unit]:
        bar = await newProgressBar(defStyle, 10, Progress(0, len(files)))
        return mapM_((file => convert(file) `seqM` incProgress(bar, 1)), files)

    [=====================>...........................................]  33%

A style is a record, whose fields have defaults, so changing a few of them is

    Style(stylePrefix="converting", stylePostfix=exact, styleDone="#")

A label is anything that can be shown beside the bar: a str that stays the
same, or a Label, which knows the progress and the time (percentage, exact,
elapsedTime(renderDuration), …); they're joined with <>. A progress can also
have something of your own in it for a Label to show, such as a file's name.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
from fractions import Fraction as _Fraction  #23 (line in Coconut source)

from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.base.io import IO  #27 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.base.types import maybe  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #29 (line in Coconut source)
from prelude.Control.Monad import when  #30 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import diffUTCTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #31 (line in Coconut source)
from prelude.System.Console.ANSI import hGetTerminalSize  #32 (line in Coconut source)
from prelude.System.IO import hFlush  #33 (line in Coconut source)
from prelude.System.IO import hPutStr  #33 (line in Coconut source)
from prelude.System.IO import stderr  #33 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Progress(_coconut.typing.Tuple['int', 'int', '_coconut_typevar_S_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #36 (line in Coconut source)
        __match_args__ = ('progressDone', 'progressTodo', 'progressCustom')  #36 (line in Coconut source)
        def __new__(cls, progressDone: 'int', progressTodo: 'int', progressCustom: '_coconut_typevar_S_0'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def progressDone(self) -> 'int':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def progressTodo(self) -> 'int':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def progressCustom(self) -> '_coconut_typevar_S_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Progress(_coconut.NamedTuple("Progress", [("progressDone", 'int'), ("progressTodo", 'int'), ("progressCustom", '_coconut_typevar_S_0')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Progress(_coconut_data_fields_Progress[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #36 (line in Coconut source)
    """
    data Progress s = Progress
        { progressDone :: Int
        , progressTodo :: Int  -- in all, including what's done
        , progressCustom :: s  -- for labels of your own
        }
    """  #43 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('progressDone', 'progressTodo', 'progressCustom')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        progressDone: int  #36 (line in Coconut source)
        progressTodo: int  #36 (line in Coconut source)
        progressCustom: _coconut_typevar_S_0  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (progressDone, progressTodo, progressCustom,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    def __new__(cls, progressDone: int, progressTodo: int, progressCustom: _coconut_typevar_S_0=()):  #36 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (progressDone, progressTodo, progressCustom))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #36 (line in Coconut source)
        _field_defaults = {"progressCustom": __new__.__defaults__[0]}  #36 (line in Coconut source)

    @property  #44 (line in Coconut source)
    def finished(self) -> bool:  #45 (line in Coconut source)
        return self.progressDone >= self.progressTodo  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('progressDone', 'progressTodo', 'progressCustom'))  #45 (line in Coconut source)

class Timing(_coconut.NamedTuple("Timing", [("timingStart", 'UTCTime'), ("timingLastUpdate", 'UTCTime')])):  #48 (line in Coconut source)
    """
    data Timing = Timing {timingStart, timingLastUpdate :: UTCTime}
    """  #51 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('timingStart', 'timingLastUpdate')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        timingStart: UTCTime  #48 (line in Coconut source)
        timingLastUpdate: UTCTime  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (timingStart, timingLastUpdate,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    @property  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def elapsed(self) -> NominalDiffTime:  #54 (line in Coconut source)
        return _coconut_tail_call_of(diffUTCTime)(self.timingLastUpdate, self.timingStart)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('timingStart', 'timingLastUpdate'))  #55 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_Label(_coconut.typing.Tuple['_coconut.typing.Callable[[Progress[_coconut_typevar_S_1], Timing], str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #58 (line in Coconut source)
        __match_args__ = ('runLabel',)  #58 (line in Coconut source)
        def __new__(cls, runLabel: '_coconut.typing.Callable[[Progress[_coconut_typevar_S_1], Timing], str]'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def runLabel(self) -> '_coconut.typing.Callable[[Progress[_coconut_typevar_S_1], Timing], str]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_Label(_coconut.NamedTuple("Label", [("runLabel", '_coconut.typing.Callable[[Progress[_coconut_typevar_S_1], Timing], str]')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class Label(_coconut_data_fields_Label[_coconut_typevar_S_1], _coconut.typing.Generic[_coconut_typevar_S_1]):  #58 (line in Coconut source)
    """
    newtype Label s = Label {runLabel :: Progress s -> Timing -> Text}
    -- text beside the bar. A Monoid
    """  #62 (line in Coconut source)

    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('runLabel',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        runLabel: _coconut.typing.Callable[[Progress[_coconut_typevar_S_1], Timing], str]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runLabel,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

    def __mappend__(self, other: _coconut.typing.Union[Label[_coconut_typevar_S_1], str]) -> Label[_coconut_typevar_S_1]:  #64 (line in Coconut source)
        return Label(  #64 (line in Coconut source)
            lambda progress, timing: (  #65 (line in Coconut source)
                self.runLabel(progress, timing) + _as_label(other).runLabel(progress, timing)))  #66 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __mempty__() -> Label[T.Any]:  #71 (line in Coconut source)
        return _coconut_tail_call_of(msg)("")  #71 (line in Coconut source)


    #: type EscapeCode s = Progress s -> Text
    #: -- something that isn't seen, such as setSGRCode([...])

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runLabel',))  #71 (line in Coconut source)

_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #76 (line in Coconut source)
if TYPE_CHECKING:  #76 (line in Coconut source)
    EscapeCode = _coconut.TypeAliasType("EscapeCode", '_coconut.typing.Callable[[Progress[_coconut_typevar_S_2]], str]', type_params=(_coconut_typevar_S_2,))  # type: _coconut.typing.TypeAlias  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    EscapeCode = _coconut_type_alias('EscapeCode', '_coconut.typing.Callable[[Progress[_coconut_typevar_S_2]], str]', _coconut.globals(), None, None, (_coconut_typevar_S_2,))  #76 (line in Coconut source)



if TYPE_CHECKING:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def _as_label(label: _coconut.typing.Union[Label[T.Any], str]) -> Label[T.Any]:  #79 (line in Coconut source)

        if _coconut.isinstance(label, str):  #81 (line in Coconut source)
            _coconut_case_label_0 = label  #81 (line in Coconut source)
            return msg(_coconut_case_label_0)  #81 (line in Coconut source)
        return label  #82 (line in Coconut source)


else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('0 label', {"label": '_coconut.typing.Union[Label[T.Any], str]', "return": 'Label[T.Any]'})  #79 (line in Coconut source)
    def _as_label(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("label" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("label")  #81 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #81 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_match_temp_0  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                label = _coconut_match_set_name_label  #81 (line in Coconut source)

                return _coconut_tail_call_of(msg)(label)  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("label" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("label")  #82 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_1  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                label = _coconut_match_set_name_label  #82 (line in Coconut source)

                return label  #82 (line in Coconut source)



        if _coconut_match_check_0 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_label', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




def msg(s: str) -> Label[T.Any]:  #85 (line in Coconut source)
    """
    msg :: Text -> Label s
    -- always the same
    """  #89 (line in Coconut source)
    return Label(lambda _progress, _timing: s)  #90 (line in Coconut source)


#: percentage :: Label s
#: -- " 50%"
if not TYPE_CHECKING: _coconut_lazy_annotate_def(msg)  #85 (line in Coconut source)


percentage: Label[T.Any] = Label(lambda progress, _: (  #95 (line in Coconut source)
    f"{round(_Fraction(100 * progress.progressDone, progress.progressTodo)):>3}%"  #96 (line in Coconut source)
    if progress.progressTodo  #97 (line in Coconut source)
    else "100%"))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)

#: exact :: Label s
#: -- " 5/10"
exact: Label[T.Any] = Label(  #103 (line in Coconut source)
    lambda progress, _: f"{progress.progressDone:>{len(str(progress.progressTodo))}}/{progress.progressTodo}")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


def elapsedTime(showTime: _coconut.typing.Callable[[NominalDiffTime], str]) -> Label[T.Any]:  #108 (line in Coconut source)
    """
    elapsedTime :: (NominalDiffTime -> Text) -> Label s
    -- how long it has taken so far: elapsedTime(renderDuration)
    """  #112 (line in Coconut source)
    return Label(lambda _, timing: showTime(timing.elapsed))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elapsedTime)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def remainingTime(showTime: _coconut.typing.Callable[[NominalDiffTime], str], unknown: str) -> Label[T.Any]:  #116 (line in Coconut source)
    """
    remainingTime :: (NominalDiffTime -> Text) -> Text -> Label s
    -- how long the rest should take, or some text while that can't be told
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_estimated)(unknown, lambda total, elapsed: showTime(total - elapsed))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remainingTime)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def totalTime(showTime: _coconut.typing.Callable[[NominalDiffTime], str], unknown: str) -> Label[T.Any]:  #124 (line in Coconut source)
    """
    totalTime :: (NominalDiffTime -> Text) -> Text -> Label s
    -- how long all of it should take
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_estimated)(unknown, lambda total, _elapsed: showTime(total))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totalTime)  #124 (line in Coconut source)


def _estimated(  #132 (line in Coconut source)
    unknown: str,  #133 (line in Coconut source)
    render: _coconut.typing.Callable[[NominalDiffTime, NominalDiffTime], str]  #134 (line in Coconut source)
    ) -> Label[T.Any]:  #135 (line in Coconut source)
    """From an estimate of all of the time, and how much there has been."""  #136 (line in Coconut source)
    return Label(lambda progress, timing: (  #137 (line in Coconut source)
        render(  #138 (line in Coconut source)
            timing.elapsed * _Fraction(  #139 (line in Coconut source)
                max(progress.progressTodo, 0), progress.progressDone)  #140 (line in Coconut source)
            if progress.progressTodo > 0  #142 (line in Coconut source)
            else timing.elapsed,  #143 (line in Coconut source)
            timing.elapsed)  #144 (line in Coconut source)
        if progress.progressDone > 0 and timing.elapsed > 1  #146 (line in Coconut source)
        else unknown))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimated)  #132 (line in Coconut source)


def renderDuration(time: NominalDiffTime) -> str:  #151 (line in Coconut source)
    """
    renderDuration :: NominalDiffTime -> Text
    -- "42", "05:42", or "08:05:42"
    """  #155 (line in Coconut source)
    _coconut_where_minutes_0, _coconut_where_s_0 = divmod(round(time.seconds()), 60)  #157 (line in Coconut source)
    _coconut_where_h_0, _coconut_where_m_0 = divmod(_coconut_where_minutes_0, 60)  #158 (line in Coconut source)


    return "".join([f"{n:02}:" for n in [_coconut_where_h_0, _coconut_where_m_0] if n]) + f"{_coconut_where_s_0:02}"  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDuration)  #151 (line in Coconut source)


class _coconut_union_ProgressBarWidth(_coconut.union_base):  #161 (line in Coconut source)
    """
    data ProgressBarWidth
        = ConstantWidth Int
        | TerminalWidth Int  -- as wide as the terminal, or this if there isn't one
    """  #166 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ConstantWidth], _coconut.typing.Type[TerminalWidth]], ...]]'  #161 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ProgressBarWidth]]'  #161 (line in Coconut source)
    else:  #161 (line in Coconut source)
        _coconut_union_variants = ('ConstantWidth', 'TerminalWidth')  #161 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ProgressBarWidth = _coconut.class_named(_coconut_py_str('ProgressBarWidth'))(_coconut_union_ProgressBarWidth)  #161 (line in Coconut source)
class ConstantWidth(_coconut_union_ProgressBarWidth, _coconut.NamedTuple("ConstantWidth", [("width", 'int')]), _coconut.union_variant):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('width',)  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        width: int  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #167 (line in Coconut source)
class TerminalWidth(_coconut_union_ProgressBarWidth, _coconut.NamedTuple("TerminalWidth", [("width", 'int')]), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('width',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        width: int  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #168 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    ProgressBarWidth: _coconut.typing.TypeAlias = ConstantWidth | TerminalWidth  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    _coconut_union_ProgressBarWidth.__union_variants__ = (ConstantWidth, TerminalWidth)  #161 (line in Coconut source)
    _coconut_union_ProgressBarWidth.__union__ = _coconut_union_ProgressBarWidth  #161 (line in Coconut source)
    ProgressBarWidth = _coconut_union_ProgressBarWidth  #161 (line in Coconut source)

class _coconut_union_OnComplete(_coconut.union_base):  #171 (line in Coconut source)
    """
    data OnComplete = WriteNewline | Clear
    -- what to do with the bar when everything is done
    """  #175 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[WriteNewline], _coconut.typing.Type[Clear]], ...]]'  #171 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OnComplete]]'  #171 (line in Coconut source)
    else:  #171 (line in Coconut source)
        _coconut_union_variants = ('WriteNewline', 'Clear')  #171 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OnComplete = _coconut.class_named(_coconut_py_str('OnComplete'))(_coconut_union_OnComplete)  #171 (line in Coconut source)
class WriteNewline(_coconut_union_OnComplete, _coconut.collections.namedtuple("WriteNewline", ()), _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ()  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)

class Clear(_coconut_union_OnComplete, _coconut.collections.namedtuple("Clear", ()), _coconut.union_variant):  #177 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ()  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)



if TYPE_CHECKING:  #171 (line in Coconut source)
    OnComplete: _coconut.typing.TypeAlias = WriteNewline | Clear  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    _coconut_union_OnComplete.__union_variants__ = (WriteNewline, Clear)  #171 (line in Coconut source)
    _coconut_union_OnComplete.__union__ = _coconut_union_OnComplete  #171 (line in Coconut source)
    OnComplete = _coconut_union_OnComplete  #171 (line in Coconut source)

def _no_code(_: T.Any) -> str:  #180 (line in Coconut source)
    return ""  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_code)  #180 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #183 (line in Coconut source)
if TYPE_CHECKING:  #183 (line in Coconut source)
    class _coconut_data_fields_Style(_coconut.typing.Tuple['str', 'str', 'str', 'str', 'str', '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]', '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]', 'ProgressBarWidth', 'EscapeCode[_coconut_typevar_S_3]', 'EscapeCode[_coconut_typevar_S_3]', 'EscapeCode[_coconut_typevar_S_3]', 'EscapeCode[_coconut_typevar_S_3]', 'EscapeCode[_coconut_typevar_S_3]', 'EscapeCode[_coconut_typevar_S_3]', 'EscapeCode[_coconut_typevar_S_3]', 'OnComplete'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_3]):  #183 (line in Coconut source)
        __match_args__ = ('styleOpen', 'styleClose', 'styleDone', 'styleCurrent', 'styleTodo', 'stylePrefix', 'stylePostfix', 'styleWidth', 'styleEscapeOpen', 'styleEscapeClose', 'styleEscapeDone', 'styleEscapeCurrent', 'styleEscapeTodo', 'styleEscapePrefix', 'styleEscapePostfix', 'styleOnComplete')  #183 (line in Coconut source)
        def __new__(cls,  #183 (line in Coconut source)
            styleOpen: 'str',  #184 (line in Coconut source)
            styleClose: 'str',  #185 (line in Coconut source)
            styleDone: 'str',  #186 (line in Coconut source)
            styleCurrent: 'str',  #187 (line in Coconut source)
            styleTodo: 'str',  #188 (line in Coconut source)
            stylePrefix: '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]',  #189 (line in Coconut source)
            stylePostfix: '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]',  #190 (line in Coconut source)
            styleWidth: 'ProgressBarWidth',  #191 (line in Coconut source)
            styleEscapeOpen: 'EscapeCode[_coconut_typevar_S_3]',  #192 (line in Coconut source)
            styleEscapeClose: 'EscapeCode[_coconut_typevar_S_3]',  #193 (line in Coconut source)
            styleEscapeDone: 'EscapeCode[_coconut_typevar_S_3]',  #194 (line in Coconut source)
            styleEscapeCurrent: 'EscapeCode[_coconut_typevar_S_3]',  #195 (line in Coconut source)
            styleEscapeTodo: 'EscapeCode[_coconut_typevar_S_3]',  #196 (line in Coconut source)
            styleEscapePrefix: 'EscapeCode[_coconut_typevar_S_3]',  #197 (line in Coconut source)
            styleEscapePostfix: 'EscapeCode[_coconut_typevar_S_3]',  #198 (line in Coconut source)
            styleOnComplete: 'OnComplete'):  #199 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleOpen(self) -> 'str':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleClose(self) -> 'str':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleDone(self) -> 'str':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleCurrent(self) -> 'str':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleTodo(self) -> 'str':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def stylePrefix(self) -> '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def stylePostfix(self) -> '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleWidth(self) -> 'ProgressBarWidth':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleEscapeOpen(self) -> 'EscapeCode[_coconut_typevar_S_3]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleEscapeClose(self) -> 'EscapeCode[_coconut_typevar_S_3]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleEscapeDone(self) -> 'EscapeCode[_coconut_typevar_S_3]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleEscapeCurrent(self) -> 'EscapeCode[_coconut_typevar_S_3]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleEscapeTodo(self) -> 'EscapeCode[_coconut_typevar_S_3]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleEscapePrefix(self) -> 'EscapeCode[_coconut_typevar_S_3]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleEscapePostfix(self) -> 'EscapeCode[_coconut_typevar_S_3]':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
        @_coconut.property  #183 (line in Coconut source)
        def styleOnComplete(self) -> 'OnComplete':  #183 (line in Coconut source)
            raise _coconut.NotImplementedError()  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    class _coconut_data_fields_Style(_coconut.NamedTuple("Style", [("styleOpen", 'str'), ("styleClose", 'str'), ("styleDone", 'str'), ("styleCurrent", 'str'), ("styleTodo", 'str'), ("stylePrefix", '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]'), ("stylePostfix", '_coconut.typing.Union[Label[_coconut_typevar_S_3], str]'), ("styleWidth", 'ProgressBarWidth'), ("styleEscapeOpen", 'EscapeCode[_coconut_typevar_S_3]'), ("styleEscapeClose", 'EscapeCode[_coconut_typevar_S_3]'), ("styleEscapeDone", 'EscapeCode[_coconut_typevar_S_3]'), ("styleEscapeCurrent", 'EscapeCode[_coconut_typevar_S_3]'), ("styleEscapeTodo", 'EscapeCode[_coconut_typevar_S_3]'), ("styleEscapePrefix", 'EscapeCode[_coconut_typevar_S_3]'), ("styleEscapePostfix", 'EscapeCode[_coconut_typevar_S_3]'), ("styleOnComplete", 'OnComplete')]), _coconut.typing.Generic[_coconut_typevar_S_3]):  #183 (line in Coconut source)
        __slots__ = ()  #183 (line in Coconut source)
class Style(_coconut_data_fields_Style[_coconut_typevar_S_3], _coconut.typing.Generic[_coconut_typevar_S_3]):  #183 (line in Coconut source)
    """
    data Style s = Style
        { styleOpen, styleClose :: Text  -- around the bar
        , styleDone, styleCurrent, styleTodo :: Char  -- what it's made of
        , stylePrefix, stylePostfix :: Label s  -- before and after it
        , styleWidth :: ProgressBarWidth  -- of all of it, with the labels
        , styleEscapeOpen, styleEscapeClose, styleEscapeDone, styleEscapeCurrent,
          styleEscapeTodo, styleEscapePrefix, styleEscapePostfix :: EscapeCode s
          -- what to write before each of those, to change colors
        , styleOnComplete :: OnComplete
        }
    -- every field has a default
    """  #213 (line in Coconut source)


    #: defStyle :: Style s
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('styleOpen', 'styleClose', 'styleDone', 'styleCurrent', 'styleTodo', 'stylePrefix', 'stylePostfix', 'styleWidth', 'styleEscapeOpen', 'styleEscapeClose', 'styleEscapeDone', 'styleEscapeCurrent', 'styleEscapeTodo', 'styleEscapePrefix', 'styleEscapePostfix', 'styleOnComplete')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        styleOpen: str  #183 (line in Coconut source)
        styleClose: str  #183 (line in Coconut source)
        styleDone: str  #183 (line in Coconut source)
        styleCurrent: str  #183 (line in Coconut source)
        styleTodo: str  #183 (line in Coconut source)
        stylePrefix: _coconut.typing.Union[Label[_coconut_typevar_S_3], str]  #183 (line in Coconut source)
        stylePostfix: _coconut.typing.Union[Label[_coconut_typevar_S_3], str]  #183 (line in Coconut source)
        styleWidth: ProgressBarWidth  #183 (line in Coconut source)
        styleEscapeOpen: EscapeCode[_coconut_typevar_S_3]  #183 (line in Coconut source)
        styleEscapeClose: EscapeCode[_coconut_typevar_S_3]  #183 (line in Coconut source)
        styleEscapeDone: EscapeCode[_coconut_typevar_S_3]  #183 (line in Coconut source)
        styleEscapeCurrent: EscapeCode[_coconut_typevar_S_3]  #183 (line in Coconut source)
        styleEscapeTodo: EscapeCode[_coconut_typevar_S_3]  #183 (line in Coconut source)
        styleEscapePrefix: EscapeCode[_coconut_typevar_S_3]  #183 (line in Coconut source)
        styleEscapePostfix: EscapeCode[_coconut_typevar_S_3]  #183 (line in Coconut source)
        styleOnComplete: OnComplete  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (styleOpen, styleClose, styleDone, styleCurrent, styleTodo, stylePrefix, stylePostfix, styleWidth, styleEscapeOpen, styleEscapeClose, styleEscapeDone, styleEscapeCurrent, styleEscapeTodo, styleEscapePrefix, styleEscapePostfix, styleOnComplete,) = _coconut.data_field_getters(16)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    def __new__(cls,  #183 (line in Coconut source)
        styleOpen: str="[",  #184 (line in Coconut source)
        styleClose: str="]",  #185 (line in Coconut source)
        styleDone: str="=",  #186 (line in Coconut source)
        styleCurrent: str=">",  #187 (line in Coconut source)
        styleTodo: str=".",  #188 (line in Coconut source)
        stylePrefix: _coconut.typing.Union[Label[_coconut_typevar_S_3], str]="",  #189 (line in Coconut source)
        stylePostfix: _coconut.typing.Union[Label[_coconut_typevar_S_3], str]=percentage,  #190 (line in Coconut source)
        styleWidth: ProgressBarWidth=TerminalWidth(50),  #191 (line in Coconut source)
        styleEscapeOpen: EscapeCode[_coconut_typevar_S_3]=_no_code,  #192 (line in Coconut source)
        styleEscapeClose: EscapeCode[_coconut_typevar_S_3]=_no_code,  #193 (line in Coconut source)
        styleEscapeDone: EscapeCode[_coconut_typevar_S_3]=_no_code,  #194 (line in Coconut source)
        styleEscapeCurrent: EscapeCode[_coconut_typevar_S_3]=_no_code,  #195 (line in Coconut source)
        styleEscapeTodo: EscapeCode[_coconut_typevar_S_3]=_no_code,  #196 (line in Coconut source)
        styleEscapePrefix: EscapeCode[_coconut_typevar_S_3]=_no_code,  #197 (line in Coconut source)
        styleEscapePostfix: EscapeCode[_coconut_typevar_S_3]=_no_code,  #198 (line in Coconut source)
        styleOnComplete: OnComplete=WriteNewline()):  #199 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (styleOpen, styleClose, styleDone, styleCurrent, styleTodo, stylePrefix, stylePostfix, styleWidth, styleEscapeOpen, styleEscapeClose, styleEscapeDone, styleEscapeCurrent, styleEscapeTodo, styleEscapePrefix, styleEscapePostfix, styleOnComplete))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15]}  #183 (line in Coconut source)
        _field_defaults = {"styleOpen": __new__.__defaults__[0], "styleClose": __new__.__defaults__[1], "styleDone": __new__.__defaults__[2], "styleCurrent": __new__.__defaults__[3], "styleTodo": __new__.__defaults__[4], "stylePrefix": __new__.__defaults__[5], "stylePostfix": __new__.__defaults__[6], "styleWidth": __new__.__defaults__[7], "styleEscapeOpen": __new__.__defaults__[8], "styleEscapeClose": __new__.__defaults__[9], "styleEscapeDone": __new__.__defaults__[10], "styleEscapeCurrent": __new__.__defaults__[11], "styleEscapeTodo": __new__.__defaults__[12], "styleEscapePrefix": __new__.__defaults__[13], "styleEscapePostfix": __new__.__defaults__[14], "styleOnComplete": __new__.__defaults__[15]}  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('styleOpen', 'styleClose', 'styleDone', 'styleCurrent', 'styleTodo', 'stylePrefix', 'stylePostfix', 'styleWidth', 'styleEscapeOpen', 'styleEscapeClose', 'styleEscapeDone', 'styleEscapeCurrent', 'styleEscapeTodo', 'styleEscapePrefix', 'styleEscapePostfix', 'styleOnComplete'))  #183 (line in Coconut source)

defStyle: Style[T.Any] = Style()  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #220 (line in Coconut source)

def renderProgressBar(style: Style[_coconut_typevar_S_4], progress: Progress[_coconut_typevar_S_4], timing: Timing) -> str:  #220 (line in Coconut source)
    """
    renderProgressBar :: Style s -> Progress s -> Timing -> Text
    """  #223 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def _coconut_where_label_0(which: _coconut.typing.Union[Label[_coconut_typevar_S_4], str]) -> str:  #240 (line in Coconut source)
        return _coconut_tail_call_of(_as_label(which).runLabel)(progress, timing)  #241 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_label_0, None, lambda: {"_coconut": lambda: _coconut, "Label": lambda: Label, "_coconut_typevar_S_4": lambda: _coconut_typevar_S_4, "str": lambda: str})  #240 (line in Coconut source)


    _coconut_where_prefix_0 = ((lambda s: s + " " if s else ""))(_coconut_where_label_0(style.stylePrefix))  #243 (line in Coconut source)
    _coconut_where_postfix_0 = ((lambda s: " " + s if s else ""))(_coconut_where_label_0(style.stylePostfix))  #244 (line in Coconut source)
    _coconut_where_around_0 = len(style.styleOpen + style.styleClose + _coconut_where_prefix_0 + _coconut_where_postfix_0)  #245 (line in Coconut source)
    _coconut_where_room_0 = max(0, style.styleWidth.width - _coconut_where_around_0)  #246 (line in Coconut source)
    _coconut_where_todo_0 = progress.progressTodo  #247 (line in Coconut source)
    _coconut_where_done_0 = min(_coconut_where_room_0, _coconut_where_room_0 * progress.progressDone // _coconut_where_todo_0) if _coconut_where_todo_0 else 0  #248 (line in Coconut source)
    _coconut_where_current_0 = 1 if 0 < _coconut_where_done_0 < _coconut_where_room_0 else 0  #249 (line in Coconut source)


    return "".join([  #224 (line in Coconut source)
        style.styleEscapePrefix(progress),  #225 (line in Coconut source)
        _coconut_where_prefix_0,  #226 (line in Coconut source)
        style.styleEscapeOpen(progress),  #227 (line in Coconut source)
        style.styleOpen,  #228 (line in Coconut source)
        style.styleEscapeDone(progress),  #229 (line in Coconut source)
        style.styleDone * _coconut_where_done_0,  #230 (line in Coconut source)
        style.styleEscapeCurrent(progress),  #231 (line in Coconut source)
        style.styleCurrent * _coconut_where_current_0,  #232 (line in Coconut source)
        style.styleEscapeTodo(progress),  #233 (line in Coconut source)
        style.styleTodo * (_coconut_where_room_0 - _coconut_where_done_0 - _coconut_where_current_0),  #234 (line in Coconut source)
        style.styleEscapeClose(progress),  #235 (line in Coconut source)
        style.styleClose,  #236 (line in Coconut source)
        style.styleEscapePostfix(progress), _coconut_where_postfix_0])  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderProgressBar)  #220 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #252 (line in Coconut source)
if TYPE_CHECKING:  #252 (line in Coconut source)
    class _coconut_data_fields__State(_coconut.typing.Tuple['Progress[_coconut_typevar_S_5]', 'UTCTime'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_5]):  #252 (line in Coconut source)
        __match_args__ = ('stProgress', 'stRenderTime')  #252 (line in Coconut source)
        def __new__(cls, stProgress: 'Progress[_coconut_typevar_S_5]', stRenderTime: 'UTCTime'):  #252 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #252 (line in Coconut source)
        @_coconut.property  #252 (line in Coconut source)
        def stProgress(self) -> 'Progress[_coconut_typevar_S_5]':  #252 (line in Coconut source)
            raise _coconut.NotImplementedError()  #252 (line in Coconut source)
        @_coconut.property  #252 (line in Coconut source)
        def stRenderTime(self) -> 'UTCTime':  #252 (line in Coconut source)
            raise _coconut.NotImplementedError()  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    class _coconut_data_fields__State(_coconut.NamedTuple("_State", [("stProgress", 'Progress[_coconut_typevar_S_5]'), ("stRenderTime", 'UTCTime')]), _coconut.typing.Generic[_coconut_typevar_S_5]):  #252 (line in Coconut source)
        __slots__ = ()  #252 (line in Coconut source)
class _State(_coconut_data_fields__State[_coconut_typevar_S_5], _coconut.typing.Generic[_coconut_typevar_S_5]):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('stProgress', 'stRenderTime')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        stProgress: Progress[_coconut_typevar_S_5]  #252 (line in Coconut source)
        stRenderTime: UTCTime  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stProgress, stRenderTime,) = _coconut.data_field_getters(2)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stProgress', 'stRenderTime'))  #252 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #255 (line in Coconut source)
if TYPE_CHECKING:  #255 (line in Coconut source)
    class _coconut_data_fields_ProgressBar(_coconut.typing.Tuple['Style[_coconut_typevar_S_6]', 'MVar[_State[_coconut_typevar_S_6]]', 'float', 'UTCTime', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_6]):  #255 (line in Coconut source)
        __match_args__ = ('pbStyle', 'pbState', 'pbRefreshDelay', 'pbStartTime', 'pbHandle')  #255 (line in Coconut source)
        def __new__(cls,  #255 (line in Coconut source)
            pbStyle: 'Style[_coconut_typevar_S_6]',  #256 (line in Coconut source)
            pbState: 'MVar[_State[_coconut_typevar_S_6]]',  #257 (line in Coconut source)
            pbRefreshDelay: 'float',  #258 (line in Coconut source)
            pbStartTime: 'UTCTime',  #259 (line in Coconut source)
            pbHandle: 'T.Any'):  #260 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #255 (line in Coconut source)
        @_coconut.property  #255 (line in Coconut source)
        def pbStyle(self) -> 'Style[_coconut_typevar_S_6]':  #255 (line in Coconut source)
            raise _coconut.NotImplementedError()  #255 (line in Coconut source)
        @_coconut.property  #255 (line in Coconut source)
        def pbState(self) -> 'MVar[_State[_coconut_typevar_S_6]]':  #255 (line in Coconut source)
            raise _coconut.NotImplementedError()  #255 (line in Coconut source)
        @_coconut.property  #255 (line in Coconut source)
        def pbRefreshDelay(self) -> 'float':  #255 (line in Coconut source)
            raise _coconut.NotImplementedError()  #255 (line in Coconut source)
        @_coconut.property  #255 (line in Coconut source)
        def pbStartTime(self) -> 'UTCTime':  #255 (line in Coconut source)
            raise _coconut.NotImplementedError()  #255 (line in Coconut source)
        @_coconut.property  #255 (line in Coconut source)
        def pbHandle(self) -> 'T.Any':  #255 (line in Coconut source)
            raise _coconut.NotImplementedError()  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    class _coconut_data_fields_ProgressBar(_coconut.NamedTuple("ProgressBar", [("pbStyle", 'Style[_coconut_typevar_S_6]'), ("pbState", 'MVar[_State[_coconut_typevar_S_6]]'), ("pbRefreshDelay", 'float'), ("pbStartTime", 'UTCTime'), ("pbHandle", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_S_6]):  #255 (line in Coconut source)
        __slots__ = ()  #255 (line in Coconut source)
class ProgressBar(_coconut_data_fields_ProgressBar[_coconut_typevar_S_6], _coconut.typing.Generic[_coconut_typevar_S_6]):  #255 (line in Coconut source)
    """
    data ProgressBar s
    -- one that's on the screen, which any thread can update
    """  #265 (line in Coconut source)


    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('pbStyle', 'pbState', 'pbRefreshDelay', 'pbStartTime', 'pbHandle')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        pbStyle: Style[_coconut_typevar_S_6]  #255 (line in Coconut source)
        pbState: MVar[_State[_coconut_typevar_S_6]]  #255 (line in Coconut source)
        pbRefreshDelay: float  #255 (line in Coconut source)
        pbStartTime: UTCTime  #255 (line in Coconut source)
        pbHandle: T.Any  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pbStyle, pbState, pbRefreshDelay, pbStartTime, pbHandle,) = _coconut.data_field_getters(5)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pbStyle', 'pbState', 'pbRefreshDelay', 'pbStartTime', 'pbHandle'))  #255 (line in Coconut source)

_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def newProgressBar(  #268 (line in Coconut source)
    style: Style[_coconut_typevar_S_7],  #269 (line in Coconut source)
    maxRefreshRate: float,  #270 (line in Coconut source)
    start: Progress[_coconut_typevar_S_7]  #271 (line in Coconut source)
    ) -> IO[ProgressBar[_coconut_typevar_S_7]]:  #272 (line in Coconut source)
    """
    newProgressBar :: Style s -> Double -> Progress s -> IO (ProgressBar s)
    -- on stderr, drawn at most so many times a second
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(hNewProgressBar)(stderr, style, maxRefreshRate, start)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newProgressBar)  #268 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #281 (line in Coconut source)

@do  #280 (line in Coconut source)
@_coconut_lazy_annotated  #281 (line in Coconut source)
async def hNewProgressBar(  #281 (line in Coconut source)
    handle: T.Any,  #282 (line in Coconut source)
    style: Style[_coconut_typevar_S_8],  #283 (line in Coconut source)
    maxRefreshRate: float,  #284 (line in Coconut source)
    start: Progress[_coconut_typevar_S_8]  #285 (line in Coconut source)
    ) -> IO[ProgressBar[_coconut_typevar_S_8]]:  #286 (line in Coconut source)
    """
    hNewProgressBar :: Handle -> Style s -> Double -> Progress s -> IO (ProgressBar s)
    """  #289 (line in Coconut source)
    size = await hGetTerminalSize(handle)  #290 (line in Coconut source)
    fitted = _fitted(style, size)  #291 (line in Coconut source)
    now = await getCurrentTime  #292 (line in Coconut source)
    await _draw(handle, fitted, start, Timing(now, now))  #293 (line in Coconut source)
    state = await newMVar(_State(start, now))  #294 (line in Coconut source)
    return IO.__pure__(ProgressBar(fitted, state, 1 / maxRefreshRate, now, handle))  #295 (line in Coconut source)



_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def _fitted(style: Style[_coconut_typevar_S_9], size: Maybe[(_coconut.typing.Tuple[int, int])]) -> Style[_coconut_typevar_S_9]:  #298 (line in Coconut source)
    """A style as wide as a terminal, if it's to be that wide and there is one."""  #299 (line in Coconut source)
    if TYPE_CHECKING:  #300 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(style._replace(styleWidth=TerminalWidth(columns))) for [_coconut_wildcard, columns] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #303 (line in Coconut source)
    else:  #300 (line in Coconut source)
        @_coconut_tco  #300 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #300 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
            if TYPE_CHECKING:  #300 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut.unmatched  #300 (line in Coconut source)
                columns = _coconut.unmatched  #303 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #303 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #300 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, columns))', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #300 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #300 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, columns))', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)
            _coconut_match_set_name_columns = _coconut_match_temp_2[1]  #300 (line in Coconut source)
            if _coconut_match_kwargs:  #300 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, columns))', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)
            columns = _coconut_match_set_name_columns  #300 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #300 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, columns))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)
            return _coconut_tail_call_of(style._replace)(styleWidth=TerminalWidth(columns))  #303 (line in Coconut source)

    if (_coconut.isinstance)(style.styleWidth, TerminalWidth):  #306 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #301 (line in Coconut source)
                style,  #302 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(style._replace(styleWidth=TerminalWidth(columns))) for [_coconut_wildcard, columns] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #303 (line in Coconut source)
                size)  #304 (line in Coconut source)
    return style  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fitted)  #298 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def updateProgress(  #311 (line in Coconut source)
    bar: ProgressBar[_coconut_typevar_S_10],  #312 (line in Coconut source)
    func: _coconut.typing.Callable[[Progress[_coconut_typevar_S_10]], Progress[_coconut_typevar_S_10]]  #313 (line in Coconut source)
    ) -> IO[Unit]:  #314 (line in Coconut source)
    """
    updateProgress :: ProgressBar s -> (Progress s -> Progress s) -> IO ()
    -- it's only drawn if it hasn't been for long enough, or if it's all done
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(getCurrentTime.__bind__)(lambda now: modifyMVar_(bar.pbState, _coconut_partial(_updated, bar, func, now)))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateProgress)  #311 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def _updated(  #322 (line in Coconut source)
    bar: ProgressBar[_coconut_typevar_S_11],  #323 (line in Coconut source)
    func: _coconut.typing.Callable[[Progress[_coconut_typevar_S_11]], Progress[_coconut_typevar_S_11]],  #324 (line in Coconut source)
    now: UTCTime,  #325 (line in Coconut source)
    state: _State[_coconut_typevar_S_11]  #326 (line in Coconut source)
    ) -> IO[_State[_coconut_typevar_S_11]]:  #327 (line in Coconut source)
    _coconut_where_progress_0 = func(state.stProgress)  #331 (line in Coconut source)
    _coconut_where_due_0 = (  #332 (line in Coconut source)
        _coconut_where_progress_0.finished  #333 (line in Coconut source)
        or diffUTCTime(now, state.stRenderTime) > bar.pbRefreshDelay)  #334 (line in Coconut source)


    return _coconut_tail_call_of((bind))(  #329 (line in Coconut source)
        when(_coconut_where_due_0, _draw(bar.pbHandle, bar.pbStyle, _coconut_where_progress_0, Timing(bar.pbStartTime, now))),  #328 (line in Coconut source)
        (lambda _: IO.__pure__(_State(_coconut_where_progress_0, now if _coconut_where_due_0 else state.stRenderTime))))  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #322 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def incProgress(bar: ProgressBar[T.Any], n: int) -> IO[Unit]:  #338 (line in Coconut source)
    """
    incProgress :: ProgressBar s -> Int -> IO ()
    -- when n more are done
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(updateProgress)(bar, lambda progress: progress._replace(  #343 (line in Coconut source)
        progressDone=progress.progressDone + n))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incProgress)  #338 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def _draw(  #348 (line in Coconut source)
    handle: T.Any,  #349 (line in Coconut source)
    style: Style[_coconut_typevar_S_12],  #350 (line in Coconut source)
    progress: Progress[_coconut_typevar_S_12],  #351 (line in Coconut source)
    timing: Timing  #352 (line in Coconut source)
    ) -> IO[Unit]:  #353 (line in Coconut source)
    """Draws a bar, and goes back to the start of its line, or leaves it."""  #354 (line in Coconut source)
    _coconut_where_bar_0 = renderProgressBar(style, progress, timing)  #356 (line in Coconut source)
    _coconut_where_after_0 = (  #357 (line in Coconut source)
        "\r" if not progress.finished  #358 (line in Coconut source)
        else "\n" if (_coconut.isinstance)(style.styleOnComplete, WriteNewline)  #359 (line in Coconut source)
        else "\r\x1b[K")  #360 (line in Coconut source)


    return _coconut_tail_call_of(hPutStr(handle, _coconut_where_bar_0 + _coconut_where_after_0).__bind__)(lambda _: hFlush(handle))  #355 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw)  #348 (line in Coconut source)


__all__ = [  #364 (line in Coconut source)
    "ProgressBar",  #365 (line in Coconut source)
    "newProgressBar",  #366 (line in Coconut source)
    "hNewProgressBar",  #367 (line in Coconut source)
    "renderProgressBar",  #368 (line in Coconut source)
    "updateProgress",  #369 (line in Coconut source)
    "incProgress",  #370 (line in Coconut source)
    "Style",  #371 (line in Coconut source)
    "EscapeCode",  #372 (line in Coconut source)
    "OnComplete",  #373 (line in Coconut source)
    "WriteNewline",  #374 (line in Coconut source)
    "Clear",  #375 (line in Coconut source)
    "defStyle",  #376 (line in Coconut source)
    "ProgressBarWidth",  #377 (line in Coconut source)
    "ConstantWidth",  #378 (line in Coconut source)
    "TerminalWidth",  #379 (line in Coconut source)
    "Progress",  #380 (line in Coconut source)
    "Label",  #381 (line in Coconut source)
    "Timing",  #382 (line in Coconut source)
    "msg",  #383 (line in Coconut source)
    "percentage", "exact", "elapsedTime", "remainingTime", "totalTime", "renderDuration"]  #384 (line in Coconut source)
