#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x76d9c7de

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.Core (the threepenny-gui package): what every user
interface needs: windows, elements, their attributes, and events. See
Graphics.UI.Threepenny.

Haskell's operators all start with a # there, which starts a comment here:

    x # f       is  x |> f
    x #+ ys     is  x +> ys
    x #. "c"    is  x |. "c"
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

import prelude.Foreign.JavaScript as _JS  #15 (line in Coconut source)
from prelude.base.classes import bot  #16 (line in Coconut source)
from prelude.base.classes import liftIO  #16 (line in Coconut source)
from prelude.base.classes import Polymorphic  #16 (line in Coconut source)
from prelude.base.foldable import mapM  #17 (line in Coconut source)
from prelude.base.foldable import mapM_  #17 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #21 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #22 (line in Coconut source)
from prelude.Control.Monad.IO.Class import MonadIO  #23 (line in Coconut source)
from prelude.Foreign.JavaScript import BufferRun  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import CallBufferMode  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import Config  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import ConfigSSL  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import defaultConfig  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import ffi  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import FlushOften  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import FlushPeriodically  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import JavaScriptException  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import JSFunction  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import JSObject  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import NoBuffering  #24 (line in Coconut source)
from prelude.Foreign.JavaScript import WindowClosed  #24 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import appendChild  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import askWindow  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import callFunction  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import clearChildren  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import debug  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import delete  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import disconnect  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import domEvent  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import EventData  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import ffiExport  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import flushCallBuffer  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import fromJSObject  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import getWindow  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import guiApplication  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import liftIOLater  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import liftJSWindow  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import liftUI  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import loadDirectory  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import loadFile  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import mkElement  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import mkElementNamespace  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import runFunction  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import runUI  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import setCallBufferMode  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import startGUI  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import timestamp  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import UI  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import unsafeFromJSON  #39 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Window  #39 (line in Coconut source)
import prelude.Reactive.Threepenny as _Reactive  #71 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Reactive.Threepenny")  # NOQA (re-exported)  #72 (line in Coconut source)
from prelude.Reactive.Threepenny import *  # NOQA (re-exported)  #72 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #72 (line in Coconut source)
from prelude.Reactive.Threepenny import Behavior  #73 (line in Coconut source)
from prelude.Reactive.Threepenny import Event  #73 (line in Coconut source)
from prelude.Reactive.Threepenny import onChange  #73 (line in Coconut source)
from prelude.Reactive.Threepenny import _coconut_op_U3c_U40  #73 (line in Coconut source)
from prelude.Reactive.Threepenny import _coconut_op_U3c_U40_U3e  #73 (line in Coconut source)
from prelude.Reactive.Threepenny import register  #73 (line in Coconut source)
from prelude.typevars import TypeForm  #76 (line in Coconut source)



# Widgets:


class Widget(T.Protocol):  #85 (line in Coconut source)
    """
    class Widget w where
        getElement :: w -> Element
    -- things that have an element, given by their __element__ method
    """  #90 (line in Coconut source)

    def __element__(self) -> Element:  #92 (line in Coconut source)
        return bot  #92 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #92 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def getElement(w: T.Any) -> Element:  #95 (line in Coconut source)
    """
    getElement :: Widget w => w -> Element
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(method(w, "__element__"))()  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getElement)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def element(w: T.Any) -> UI[Element]:  #102 (line in Coconut source)
    """
    element :: (MonadIO m, Widget w) => w -> m Element
    -- an element that there is already, for functions that take an action that
    --  makes one. (Those take the element itself too, here.)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(UI.__pure__)(getElement(w))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #102 (line in Coconut source)


