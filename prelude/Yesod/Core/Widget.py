#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x98b02e31

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Yesod/Core/Widget.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Core.Widget: parts of pages. A widget has HTML, and brings along the
styles, scripts, and so on that it needs, which are put where they belong in
the page that it ends up in, each of them once:

    counter = (
        whamlet("<button #add>Add one")
        <> toWidget(lucius("#add { color: green }"))
        <> toWidget(julius("document.getElementById('add').onclick = add;"))
        <> addScript(CounterJsR())
    )

Widgets are also actions, which can do anything that handlers do. In a whamlet
template, ^{x} embeds anything that toWidget takes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from itertools import groupby as _groupby  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import Polymorphic  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.classes import mconcat  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.foldable import mapM_  #22 (line in Coconut source)
from prelude.base.instances import defines  #23 (line in Coconut source)
from prelude.base.instances import method  #23 (line in Coconut source)
from prelude.base.instances import noInstance  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import either  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #25 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToHtml  #25 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #25 (line in Coconut source)
from prelude.Text.Blaze.Html5 import script  #26 (line in Coconut source)
from prelude.Text.Blaze.Internal import MarkupM  #27 (line in Coconut source)
from prelude.Text.Hamlet import Env  #28 (line in Coconut source)
from prelude.Text.Hamlet import HamletRules  #28 (line in Coconut source)
from prelude.Text.Hamlet import HamletSettings  #28 (line in Coconut source)
from prelude.Text.Hamlet import HtmlUrlI18n  #28 (line in Coconut source)
from prelude.Text.Hamlet import defaultHamletSettings  #28 (line in Coconut source)
from prelude.Text.Hamlet import hamletFileWithSettings  #28 (line in Coconut source)
from prelude.Text.Hamlet import hamletWithSettings  #28 (line in Coconut source)
from prelude.Text.Hamlet import shamlet  #28 (line in Coconut source)
from prelude.Text.Julius import Javascript  #38 (line in Coconut source)
from prelude.Text.Julius import renderJavascript  #38 (line in Coconut source)
from prelude.Text.Lucius import Css  #39 (line in Coconut source)
from prelude.Text.Lucius import renderCss  #39 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #40 (line in Coconut source)
from prelude.Yesod.Core.Handler import getMessageRender  #41 (line in Coconut source)
from prelude.Yesod.Core.Handler import getUrlRenderParams  #41 (line in Coconut source)
from prelude.Yesod.Core.Handler import withUrlRenderer  #41 (line in Coconut source)
from prelude.Yesod.Core.Types import CssBuilder  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import GWData  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import Local  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import Location  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import PageContent  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import Remote  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import Script  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import Stylesheet  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import add_css  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import inHandler  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import liftWidget  #46 (line in Coconut source)
from prelude.Yesod.Core.Types import tellWidget  #46 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    _W = _coconut.TypeAliasType("_W", 'WidgetFor[T.Any, Unit]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _W = _coconut_type_alias('_W', 'WidgetFor[T.Any, Unit]', _coconut.globals())  #64 (line in Coconut source)



