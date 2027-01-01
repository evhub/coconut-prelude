#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9300c8a1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/Widgets.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.Widgets (the threepenny-gui package): inputs that show a
behavior, and say what a user wants it to be.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Attributes import selection  #11 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import children  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import mkWriteAttr  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import _coconut_op_U2b_U3e  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import sink  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import value  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import WriteAttr  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Elements import input as _input  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Elements import option  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Elements import select  #15 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Events import blur  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Events import focus  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Events import selectionChange  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Events import valueChange  #16 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import askWindow  #22 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #22 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import liftIOLater  #22 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import runUI  #22 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import UI  #22 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Window  #22 (line in Coconut source)
from prelude.Reactive.Threepenny import Behavior  #25 (line in Coconut source)
from prelude.Reactive.Threepenny import facts  #25 (line in Coconut source)
from prelude.Reactive.Threepenny import onChange  #25 (line in Coconut source)
from prelude.Reactive.Threepenny import rumors  #25 (line in Coconut source)
from prelude.Reactive.Threepenny import stepper  #25 (line in Coconut source)
from prelude.Reactive.Threepenny import Tidings  #25 (line in Coconut source)
from prelude.Reactive.Threepenny import tidings  #25 (line in Coconut source)
from prelude.Reactive.Threepenny import unionWith  #25 (line in Coconut source)


class TextEntry(_coconut.NamedTuple("TextEntry", [("elementTE", 'Element'), ("userTE", 'Tidings[str]')])):  #37 (line in Coconut source)
    """
    data TextEntry
    -- an input with one line of text
    """  #41 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('elementTE', 'userTE')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        elementTE: Element  #37 (line in Coconut source)
        userTE: Tidings[str]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementTE, userTE,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    def __element__(self) -> Element:  #42 (line in Coconut source)
        return self.elementTE  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementTE', 'userTE'))  #42 (line in Coconut source)

def userText(entry: TextEntry) -> Tidings[str]:  #45 (line in Coconut source)
    """
    userText :: TextEntry -> Tidings String
    -- its text, and an event for when a user changes that
    """  #49 (line in Coconut source)
    return entry.userTE  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(userText)  #45 (line in Coconut source)