_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def widget(w: _coconut_typevar_W_0) -> UI[_coconut_typevar_W_0]:  #111 (line in Coconut source)
    """
    widget :: Widget w => w -> UI w
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(UI.__pure__)(w)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widget)  #111 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def _made(x: T.Any) -> UI[T.Any]:  #118 (line in Coconut source)
        """An action that makes an element, from that, or from an element or a widget."""  #118 (line in Coconut source)

        _coconut_case_x_0 = x  #121 (line in Coconut source)
        if (isinstance)(_coconut_case_x_0, (UI, Polymorphic)):  #121 (line in Coconut source)
            return UI.resolve(_coconut_case_x_0)  #121 (line in Coconut source)
        return UI.__pure__(x)  #122 (line in Coconut source)


# Attributes:


else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'UI[T.Any]'})  #118 (line in Coconut source)
    def _made(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """An action that makes an element, from that, or from an element or a widget."""  #118 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                if (isinstance)(x, (UI, Polymorphic)):  #121 (line in Coconut source)

                    return _coconut_tail_call_of(UI.resolve)(x)  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_0 = False  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)

                return _coconut_tail_call_of(UI.__pure__)(x)  #122 (line in Coconut source)






        if _coconut_match_check_0 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _made', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #134 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_ReadWriteAttr(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_X_0], UI[_coconut_typevar_O_0]]', '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_X_0], UI[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_O_0]):  #128 (line in Coconut source)
        __match_args__ = ('get_', 'set_')  #128 (line in Coconut source)
        def __new__(cls, get_: '_coconut.typing.Callable[[_coconut_typevar_X_0], UI[_coconut_typevar_O_0]]', set_: '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_X_0], UI[Unit]]'):  #128 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def get_(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_0], UI[_coconut_typevar_O_0]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def set_(self) -> '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_X_0], UI[Unit]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_ReadWriteAttr(_coconut.NamedTuple("ReadWriteAttr", [("get_", '_coconut.typing.Callable[[_coconut_typevar_X_0], UI[_coconut_typevar_O_0]]'), ("set_", '_coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_X_0], UI[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_O_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class ReadWriteAttr(_coconut_data_fields_ReadWriteAttr[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_O_0]):  #128 (line in Coconut source)
    """
    data ReadWriteAttr x i o = ReadWriteAttr {get' :: x -> UI o, set' :: i -> x -> UI ()}
    -- something about an X: how to find it out, and how to change it
    """  #132 (line in Coconut source)

    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('get_', 'set_')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        get_: _coconut.typing.Callable[[_coconut_typevar_X_0], UI[_coconut_typevar_O_0]]  #128 (line in Coconut source)
        set_: _coconut.typing.Callable[[_coconut_typevar_I_0, _coconut_typevar_X_0], UI[Unit]]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (get_, set_,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)

    @_coconut_tco  #134 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_O_0], _coconut_typevar_P_0]) -> ReadWriteAttr[_coconut_typevar_X_0, _coconut_typevar_I_0, _coconut_typevar_P_0]:  #134 (line in Coconut source)
        return _coconut_tail_call_of(bimapAttr)(ident, func, self)  #135 (line in Coconut source)


    #: type Attr x a = ReadWriteAttr x a a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('get_', 'set_'))  #135 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #139 (line in Coconut source)
if TYPE_CHECKING:  #139 (line in Coconut source)
    Attr = _coconut.TypeAliasType("Attr", 'ReadWriteAttr[_coconut_typevar_X_1, _coconut_typevar_A_0, _coconut_typevar_A_0]', type_params=(_coconut_typevar_X_1, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    Attr = _coconut_type_alias('Attr', 'ReadWriteAttr[_coconut_typevar_X_1, _coconut_typevar_A_0, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_X_1, _coconut_typevar_A_0,))  #139 (line in Coconut source)


#: type ReadAttr x o = ReadWriteAttr x () o
_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    ReadAttr = _coconut.TypeAliasType("ReadAttr", 'ReadWriteAttr[_coconut_typevar_X_2, T.Any, _coconut_typevar_O_1]', type_params=(_coconut_typevar_X_2, _coconut_typevar_O_1,))  # type: _coconut.typing.TypeAlias  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    ReadAttr = _coconut_type_alias('ReadAttr', 'ReadWriteAttr[_coconut_typevar_X_2, T.Any, _coconut_typevar_O_1]', _coconut.globals(), None, None, (_coconut_typevar_X_2, _coconut_typevar_O_1,))  #142 (line in Coconut source)


#: type WriteAttr x i = ReadWriteAttr x i ()
_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #145 (line in Coconut source)
if TYPE_CHECKING:  #145 (line in Coconut source)
    WriteAttr = _coconut.TypeAliasType("WriteAttr", 'ReadWriteAttr[_coconut_typevar_X_3, _coconut_typevar_I_1, Unit]', type_params=(_coconut_typevar_X_3, _coconut_typevar_I_1,))  # type: _coconut.typing.TypeAlias  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    WriteAttr = _coconut_type_alias('WriteAttr', 'ReadWriteAttr[_coconut_typevar_X_3, _coconut_typevar_I_1, Unit]', _coconut.globals(), None, None, (_coconut_typevar_X_3, _coconut_typevar_I_1,))  #145 (line in Coconut source)



_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_J_0 = _coconut.typing.TypeVar("_coconut_typevar_J_0", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #148 (line in Coconut source)

def bimapAttr(  #148 (line in Coconut source)
    before: _coconut.typing.Callable[[_coconut_typevar_J_0], _coconut_typevar_I_2],  #149 (line in Coconut source)
    after: _coconut.typing.Callable[[_coconut_typevar_O_2], _coconut_typevar_P_1],  #150 (line in Coconut source)
    attribute: ReadWriteAttr[_coconut_typevar_X_4, _coconut_typevar_I_2, _coconut_typevar_O_2]  #151 (line in Coconut source)
    ) -> ReadWriteAttr[_coconut_typevar_X_4, _coconut_typevar_J_0, _coconut_typevar_P_1]:  #152 (line in Coconut source)
    """
    bimapAttr :: (i' -> i) -> (o -> o') -> ReadWriteAttr x i o -> ReadWriteAttr x i' o'
    """  #155 (line in Coconut source)
    return ReadWriteAttr(  #156 (line in Coconut source)
        lambda x: attribute.get_(x).__fmap__(after),  #157 (line in Coconut source)
        lambda value, x: attribute.set_(before(value), x))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapAttr)  #148 (line in Coconut source)


_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #162 (line in Coconut source)

def mkReadWriteAttr(  #162 (line in Coconut source)
    getter: _coconut.typing.Callable[[_coconut_typevar_X_5], UI[_coconut_typevar_O_3]],  #163 (line in Coconut source)
    setter: _coconut.typing.Callable[[_coconut_typevar_I_3, _coconut_typevar_X_5], UI[Unit]]  #164 (line in Coconut source)
    ) -> ReadWriteAttr[_coconut_typevar_X_5, _coconut_typevar_I_3, _coconut_typevar_O_3]:  #165 (line in Coconut source)
    """
    mkReadWriteAttr :: (x -> UI o) -> (i -> x -> UI ()) -> ReadWriteAttr x i o
    """  #168 (line in Coconut source)
    return ReadWriteAttr(getter, setter)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkReadWriteAttr)  #162 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #172 (line in Coconut source)

def mkReadAttr(getter: _coconut.typing.Callable[[_coconut_typevar_X_6], UI[_coconut_typevar_O_4]]) -> ReadAttr[_coconut_typevar_X_6, _coconut_typevar_O_4]:  #172 (line in Coconut source)
    """
    mkReadAttr :: (x -> UI o) -> ReadAttr x o
    """  #175 (line in Coconut source)
    return ReadWriteAttr(getter, lambda _, _x: UI.__pure__(()))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkReadAttr)  #172 (line in Coconut source)


_coconut_typevar_X_7 = _coconut.typing.TypeVar("_coconut_typevar_X_7", infer_variance=True)  #179 (line in Coconut source)
_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #179 (line in Coconut source)

def mkWriteAttr(setter: _coconut.typing.Callable[[_coconut_typevar_I_4, _coconut_typevar_X_7], UI[Unit]]) -> WriteAttr[_coconut_typevar_X_7, _coconut_typevar_I_4]:  #179 (line in Coconut source)
    """
    mkWriteAttr :: (i -> x -> UI ()) -> WriteAttr x i
    """  #182 (line in Coconut source)
    return ReadWriteAttr(lambda _: UI.__pure__(()), setter)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkWriteAttr)  #179 (line in Coconut source)


_coconut_typevar_X_8 = _coconut.typing.TypeVar("_coconut_typevar_X_8", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def set(  #186 (line in Coconut source)
    attribute: ReadWriteAttr[_coconut_typevar_X_8, _coconut_typevar_I_5, T.Any],  #187 (line in Coconut source)
    value: _coconut_typevar_I_5,  #188 (line in Coconut source)
    mx: _coconut.typing.Union[UI[_coconut_typevar_X_8], _coconut_typevar_X_8]  #189 (line in Coconut source)
    ) -> UI[_coconut_typevar_X_8]:  #190 (line in Coconut source)
    """
    set :: ReadWriteAttr x i o -> i -> UI x -> UI x
    -- for pipes: UI.button |> set$(text, "Click me!") |> set$(UI.title__, "...")
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_made(mx).__bind__)(lambda x: attribute.set_(value, x).__fmap__(const(x)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #186 (line in Coconut source)


_coconut_typevar_X_9 = _coconut.typing.TypeVar("_coconut_typevar_X_9", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def sink(  #198 (line in Coconut source)
    attribute: ReadWriteAttr[_coconut_typevar_X_9, _coconut_typevar_I_6, T.Any],  #199 (line in Coconut source)
    behavior: Behavior[_coconut_typevar_I_6],  #200 (line in Coconut source)
    mx: _coconut.typing.Union[UI[_coconut_typevar_X_9], _coconut_typevar_X_9]  #201 (line in Coconut source)
    ) -> UI[_coconut_typevar_X_9]:  #202 (line in Coconut source)
    """
    sink :: ReadWriteAttr x i o -> Behavior i -> UI x -> UI x
    -- set an attribute to a behavior's value, now (or rather, once everything
    --  else is done), and whenever that changes
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(_made(mx).__bind__)(lambda x: askWindow.__bind__(lambda window: _sinking(  #208 (line in Coconut source)
        lambda value: runUI(window, attribute.set_(value, x)), behavior  #209 (line in Coconut source)
        ).__fmap__(const(x))))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sink)  #198 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def _sinking(change: _coconut.typing.Callable[[_coconut_typevar_I_7], IO[T.Any]], behavior: Behavior[_coconut_typevar_I_7]) -> UI[Unit]:  #213 (line in Coconut source)
    return _coconut_tail_call_of(liftIOLater)(  #213 (line in Coconut source)
        # (behavior is only asked for its value once it's sure to be defined)
        IO(lambda: behavior.value()).__bind__(change).__bind__(lambda _: onChange(behavior, change)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sinking)  #213 (line in Coconut source)


_coconut_typevar_X_10 = _coconut.typing.TypeVar("_coconut_typevar_X_10", infer_variance=True)  #219 (line in Coconut source)
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def get(attribute: ReadWriteAttr[_coconut_typevar_X_10, T.Any, _coconut_typevar_O_5], x: _coconut_typevar_X_10) -> UI[_coconut_typevar_O_5]:  #219 (line in Coconut source)
    """
    get :: ReadWriteAttr x i o -> x -> UI o
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(attribute.get_)(x)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #219 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #226 (line in Coconut source)

def fromJQueryProp(  #226 (line in Coconut source)
    name: str,  #227 (line in Coconut source)
    from_json: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_1],  #228 (line in Coconut source)
    to_json: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]  #229 (line in Coconut source)
    ) -> Attr[Element, _coconut_typevar_A_1]:  #230 (line in Coconut source)
    """
    fromJQueryProp :: String -> (Value -> a) -> (a -> Value) -> Attr Element a
    -- an attribute from a property of elements, by its name
    """  #234 (line in Coconut source)
    return ReadWriteAttr(  #235 (line in Coconut source)
        lambda el: callFunction(T.Any, ffi("$(%1).prop(%2)", el, name)).__fmap__(from_json),  #236 (line in Coconut source)
        lambda value, el: runFunction(ffi("$(%1).prop(%2,%3)", el, name, to_json(value))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJQueryProp)  #226 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #241 (line in Coconut source)

def fromObjectProperty(tp: TypeForm[_coconut_typevar_A_2], name: str) -> Attr[Element, _coconut_typevar_A_2]:  #241 (line in Coconut source)
    """
    fromObjectProperty :: (FromJS a, ToJS a) => String -> Attr Element a
    -- an attribute from a property of type tp of a JavaScript object, whose
    --  name can also be code, like "style.color"
    """  #246 (line in Coconut source)
    return ReadWriteAttr(  #247 (line in Coconut source)
        lambda el: callFunction(tp, ffi(f"%1.{name}", el)),  #248 (line in Coconut source)
        lambda value, el: runFunction(ffi(f"%1.{name} = %2", el, value)))  #249 (line in Coconut source)


#: title :: WriteAttr Window String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromObjectProperty)  #241 (line in Coconut source)


title: WriteAttr[Window, str] = mkWriteAttr(  #254 (line in Coconut source)
    lambda s, _: runFunction(ffi("document.title = %1;", s)))  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)

#: children :: WriteAttr Element [Element]
children: WriteAttr[Element, _coconut.typing.Sequence[Element]] = mkWriteAttr(lambda els, x: (  #259 (line in Coconut source)
    clearChildren(x).__bind__(lambda _: mapM_(_coconut_partial(appendChild, x), els))))  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)