@_coconut_tco  #67 (line in Coconut source)
def _tell(add: _coconut.typing.Callable[[GWData], GWData]) -> _W:  #67 (line in Coconut source)
    return _coconut_tail_call_of(liftWidget)(tellWidget(add))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tell)  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _add_body(html: Html) -> _W:  #70 (line in Coconut source)
    return _coconut_tail_call_of(_tell)(lambda data_: data_._replace(gwdBody=mappend(data_.gwdBody, html)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_body)  #70 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _add_head(html: Html) -> _W:  #74 (line in Coconut source)
    return _coconut_tail_call_of(_tell)(lambda data_: data_._replace(gwdHead=mappend(data_.gwdHead, html)))  #75 (line in Coconut source)


# Anything as a widget:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_head)  #74 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def toWidget(x: T.Any) -> WidgetFor[T.Any, Unit]:  #81 (line in Coconut source)
        """
    toWidget :: (ToWidget site a, MonadWidget m, HandlerSite m ~ site) => a -> m ()
    -- HTML and text go where the widget is; CSS into the page's head, and
    --  JavaScript to where the site puts scripts. Any of them can be a
    --  template that needs the URLs' renderer. Overridden by the
    --  __toWidget__ method.
    """  #81 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, CssBuilder, 'CssBuilder', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_x_0 = x  #90 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toWidget__"):  #90 (line in Coconut source)
            return method(_coconut_case_x_0, "__toWidget__")()  #90 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(WidgetFor, _coconut.typing.cast(WidgetFor, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #91 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #91 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #91 (line in Coconut source)
            return liftWidget(_coconut_case_x_1.__fmap__(const(())))  #91 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #92 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #92 (line in Coconut source)
            return liftWidget(  #92 (line in Coconut source)
                WidgetFor.resolve(_coconut_case_x_2).__fmap__(const(())))  #93 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #95 (line in Coconut source)
            html = _coconut_sentinel  #95 (line in Coconut source)
            return _add_body(html)  #95 (line in Coconut source)
        if _coconut.isinstance(x, str):  #96 (line in Coconut source)
            s = _coconut_sentinel  #96 (line in Coconut source)
            return _add_body(toHtml(s))  #96 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Css, _coconut.typing.cast(Css, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #97 (line in Coconut source)
            _coconut_case_css_0 = _coconut_sentinel  #97 (line in Coconut source)
            return toWidget(CssBuilder(renderCss(_coconut_case_css_0)))  #97 (line in Coconut source)
        if _coconut.isinstance(x, CssBuilder):  #98 (line in Coconut source)
            _coconut_case_css_1 = _coconut_sentinel  #98 (line in Coconut source)
            return _tell(_coconut_complex_partial(add_css, {1: nothing, 2: _coconut_case_css_1}, 3, ()))  #98 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Javascript, _coconut.typing.cast(Javascript, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #99 (line in Coconut source)
            code = _coconut_sentinel  #99 (line in Coconut source)
            return _tell(lambda data_: data_._replace(  #99 (line in Coconut source)
                gwdJavascript=mappend(data_.gwdJavascript, Just(code))))  #100 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(T.Callable, _coconut.typing.cast(T.Callable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #102 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #102 (line in Coconut source)
            template = _coconut_sentinel  #102 (line in Coconut source)
            return (bind)(withUrlRenderer(template), toWidget)  #102 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #103 (line in Coconut source)
        return noInstance("ToWidget", _coconut_case_x_3)  #103 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'WidgetFor[T.Any, Unit]'})  #81 (line in Coconut source)
    def toWidget(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    toWidget :: (ToWidget site a, MonadWidget m, HandlerSite m ~ site) => a -> m ()
    -- HTML and text go where the widget is; CSS into the page's head, and
    --  JavaScript to where the site puts scripts. Any of them can be a
    --  template that needs the URLs' renderer. Overridden by the
    --  __toWidget__ method.
    """  #81 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #81 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #81 (line in Coconut source)
        while True:  #81 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)
                    if (defines)(x, "__toWidget__"):  #90 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toWidget__"))()  #90 (line in Coconut source)
                    else:  #90 (line in Coconut source)
                        _coconut_match_check_0 = False  #90 (line in Coconut source)

            if not _coconut_match_check_0:  #91 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, WidgetFor):  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    x = _coconut_match_set_name_x  #91 (line in Coconut source)

                    return _coconut_tail_call_of(liftWidget)(x.__fmap__(const(())))  #91 (line in Coconut source)

            if not _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, Polymorphic):  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    x = _coconut_match_set_name_x  #92 (line in Coconut source)

                    return _coconut_tail_call_of(liftWidget)(  #92 (line in Coconut source)
                        WidgetFor.resolve(x).__fmap__(const(())))  #93 (line in Coconut source)

            if not _coconut_match_check_0:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #95 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, MarkupM):  #95 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_3  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    html = _coconut_match_set_name_html  #95 (line in Coconut source)

                    return _coconut_tail_call_of(_add_body)(html)  #95 (line in Coconut source)

            if not _coconut_match_check_0:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #96 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_4, str):  #96 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_4  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    s = _coconut_match_set_name_s  #96 (line in Coconut source)

                    return _coconut_tail_call_of(_add_body)(toHtml(s))  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("css" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("css")  #97 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, Css):  #97 (line in Coconut source)
                        _coconut_match_set_name_css = _coconut_match_temp_5  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    css = _coconut_match_set_name_css  #97 (line in Coconut source)

                    try:  #97 (line in Coconut source)
                        _coconut_tre_check_0 = toWidget is _coconut_recursive_func_0  #97 (line in Coconut source)
                    except _coconut.NameError:  #97 (line in Coconut source)
                        _coconut_tre_check_0 = False  #97 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #97 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(CssBuilder(renderCss(css)))  #97 (line in Coconut source)
                        continue  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        return _coconut_tail_call_of(toWidget)(CssBuilder(renderCss(css)))  #97 (line in Coconut source)


            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, CssBuilder if TYPE_CHECKING or _coconut_type(CssBuilder) is _coconut_type else _coconut_checkable(CssBuilder)):  #98 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, CssBuilder, 'CssBuilder', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #98 (line in Coconut source)
                            _coconut_match_set_name_css = _coconut_match_temp_7[0]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_0 = True  #98 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #98 (line in Coconut source)
                            _coconut_match_check_0 = None  #98 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, CssBuilder, 'CssBuilder', 1, ())  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    css = _coconut_match_set_name_css  #98 (line in Coconut source)

                    return _coconut_tail_call_of(_tell)(_coconut_complex_partial(add_css, {1: nothing, 2: css}, 3, ()))  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #99 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, Javascript):  #99 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_8  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    code = _coconut_match_set_name_code  #99 (line in Coconut source)

                    return _coconut_tail_call_of(_tell)(lambda data_: data_._replace(  #99 (line in Coconut source)
                        gwdJavascript=mappend(data_.gwdJavascript, Just(code))))  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("template" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("template")  #102 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, T.Callable):  #102 (line in Coconut source)
                        _coconut_match_set_name_template = _coconut_match_temp_9  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    template = _coconut_match_set_name_template  #102 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(withUrlRenderer(template), toWidget)  #102 (line in Coconut source)

            if not _coconut_match_check_0:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #103 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_0 = True  #103 (line in Coconut source)
                if _coconut_match_check_0:  #103 (line in Coconut source)
                    x = _coconut_match_set_name_x  #103 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToWidget", x)  #103 (line in Coconut source)



            if not _coconut_match_check_0:  #81 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toWidget', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #81 (line in Coconut source)
            return None  #81 (line in Coconut source)

    _coconut_recursive_func_0 = toWidget  #81 (line in Coconut source)



if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def toWidgetMedia(media: str, x: T.Any) -> WidgetFor[T.Any, Unit]:  #106 (line in Coconut source)
        """
    toWidgetMedia :: (ToWidgetMedia site a, MonadWidget m, HandlerSite m ~ site) => Text -> a -> m ()
    -- CSS for a type of media, such as "print"
    """  #106 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, CssBuilder, 'CssBuilder', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Css, _coconut.typing.cast(Css, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #112 (line in Coconut source)
            _coconut_case_css_2 = x  #112 (line in Coconut source)
            return toWidgetMedia(media, CssBuilder(renderCss(_coconut_case_css_2)))  #112 (line in Coconut source)
        if _coconut.isinstance(x, CssBuilder):  #113 (line in Coconut source)
            _coconut_case_css_3 = _coconut.data_fields_tuple(_coconut.fields_of(CssBuilder)(x))[0]  #113 (line in Coconut source)
            return _tell(_coconut_complex_partial(add_css, {1: Just(media), 2: _coconut_case_css_3}, 3, ()))  #113 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(T.Callable, _coconut.typing.cast(T.Callable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #114 (line in Coconut source)
            template = x  #114 (line in Coconut source)
            return (bind)(withUrlRenderer(template), _coconut_partial(toWidgetMedia, media))  #115 (line in Coconut source)
        return noInstance("ToWidgetMedia", x)  #116 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 media, x', {"media": 'str', "x": 'T.Any', "return": 'WidgetFor[T.Any, Unit]'})  #106 (line in Coconut source)
    def toWidgetMedia(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """
    toWidgetMedia :: (ToWidgetMedia site a, MonadWidget m, HandlerSite m ~ site) => Text -> a -> m ()
    -- CSS for a type of media, such as "print"
    """  #106 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #106 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #106 (line in Coconut source)
        while True:  #106 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #106 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
            if not _coconut_match_check_1:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("media" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("css" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("media")  #112 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("css")  #112 (line in Coconut source)
                    _coconut_match_set_name_media = _coconut_match_temp_11  #112 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, Css):  #112 (line in Coconut source)
                        _coconut_match_set_name_css = _coconut_match_temp_12  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
                if _coconut_match_check_1:  #112 (line in Coconut source)
                    media = _coconut_match_set_name_media  #112 (line in Coconut source)
                    css = _coconut_match_set_name_css  #112 (line in Coconut source)

                    try:  #112 (line in Coconut source)
                        _coconut_tre_check_0 = toWidgetMedia is _coconut_recursive_func_1  #112 (line in Coconut source)
                    except _coconut.NameError:  #112 (line in Coconut source)
                        _coconut_tre_check_0 = False  #112 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #112 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(media, CssBuilder(renderCss(css)))  #112 (line in Coconut source)
                        continue  #112 (line in Coconut source)
                    else:  #112 (line in Coconut source)
                        return _coconut_tail_call_of(toWidgetMedia)(media, CssBuilder(renderCss(css)))  #112 (line in Coconut source)


            if not _coconut_match_check_1:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("media" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                    _coconut_match_set_name_media = _coconut_match_args[0]  #113 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, CssBuilder if TYPE_CHECKING or _coconut_type(CssBuilder) is _coconut_type else _coconut_checkable(CssBuilder)):  #113 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, CssBuilder, 'CssBuilder', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_css = _coconut_match_temp_14[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_1 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #113 (line in Coconut source)
                            _coconut_match_check_1 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_13, CssBuilder, 'CssBuilder', 1, ())  #113 (line in Coconut source)
                if _coconut_match_check_1:  #113 (line in Coconut source)
                    media = _coconut_match_set_name_media  #113 (line in Coconut source)
                    css = _coconut_match_set_name_css  #113 (line in Coconut source)

                    return _coconut_tail_call_of(_tell)(_coconut_complex_partial(add_css, {1: Just(media), 2: css}, 3, ()))  #113 (line in Coconut source)

            if not _coconut_match_check_1:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("media" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("template" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("media")  #114 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("template")  #114 (line in Coconut source)
                    _coconut_match_set_name_media = _coconut_match_temp_15  #114 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, T.Callable):  #114 (line in Coconut source)
                        _coconut_match_set_name_template = _coconut_match_temp_16  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_1 = True  #114 (line in Coconut source)
                if _coconut_match_check_1:  #114 (line in Coconut source)
                    media = _coconut_match_set_name_media  #114 (line in Coconut source)
                    template = _coconut_match_set_name_template  #114 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(withUrlRenderer(template), _coconut_partial(toWidgetMedia, media))  #115 (line in Coconut source)

            if not _coconut_match_check_1:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToWidgetMedia", x)  #116 (line in Coconut source)



            if not _coconut_match_check_1:  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toWidgetMedia', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #106 (line in Coconut source)
            return None  #106 (line in Coconut source)

    _coconut_recursive_func_1 = toWidgetMedia  #106 (line in Coconut source)



@_coconut_tco  #119 (line in Coconut source)
def _script_of(code: Javascript) -> Html:  #119 (line in Coconut source)
    return _coconut_tail_call_of(script)(preEscapedToHtml(renderJavascript(code)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_script_of)  #119 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def toWidgetBody(x: T.Any) -> WidgetFor[T.Any, Unit]:  #123 (line in Coconut source)
        """
    toWidgetBody :: (ToWidgetBody site a, MonadWidget m, HandlerSite m ~ site) => a -> m ()
    -- like toWidget, but JavaScript stays where the widget is
    """  #123 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #129 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #129 (line in Coconut source)
            html = x  #129 (line in Coconut source)
            return toWidget(html)  #129 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Javascript, _coconut.typing.cast(Javascript, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #130 (line in Coconut source)
            code = x  #130 (line in Coconut source)
            return toWidget(_script_of(code))  #130 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(T.Callable, _coconut.typing.cast(T.Callable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #131 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_10):  #131 (line in Coconut source)
            template = x  #131 (line in Coconut source)
            return (bind)(withUrlRenderer(template), toWidgetBody)  #132 (line in Coconut source)
        return noInstance("ToWidgetBody", x)  #133 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'WidgetFor[T.Any, Unit]'})  #123 (line in Coconut source)
    def toWidgetBody(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """
    toWidgetBody :: (ToWidgetBody site a, MonadWidget m, HandlerSite m ~ site) => a -> m ()
    -- like toWidget, but JavaScript stays where the widget is
    """  #123 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_2:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #129 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, MarkupM):  #129 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_match_temp_18  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                html = _coconut_match_set_name_html  #129 (line in Coconut source)

                return _coconut_tail_call_of(toWidget)(html)  #129 (line in Coconut source)

        if not _coconut_match_check_2:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #130 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, Javascript):  #130 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_temp_19  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                code = _coconut_match_set_name_code  #130 (line in Coconut source)

                return _coconut_tail_call_of(toWidget)(_script_of(code))  #130 (line in Coconut source)

        if not _coconut_match_check_2:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("template" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("template")  #131 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_20, T.Callable):  #131 (line in Coconut source)
                    _coconut_match_set_name_template = _coconut_match_temp_20  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_2 = True  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                template = _coconut_match_set_name_template  #131 (line in Coconut source)

                return _coconut_tail_call_of((bind))(withUrlRenderer(template), toWidgetBody)  #132 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_2 = True  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToWidgetBody", x)  #133 (line in Coconut source)



        if _coconut_match_check_2 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toWidgetBody', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def toWidgetHead(x: T.Any) -> WidgetFor[T.Any, Unit]:  #136 (line in Coconut source)
        """
    toWidgetHead :: (ToWidgetHead site a, MonadWidget m, HandlerSite m ~ site) => a -> m ()
    -- like toWidget, but HTML and JavaScript go into the page's head
    """  #136 (line in Coconut source)

        _coconut_case_instance_11 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #142 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_11):  #142 (line in Coconut source)
            html = x  #142 (line in Coconut source)
            return _add_head(html)  #142 (line in Coconut source)
        _coconut_case_item_0 = x  #143 (line in Coconut source)
        if _coconut.bool():  #143 (line in Coconut source)
            css = _coconut_sentinel  #143 (line in Coconut source)
            return toWidget(css)  #143 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Javascript, _coconut.typing.cast(Javascript, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #144 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_12):  #144 (line in Coconut source)
            code = _coconut_sentinel  #144 (line in Coconut source)
            return _add_head(_script_of(code))  #144 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(T.Callable, _coconut.typing.cast(T.Callable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #145 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_13):  #145 (line in Coconut source)
            template = _coconut_sentinel  #145 (line in Coconut source)
            return (bind)(withUrlRenderer(template), toWidgetHead)  #146 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #147 (line in Coconut source)
        return noInstance("ToWidgetHead", _coconut_case_x_4)  #147 (line in Coconut source)


else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'WidgetFor[T.Any, Unit]'})  #136 (line in Coconut source)
    def toWidgetHead(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    toWidgetHead :: (ToWidgetHead site a, MonadWidget m, HandlerSite m ~ site) => a -> m ()
    -- like toWidget, but HTML and JavaScript go into the page's head
    """  #136 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
        if not _coconut_match_check_3:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #142 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_22, MarkupM):  #142 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_match_temp_22  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_3 = True  #142 (line in Coconut source)
            if _coconut_match_check_3:  #142 (line in Coconut source)
                html = _coconut_match_set_name_html  #142 (line in Coconut source)

                return _coconut_tail_call_of(_add_head)(html)  #142 (line in Coconut source)

        if not _coconut_match_check_3:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("css" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("css")  #143 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, (Css, CssBuilder)):  #143 (line in Coconut source)
                    _coconut_match_set_name_css = _coconut_match_temp_23  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_3 = True  #143 (line in Coconut source)
            if _coconut_match_check_3:  #143 (line in Coconut source)
                css = _coconut_match_set_name_css  #143 (line in Coconut source)

                return _coconut_tail_call_of(toWidget)(css)  #143 (line in Coconut source)

        if not _coconut_match_check_3:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #144 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Javascript):  #144 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_temp_24  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_3 = True  #144 (line in Coconut source)
            if _coconut_match_check_3:  #144 (line in Coconut source)
                code = _coconut_match_set_name_code  #144 (line in Coconut source)

                return _coconut_tail_call_of(_add_head)(_script_of(code))  #144 (line in Coconut source)

        if not _coconut_match_check_3:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("template" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("template")  #145 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, T.Callable):  #145 (line in Coconut source)
                    _coconut_match_set_name_template = _coconut_match_temp_25  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_3 = True  #145 (line in Coconut source)
            if _coconut_match_check_3:  #145 (line in Coconut source)
                template = _coconut_match_set_name_template  #145 (line in Coconut source)

                return _coconut_tail_call_of((bind))(withUrlRenderer(template), toWidgetHead)  #146 (line in Coconut source)

        if not _coconut_match_check_3:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_3 = True  #147 (line in Coconut source)
            if _coconut_match_check_3:  #147 (line in Coconut source)
                x = _coconut_match_set_name_x  #147 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToWidgetHead", x)  #147 (line in Coconut source)



        if _coconut_match_check_3 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toWidgetHead', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def handlerToWidget(handler: HandlerFor[T.Any, _coconut_typevar_A_0]) -> WidgetFor[T.Any, _coconut_typevar_A_0]:  #150 (line in Coconut source)
    """
    handlerToWidget :: HandlerFor site a -> WidgetFor site a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(WidgetFor.__liftHandler__)(handler)  #154 (line in Coconut source)


# What's in a page's head:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handlerToWidget)  #150 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def setTitle(title: _coconut.typing.Union[Html, str]) -> WidgetFor[T.Any, Unit]:  #160 (line in Coconut source)
    """
    setTitle :: MonadWidget m => Html -> m ()
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_tell)(_coconut.operator.methodcaller("_replace", gwdTitle=Just(toHtml(title))))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTitle)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _translated(func: _coconut.typing.Callable[[str], _W], msg: T.Any) -> _W:  #167 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, getMessageRender), (lambda render: func(render(msg))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_translated)  #167 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def setTitleI(msg: T.Any) -> WidgetFor[T.Any, Unit]:  #171 (line in Coconut source)
    """
    setTitleI :: (MonadWidget m, RenderMessage (HandlerSite m) msg) => msg -> m ()
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_translated)(setTitle, msg)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTitleI)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def setDescription(description: str) -> WidgetFor[T.Any, Unit]:  #178 (line in Coconut source)
    """
    setDescription :: MonadWidget m => Text -> m ()
    -- adds a description. setDescriptionIdemp replaces the one before.
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_add_head)(shamlet("<meta name=description content=#{x}>", x=description))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDescription)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def setDescriptionI(msg: T.Any) -> WidgetFor[T.Any, Unit]:  #186 (line in Coconut source)
    """
    setDescriptionI :: (MonadWidget m, RenderMessage (HandlerSite m) msg) => msg -> m ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_translated)(setDescription, msg)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDescriptionI)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def setDescriptionIdemp(description: str) -> WidgetFor[T.Any, Unit]:  #193 (line in Coconut source)
    """
    setDescriptionIdemp :: MonadWidget m => Text -> m ()
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_tell)(_coconut.operator.methodcaller("_replace", gwdDescription=Just(description)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDescriptionIdemp)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def setDescriptionIdempI(msg: T.Any) -> WidgetFor[T.Any, Unit]:  #200 (line in Coconut source)
    """
    setDescriptionIdempI :: (MonadWidget m, RenderMessage (HandlerSite m) msg) => msg -> m ()
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_translated)(setDescriptionIdemp, msg)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDescriptionIdempI)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def setOGType(kind: str) -> WidgetFor[T.Any, Unit]:  #207 (line in Coconut source)
    """
    setOGType :: MonadWidget m => Text -> m ()
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(_add_head)(shamlet('<meta property="og:type" content=#{x}>', x=kind))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOGType)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def setOGImage(url: str) -> WidgetFor[T.Any, Unit]:  #214 (line in Coconut source)
    """
    setOGImage :: MonadWidget m => Text -> m ()
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(_add_head)(shamlet('<meta property="og:image" content=#{x}>', x=url))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOGImage)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _add_stylesheet(where_: Location[T.Any], attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _W:  #221 (line in Coconut source)
    return _coconut_tail_call_of(_tell)(lambda data_: data_._replace(  #222 (line in Coconut source)
        gwdStylesheets=[*data_.gwdStylesheets, Stylesheet(where_, tuple(attrs))]))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_stylesheet)  #221 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def addStylesheet(route: T.Any) -> WidgetFor[T.Any, Unit]:  #227 (line in Coconut source)
    """
    addStylesheet :: MonadWidget m => Route (HandlerSite m) -> m ()
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(_add_stylesheet)(Local(route), ())  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addStylesheet)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def addStylesheetAttrs(route: T.Any, attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> WidgetFor[T.Any, Unit]:  #234 (line in Coconut source)
    """
    addStylesheetAttrs :: MonadWidget m => Route (HandlerSite m) -> [(Text, Text)] -> m ()
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_add_stylesheet)(Local(route), attrs)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addStylesheetAttrs)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def addStylesheetRemote(url: str) -> WidgetFor[T.Any, Unit]:  #241 (line in Coconut source)
    """
    addStylesheetRemote :: MonadWidget m => Text -> m ()
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_add_stylesheet)(Remote(url), ())  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addStylesheetRemote)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def addStylesheetRemoteAttrs(url: str, attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> WidgetFor[T.Any, Unit]:  #248 (line in Coconut source)
    """
    addStylesheetRemoteAttrs :: MonadWidget m => Text -> [(Text, Text)] -> m ()
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_add_stylesheet)(Remote(url), attrs)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addStylesheetRemoteAttrs)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def addStylesheetEither(where_: Either[T.Any, str]) -> WidgetFor[T.Any, Unit]:  #255 (line in Coconut source)
    """
    addStylesheetEither :: MonadWidget m => Either (Route (HandlerSite m)) Text -> m ()
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(either)(addStylesheet, addStylesheetRemote, where_)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addStylesheetEither)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _add_script(where_: Location[T.Any], attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> _W:  #262 (line in Coconut source)
    return _coconut_tail_call_of(_tell)(lambda data_: data_._replace(  #263 (line in Coconut source)
        gwdScripts=[*data_.gwdScripts, Script(where_, tuple(attrs))]))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_script)  #262 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def addScript(route: T.Any) -> WidgetFor[T.Any, Unit]:  #268 (line in Coconut source)
    """
    addScript :: MonadWidget m => Route (HandlerSite m) -> m ()
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(_add_script)(Local(route), ())  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScript)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def addScriptAttrs(route: T.Any, attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> WidgetFor[T.Any, Unit]:  #275 (line in Coconut source)
    """
    addScriptAttrs :: MonadWidget m => Route (HandlerSite m) -> [(Text, Text)] -> m ()
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_add_script)(Local(route), attrs)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScriptAttrs)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def addScriptRemote(url: str) -> WidgetFor[T.Any, Unit]:  #282 (line in Coconut source)
    """
    addScriptRemote :: MonadWidget m => Text -> m ()
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_add_script)(Remote(url), ())  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScriptRemote)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def addScriptRemoteAttrs(url: str, attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> WidgetFor[T.Any, Unit]:  #289 (line in Coconut source)
    """
    addScriptRemoteAttrs :: MonadWidget m => Text -> [(Text, Text)] -> m ()
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_add_script)(Remote(url), attrs)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScriptRemoteAttrs)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def addScriptEither(where_: Either[T.Any, str]) -> WidgetFor[T.Any, Unit]:  #296 (line in Coconut source)
    """
    addScriptEither :: MonadWidget m => Either (Route (HandlerSite m)) Text -> m ()
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(either)(addScript, addScriptRemote, where_)  #300 (line in Coconut source)


# Templates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addScriptEither)  #296 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _all_in_order(parts: _coconut.typing.Sequence[T.Any]) -> _W:  #306 (line in Coconut source)
    """The parts of a template, with HTML that's next to each other put together."""  #307 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(  #308 (line in Coconut source)
        toWidget, [  #309 (line in Coconut source)
            x  #311 (line in Coconut source)
            for is_html, group in _groupby(parts, key=(_coconut_complex_partial(isinstance, {1: MarkupM}, 2, ())))  #312 (line in Coconut source)
            for x in ([mconcat([*group,]),] if is_html else group)])  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_in_order)  #306 (line in Coconut source)