@do  #53 (line in Coconut source)
@_coconut_lazy_annotated  #54 (line in Coconut source)
async def entry(text: Behavior[str]) -> UI[TextEntry]:  #54 (line in Coconut source)
    """
    entry :: Behavior String -> UI TextEntry
    -- an input that shows a behavior, except for while someone is typing in it
    """  #58 (line in Coconut source)
    el = await _input  #59 (line in Coconut source)
    is_editing = await stepper(False, unionWith(  #60 (line in Coconut source)
        (lambda _, now: now),  #61 (line in Coconut source)
        focus(el).__fmap__(const(True)),  #62 (line in Coconut source)
        blur(el).__fmap__(const(False))))  #63 (line in Coconut source)
    window = await askWindow  #65 (line in Coconut source)
    await liftIOLater(IO(text.changes.sources).__bind__(lambda _: onChange(  #66 (line in Coconut source)
        text, lambda s: _show_unless(window, el, s, is_editing.value()))))  #67 (line in Coconut source)
    return UI.__pure__(TextEntry(el, tidings(text, valueChange(el))))  #69 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def _show_unless(window: Window, el: Element, s: str, is_editing: bool) -> IO[T.Any]:  #72 (line in Coconut source)

        if _coconut.isinstance(is_editing, _coconut.bool) and is_editing is True:  #74 (line in Coconut source)
            return IO.__pure__(())  #74 (line in Coconut source)
        return runUI(window, value.set_(s, el))  #75 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('4 window, el, s, is_editing', {"window": 'Window', "el": 'Element', "s": 'str', "is_editing": 'bool', "return": 'IO[T.Any]'})  #72 (line in Coconut source)
    def _show_unless(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 4:  #74 (line in Coconut source)
                if _coconut_match_args[3] is True:  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("window" not in _coconut_match_kwargs) and ("el" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_set_name_el = _coconut_match_args[1]  #75 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[2]  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                window = _coconut_match_set_name_window  #75 (line in Coconut source)
                el = _coconut_match_set_name_el  #75 (line in Coconut source)
                s = _coconut_match_set_name_s  #75 (line in Coconut source)

                return _coconut_tail_call_of(runUI)(window, value.set_(s, el))  #75 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_unless', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_ListBox(_coconut.typing.Tuple['Element', 'Tidings[Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
        __match_args__ = ('elementLB', 'selectionLB')  #78 (line in Coconut source)
        def __new__(cls, elementLB: 'Element', selectionLB: 'Tidings[Maybe[_coconut_typevar_A_0]]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def elementLB(self) -> 'Element':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def selectionLB(self) -> 'Tidings[Maybe[_coconut_typevar_A_0]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_ListBox(_coconut.NamedTuple("ListBox", [("elementLB", 'Element'), ("selectionLB", 'Tidings[Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class ListBox(_coconut_data_fields_ListBox[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
    """
    data ListBox a
    -- a list of things, one of which can be selected
    """  #82 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('elementLB', 'selectionLB')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        elementLB: Element  #78 (line in Coconut source)
        selectionLB: Tidings[Maybe[_coconut_typevar_A_0]]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementLB, selectionLB,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

    def __element__(self) -> Element:  #83 (line in Coconut source)
        return self.elementLB  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementLB', 'selectionLB'))  #83 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)

def userSelection(box: ListBox[_coconut_typevar_A_1]) -> Tidings[Maybe[_coconut_typevar_A_1]]:  #86 (line in Coconut source)
    """
    userSelection :: ListBox a -> Tidings (Maybe a)
    -- what's selected, and an event for when a user selects something else
    """  #90 (line in Coconut source)
    return box.selectionLB  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(userSelection)  #86 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)

@do  #94 (line in Coconut source)
@_coconut_lazy_annotated  #95 (line in Coconut source)
async def listBox(  #95 (line in Coconut source)
    items: Behavior[_coconut.typing.Sequence[_coconut_typevar_A_2]],  #96 (line in Coconut source)
    selected: Behavior[Maybe[_coconut_typevar_A_2]],  #97 (line in Coconut source)
    display: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_2], UI[Element]]]  #98 (line in Coconut source)
    ) -> UI[ListBox[_coconut_typevar_A_2]]:  #99 (line in Coconut source)
    """
    listBox :: Ord a => Behavior [a] -> Behavior (Maybe a) -> Behavior (a -> UI Element) -> UI (ListBox a)
    -- given what's in the list, which of that is selected, and how to show each
    """  #103 (line in Coconut source)
    box = await select  #104 (line in Coconut source)
    await sink(  #105 (line in Coconut source)
        _options,  #106 (line in Coconut source)
        items.__fmap__(lambda xs: lambda show_all: [show_all(x) for x in xs]).__ap__(display),  #107 (line in Coconut source)
        box)  #108 (line in Coconut source)
    await sink(selection, items.__fmap__(_index_of).__ap__(selected), box)  #110 (line in Coconut source)
    chosen = selectionChange(box).__fmap__(lambda found: _item_at(items.value(), found))  #111 (line in Coconut source)
    return UI.__pure__(ListBox(box, tidings(selected, chosen)))  #112 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #115 (line in Coconut source)

def _index_of(items: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Callable[[Maybe[_coconut_typevar_A_3]], Maybe[int]]:  #115 (line in Coconut source)
    """Where something is in a list."""  #116 (line in Coconut source)
    return lambda found: found.__bind__(lambda x: Just(list(items).index(x)) if x in items else nothing)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_of)  #115 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _item_at(items: _coconut.typing.Sequence[_coconut_typevar_A_4], index: Maybe[int]) -> Maybe[_coconut_typevar_A_4]:  #120 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut.isinstance(index, Just):  #122 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Just)(index))[0]  #122 (line in Coconut source)
            if 0 <= n < len(items):  #122 (line in Coconut source)
                return Just(items[n])  #122 (line in Coconut source)
        return nothing  #123 (line in Coconut source)


else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('2 items, index', {"index": 'Maybe[int]'})  #120 (line in Coconut source)
    def _item_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("items" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #122 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #122 (line in Coconut source)
                        _coconut_match_check_1 = None  #122 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                items = _coconut_match_set_name_items  #122 (line in Coconut source)
                n = _coconut_match_set_name_n  #122 (line in Coconut source)
                if 0 <= n < len(items):  #122 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(items[n])  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_1 = False  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            if _coconut_match_args_len == 2:  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)

                return nothing  #123 (line in Coconut source)



        if not _coconut_match_check_1:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item_at[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #120 (line in Coconut source)




_options: WriteAttr[Element, _coconut.typing.Sequence[UI[Element]]] = mkWriteAttr(lambda shown, el: (  #126 (line in Coconut source)
    children.set_([], el)  #127 (line in Coconut source)
    .__bind__(lambda _: (_coconut_op_U2b_U3e)(el, [(_coconut_op_U2b_U3e)(option, [x,]) for x in shown]))  #128 (line in Coconut source)
    .__fmap__(const(()))))  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "Tidings",  #134 (line in Coconut source)
    "rumors",  #135 (line in Coconut source)
    "facts",  #136 (line in Coconut source)
    "tidings",  #137 (line in Coconut source)
    "TextEntry",  #138 (line in Coconut source)
    "entry",  #139 (line in Coconut source)
    "userText",  #140 (line in Coconut source)
    "ListBox",  #141 (line in Coconut source)
    "listBox",  #142 (line in Coconut source)
    "userSelection"]  #143 (line in Coconut source)