#: html :: WriteAttr Element String
#: -- its contents, as HTML (which text from somewhere else shouldn't be used as)
html: WriteAttr[Element, str] = mkWriteAttr(  #265 (line in Coconut source)
    lambda s, el: runFunction(ffi("$(%1).html(%2)", el, s)))  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)

#: text :: WriteAttr Element String
text: WriteAttr[Element, str] = mkWriteAttr(  #270 (line in Coconut source)
    lambda s, el: runFunction(ffi("$(%1).text(%2)", el, s)))  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #270 (line in Coconut source)

#: value :: Attr Element String
#: -- what's in an input
value: Attr[Element, str] = mkReadWriteAttr(  #276 (line in Coconut source)
    lambda el: callFunction(str, ffi("$(%1).val()", el)),  #277 (line in Coconut source)
    lambda s, el: runFunction(ffi("$(%1).val(%2)", el, s)))  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)

#: style :: WriteAttr Element [(String, String)]
#: -- CSS properties and what to set them to (a mapping works here too)
style: WriteAttr[Element, _coconut.Union[_coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])], T.Mapping[str, str]]] = mkWriteAttr(  #283 (line in Coconut source)
    lambda styles, el: mapM_(  #284 (line in Coconut source)
        lambda style: runFunction(ffi("%1.style[%2] = %3", el, style[0], style[1])),  #285 (line in Coconut source)
        dict(styles).items()))  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #283 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def attr(name: str) -> WriteAttr[Element, str]:  #291 (line in Coconut source)
    """
    attr :: String -> WriteAttr Element String
    -- an HTML attribute
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(mkWriteAttr)(lambda s, el: runFunction(ffi("$(%1).attr(%2,%3)", el, name, s)))  #296 (line in Coconut source)


# Combining elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attr)  #291 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _coconut_op_U2b_U3e(mx: _coconut.typing.Union[UI[Element], T.Any], mys: _coconut.typing.Iterable[T.Any]) -> UI[Element]:  #302 (line in Coconut source)
    """
    (#+) :: UI Element -> [UI Element] -> UI Element
    -- an element with others added at its end
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_made(mx).__bind__)(lambda x: mapM(_coconut_base_compose(_made, (_coconut.operator.methodcaller("__fmap__", getElement), 0, False)), list(mys)).__bind__(  #307 (line in Coconut source)
        lambda ys: mapM_(_coconut_partial(appendChild, getElement(x)), ys)  #308 (line in Coconut source)
        ).__fmap__(const(x)))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U3e)  #302 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _coconut_op_U7c_U2e(mx: _coconut.typing.Union[UI[Element], T.Any], name: str) -> UI[Element]:  #312 (line in Coconut source)
    """
    (#.) :: UI Element -> String -> UI Element
    -- an element with a CSS class (or several, with spaces between them)
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(set)(attr("class"), name, mx)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U2e)  #312 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def string(s: str) -> UI[Element]:  #320 (line in Coconut source)
    """
    string :: String -> UI Element
    -- some text, in a span
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of((set))(text, s, mkElement("span"))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def grid(rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> UI[Element]:  #328 (line in Coconut source)
    """
    grid :: [[UI Element]] -> UI Element
    -- rows of elements, laid out as a table
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2b_U3e))(((_coconut_op_U7c_U2e)(mkElement("div"), "table")), [(_coconut_op_U2b_U3e)(((_coconut_op_U7c_U2e)(  #333 (line in Coconut source)
        mkElement("div"), "table-row")), [(_coconut_op_U2b_U3e)(((_coconut_op_U7c_U2e)(  #334 (line in Coconut source)
            mkElement("div"), "table-cell")), [entry,]) for entry in entries])  #335 (line in Coconut source)
        for entries in rows])  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grid)  #328 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def row(xs: _coconut.typing.Iterable[T.Any]) -> UI[Element]:  #341 (line in Coconut source)
    """
    row :: [UI Element] -> UI Element
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(grid)([xs,])  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row)  #341 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def column(xs: _coconut.typing.Iterable[T.Any]) -> UI[Element]:  #348 (line in Coconut source)
    """
    column :: [UI Element] -> UI Element
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(grid)(([x,] for x in xs))  #352 (line in Coconut source)


# Finding elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #348 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def getHead(_: Window) -> UI[Element]:  #358 (line in Coconut source)
    """
    getHead :: Window -> UI Element
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(callFunction(JSObject, ffi("document.head")).__bind__)(fromJSObject)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHead)  #358 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def getBody(_: Window) -> UI[Element]:  #365 (line in Coconut source)
    """
    getBody :: Window -> UI Element
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(callFunction(JSObject, ffi("document.body")).__bind__)(fromJSObject)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBody)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _all_of(func: JSFunction) -> UI[_coconut.typing.Sequence[Element]]:  #372 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[JSObject]  #373 (line in Coconut source)
    return _coconut_tail_call_of(callFunction(_coconut.Annotated['_coconut.typing.Sequence[JSObject]', _coconut_type_expr_0], func).__bind__)(lambda els: mapM(fromJSObject, els))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #372 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def getElementsByTagName(_: Window, tag: str) -> UI[_coconut.typing.Sequence[Element]]:  #376 (line in Coconut source)
    """
    getElementsByTagName :: Window -> String -> UI [Element]
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(_all_of)(ffi("document.getElementsByTagName(%1)", tag))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getElementsByTagName)  #376 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def getElementsByClassName(_: Window, name: str) -> UI[_coconut.typing.Sequence[Element]]:  #383 (line in Coconut source)
    """
    getElementsByClassName :: Window -> String -> UI [Element]
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(_all_of)(ffi("document.getElementsByClassName(%1)", name))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getElementsByClassName)  #383 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def getElementById(_: Window, name: str) -> UI[Maybe[Element]]:  #390 (line in Coconut source)
    """
    getElementById :: Window -> String -> UI (Maybe Element)
    """  #393 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def missing(_: JavaScriptException) -> UI[Maybe[Element]]:  #394 (line in Coconut source)
        return _coconut_tail_call_of(UI.__pure__)(nothing)  #394 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(missing, None, lambda: {"JavaScriptException": lambda: JavaScriptException, "UI": lambda: UI, "Maybe": lambda: Maybe, "Element": lambda: Element})  #394 (line in Coconut source)


    return _coconut_tail_call_of(catch)(  #395 (line in Coconut source)
        callFunction(JSObject, ffi("document.getElementById(%1)", name))  #396 (line in Coconut source)
        .__bind__(fromJSObject).__fmap__(Just),  #397 (line in Coconut source)
        missing)  #398 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getElementById)  #390 (line in Coconut source)


_coconut_typevar_X_11 = _coconut.typing.TypeVar("_coconut_typevar_X_11", infer_variance=True)  #405 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def on(event: _coconut.typing.Callable[[_coconut_typevar_X_11], Event[_coconut_typevar_A_3]], x: _coconut_typevar_X_11, handler: _coconut.typing.Callable[[_coconut_typevar_A_3], UI[T.Any]]) -> UI[Unit]:  #405 (line in Coconut source)
    """
    on :: (element -> Event a) -> element -> (a -> UI void) -> UI ()
    -- do handler whenever an element's event happens: on(UI.click, button, _ => ...)
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(onEvent(event(x), handler).__fmap__)(const(()))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #405 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def onEvent(event: Event[_coconut_typevar_A_4], handler: _coconut.typing.Callable[[_coconut_typevar_A_4], UI[T.Any]]) -> UI[UI[Unit]]:  #413 (line in Coconut source)
    """
    onEvent :: Event a -> (a -> UI void) -> UI (UI ())
    -- do handler whenever event happens; the result stops that
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(askWindow.__bind__)(lambda window: UI.resolve(liftIO(  #418 (line in Coconut source)
        register(  #419 (line in Coconut source)
            event, lambda x: runUI(window, _made(handler(x)).__bind__(lambda _: _flush_often)))  #420 (line in Coconut source)
        )).__fmap__(lambda stop: UI.resolve(liftIO(stop))))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onEvent)  #413 (line in Coconut source)


_flush_often: UI[T.Any] = liftJSWindow(lambda w: _JS.getCallBufferMode(w).__bind__(  #425 (line in Coconut source)
    lambda mode: _flush_if_open(w) if (isinstance)(mode, FlushOften) else IO.__pure__(())))  #426 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #425 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _flush_if_open(w: _JS.Window) -> IO[T.Any]:  #430 (line in Coconut source)
    # (this could be what's done when the window is closed)
    @_coconut_tco  #432 (line in Coconut source)
    def ignore(_: WindowClosed) -> IO[T.Any]:  #432 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #432 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignore, None, lambda: {"WindowClosed": lambda: WindowClosed, "IO": lambda: IO, "T": lambda: T})  #432 (line in Coconut source)


    return _coconut_tail_call_of(catch)(_JS.flushCallBuffer(w), ignore)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flush_if_open)  #430 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #436 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def onChanges(behavior: Behavior[_coconut_typevar_A_5], handler: _coconut.typing.Callable[[_coconut_typevar_A_5], UI[T.Any]]) -> UI[Unit]:  #436 (line in Coconut source)
    """
    onChanges :: Behavior a -> (a -> UI void) -> UI ()
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(askWindow.__bind__)(lambda window: UI.resolve(liftIO(  #440 (line in Coconut source)
        onChange(behavior, lambda x: runUI(window, _made(handler(x)))))))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onChanges)  #436 (line in Coconut source)