@do  #318 (line in Coconut source)
@_coconut_lazy_annotated  #319 (line in Coconut source)
async def _with_env(make: _coconut.typing.Callable[[Env], _coconut.typing.Sequence[T.Any]]) -> _W:  #319 (line in Coconut source)
    render = await getUrlRenderParams  #320 (line in Coconut source)
    translate = await getMessageRender  #321 (line in Coconut source)
    return _all_in_order(make(Env(Just(render), Just(lambda msg: toHtml(translate(msg))))))  #322 (line in Coconut source)


#: -- HamletRules for a widget, whose parts are lists until they're all there

_rules = HamletRules(  #326 (line in Coconut source)
    lambda html: [html,],  #327 (line in Coconut source)
    lambda make: liftWidget(_with_env(make)),  #328 (line in Coconut source)
    lambda _, x: [x,],  #329 (line in Coconut source)
    lambda parts: [x for part in parts for x in part])  #330 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def whamlet(s: str, /, *scopes: Scope, **names: T.Any) -> WidgetFor[T.Any, Unit]:  #334 (line in Coconut source)
    """
    whamlet :: QuasiQuoter
    -- a template (see Text.Hamlet) for a widget, where ^{x} is toWidget(x)
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(_rules, defaultHamletSettings, s, *scopes, **names)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whamlet)  #334 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def whamletFile(  #342 (line in Coconut source)
    path: str, /,  #343 (line in Coconut source)
    *scopes: Scope,  #345 (line in Coconut source)
    **names: T.Any  #346 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #347 (line in Coconut source)
    """
    whamletFile :: FilePath -> Q Exp
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(whamletFileWithSettings)(defaultHamletSettings, path, *scopes, **names)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whamletFile)  #342 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def whamletFileWithSettings(  #354 (line in Coconut source)
    settings: HamletSettings,  #355 (line in Coconut source)
    path: str, /,  #356 (line in Coconut source)
    *scopes: Scope,  #358 (line in Coconut source)
    **names: T.Any  #359 (line in Coconut source)
    ) -> WidgetFor[T.Any, Unit]:  #360 (line in Coconut source)
    """
    whamletFileWithSettings :: HamletSettings -> FilePath -> Q Exp
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(_rules, settings, path, *scopes, **names)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whamletFileWithSettings)  #354 (line in Coconut source)


@inHandler  #367 (line in Coconut source)
@do  #368 (line in Coconut source)
@_coconut_lazy_annotated  #369 (line in Coconut source)
async def ihamletToHtml(  #369 (line in Coconut source)
    template: HtmlUrlI18n[T.Any, T.Any]  #370 (line in Coconut source)
    ) -> HandlerFor[T.Any, Html]:  #371 (line in Coconut source)
    """
    ihamletToHtml ::
        (MonadHandler m, RenderMessage (HandlerSite m) message)
        => HtmlUrlI18n message (Route (HandlerSite m)) -> m Html
    """  #376 (line in Coconut source)
    render = await getUrlRenderParams  #377 (line in Coconut source)
    translate = await getMessageRender  #378 (line in Coconut source)
    return HandlerFor.__pure__(template(lambda msg: toHtml(translate(msg)), render))  #379 (line in Coconut source)



ihamletToRepHtml = ihamletToHtml  #382 (line in Coconut source)


__all__ = [  #385 (line in Coconut source)
    "addScript",  #386 (line in Coconut source)
    "addScriptAttrs",  #387 (line in Coconut source)
    "addScriptEither",  #388 (line in Coconut source)
    "addScriptRemote",  #389 (line in Coconut source)
    "addScriptRemoteAttrs",  #390 (line in Coconut source)
    "addStylesheet",  #391 (line in Coconut source)
    "addStylesheetAttrs",  #392 (line in Coconut source)
    "addStylesheetEither",  #393 (line in Coconut source)
    "addStylesheetRemote",  #394 (line in Coconut source)
    "addStylesheetRemoteAttrs",  #395 (line in Coconut source)
    "CssBuilder",  #396 (line in Coconut source)
    "handlerToWidget",  #397 (line in Coconut source)
    "ihamletToHtml",  #398 (line in Coconut source)
    "ihamletToRepHtml",  #399 (line in Coconut source)
    "PageContent",  #400 (line in Coconut source)
    "setDescription",  #401 (line in Coconut source)
    "setDescriptionI",  #402 (line in Coconut source)
    "setDescriptionIdemp",  #403 (line in Coconut source)
    "setDescriptionIdempI",  #404 (line in Coconut source)
    "setOGImage",  #405 (line in Coconut source)
    "setOGType",  #406 (line in Coconut source)
    "setTitle",  #407 (line in Coconut source)
    "setTitleI",  #408 (line in Coconut source)
    "toWidget",  #409 (line in Coconut source)
    "toWidgetBody",  #410 (line in Coconut source)
    "toWidgetHead",  #411 (line in Coconut source)
    "toWidgetMedia",  #412 (line in Coconut source)
    "whamlet",  #413 (line in Coconut source)
    "whamletFile",  #414 (line in Coconut source)
    "whamletFileWithSettings",  #415 (line in Coconut source)
    "WidgetFor"]  #416 (line in Coconut source)