__all__ = [  #445 (line in Coconut source)
    "Config",  #446 (line in Coconut source)
    "ConfigSSL",  #447 (line in Coconut source)
    "defaultConfig",  #448 (line in Coconut source)
    "startGUI",  #449 (line in Coconut source)
    "guiApplication",  #450 (line in Coconut source)
    "loadFile",  #451 (line in Coconut source)
    "loadDirectory",  #452 (line in Coconut source)
    "UI",  #453 (line in Coconut source)
    "runUI",  #454 (line in Coconut source)
    "liftUI",  #455 (line in Coconut source)
    "askWindow",  #456 (line in Coconut source)
    "liftIOLater",  #457 (line in Coconut source)
    "MonadIO",  #458 (line in Coconut source)
    "liftIO",  #459 (line in Coconut source)
    "mfix",  #460 (line in Coconut source)
    "Window",  #461 (line in Coconut source)
    "Element",  #462 (line in Coconut source)
    "getWindow",  #463 (line in Coconut source)
    "mkElement",  #464 (line in Coconut source)
    "mkElementNamespace",  #465 (line in Coconut source)
    "delete",  #466 (line in Coconut source)
    "fromJSObject",  #467 (line in Coconut source)
    "EventData",  #468 (line in Coconut source)
    "domEvent",  #469 (line in Coconut source)
    "unsafeFromJSON",  #470 (line in Coconut source)
    "disconnect",  #471 (line in Coconut source)
    "debug",  #472 (line in Coconut source)
    "timestamp",  #473 (line in Coconut source)
    "JSFunction",  #474 (line in Coconut source)
    "JSObject",  #475 (line in Coconut source)
    "JavaScriptException",  #476 (line in Coconut source)
    "WindowClosed",  #477 (line in Coconut source)
    "ffi",  #478 (line in Coconut source)
    "runFunction",  #479 (line in Coconut source)
    "callFunction",  #480 (line in Coconut source)
    "CallBufferMode",  #481 (line in Coconut source)
    "NoBuffering",  #482 (line in Coconut source)
    "BufferRun",  #483 (line in Coconut source)
    "FlushOften",  #484 (line in Coconut source)
    "FlushPeriodically",  #485 (line in Coconut source)
    "setCallBufferMode",  #486 (line in Coconut source)
    "flushCallBuffer",  #487 (line in Coconut source)
    "ffiExport",  #488 (line in Coconut source)
    "liftJSWindow", "_coconut_op_U2b_U3e", "_coconut_op_U3c_U40_U3e", "_coconut_op_U3c_U40", "_coconut_op_U7c_U2e",  #489 (line in Coconut source)
    "Widget",  #494 (line in Coconut source)
    "getElement",  #495 (line in Coconut source)
    "element",  #496 (line in Coconut source)
    "widget",  #497 (line in Coconut source)
    "ReadWriteAttr",  #498 (line in Coconut source)
    "Attr",  #499 (line in Coconut source)
    "ReadAttr",  #500 (line in Coconut source)
    "WriteAttr",  #501 (line in Coconut source)
    "bimapAttr",  #502 (line in Coconut source)
    "mkReadWriteAttr",  #503 (line in Coconut source)
    "mkReadAttr",  #504 (line in Coconut source)
    "mkWriteAttr",  #505 (line in Coconut source)
    "set",  #506 (line in Coconut source)
    "sink",  #507 (line in Coconut source)
    "get",  #508 (line in Coconut source)
    "fromJQueryProp",  #509 (line in Coconut source)
    "fromObjectProperty",  #510 (line in Coconut source)
    "title",  #511 (line in Coconut source)
    "children",  #512 (line in Coconut source)
    "html",  #513 (line in Coconut source)
    "text",  #514 (line in Coconut source)
    "value",  #515 (line in Coconut source)
    "style",  #516 (line in Coconut source)
    "attr",  #517 (line in Coconut source)
    "string",  #518 (line in Coconut source)
    "grid",  #519 (line in Coconut source)
    "row",  #520 (line in Coconut source)
    "column",  #521 (line in Coconut source)
    "getHead",  #522 (line in Coconut source)
    "getBody",  #523 (line in Coconut source)
    "getElementsByTagName",  #524 (line in Coconut source)
    "getElementsByClassName",  #525 (line in Coconut source)
    "getElementById",  #526 (line in Coconut source)
    "on",  #527 (line in Coconut source)
    "onEvent",  #528 (line in Coconut source)
    "onChanges"]  #529 (line in Coconut source)
__all__.extend(_Reactive.__all__)  # NOQA (re-exported; pyright reads this form)  #531 (line in Coconut source)
