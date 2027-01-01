#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94005fcd

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Text/Digestive/Lucid/Html5.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Digestive.Lucid.Html5 (the digestive-functors-lucid package): the
elements of a form's page, in Lucid's HTML.

    def page(view: View[Html[Unit]]) -> Html[Unit] = form(view, "/users", mconcat([
        label("name", view, "Name: "),
        inputText("name", view),
        errorList("name", view),
        inputSubmit("Save"),
    ]))

The view's errors and choices are shown as HTML, or as text if they're strs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #18 (line in Coconut source)
from prelude.base.show import show  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.Lucid.Base import HtmlT  #21 (line in Coconut source)
from prelude.Lucid.Base import asHtmlT  #21 (line in Coconut source)
from prelude.Lucid.Base import toHtml  #21 (line in Coconut source)
from prelude.Lucid.Html5 import action_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import br_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import checked_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import class_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import cols_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import enctype_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import for_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import form_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import id_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import input_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import label_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import li_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import method_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import name_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import optgroup_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import option_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import rows_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import select_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import selected_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import textarea_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import type_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import ul_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import value_  #22 (line in Coconut source)
from prelude.Lucid.Html5 import label_ as _label_attribute  #47 (line in Coconut source)
from prelude.Text.Digestive.View import View  #48 (line in Coconut source)
from prelude.Text.Digestive.View import absoluteRef  #48 (line in Coconut source)
from prelude.Text.Digestive.View import childErrors  #48 (line in Coconut source)
from prelude.Text.Digestive.View import errors  #48 (line in Coconut source)
from prelude.Text.Digestive.View import fieldInputBool  #48 (line in Coconut source)
from prelude.Text.Digestive.View import fieldInputChoice  #48 (line in Coconut source)
from prelude.Text.Digestive.View import fieldInputChoiceGroup  #48 (line in Coconut source)
from prelude.Text.Digestive.View import fieldInputText  #48 (line in Coconut source)
from prelude.Text.Digestive.View import viewEncType  #48 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    _Html = _coconut.TypeAliasType("_Html", 'HtmlT[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _Html = _coconut_type_alias('_Html', 'HtmlT[T.Any, T.Any]', _coconut.globals())  #53 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #56 (line in Coconut source)

def ifSingleton(b: bool, x: _coconut_typevar_A_0) -> T.List[_coconut_typevar_A_0]:  #56 (line in Coconut source)
    """
    ifSingleton :: Bool -> a -> [a]
    """  #59 (line in Coconut source)
    return [x,] if b else []  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifSingleton)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _all(parts: _coconut.typing.Iterable[T.Any]) -> _Html:  #63 (line in Coconut source)
    return _coconut_tail_call_of(asHtmlT)(reduce((_coconut_op_U3c_U3e), map(toHtml, parts), mempty))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #63 (line in Coconut source)


def _named(ref: str, view: View[T.Any]) -> T.List[T.Any]:  #66 (line in Coconut source)
    _coconut_where_name_0 = absoluteRef(ref, view)  #68 (line in Coconut source)


    return [id_(_coconut_where_name_0), name_(_coconut_where_name_0)]  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #66 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def inputWithType(  #71 (line in Coconut source)
    kind: str,  #72 (line in Coconut source)
    attributes: _coconut.typing.Sequence[T.Any],  #73 (line in Coconut source)
    ref: str,  #74 (line in Coconut source)
    view: View[T.Any]  #75 (line in Coconut source)
    ) -> _Html:  #76 (line in Coconut source)
    """
    inputWithType :: Monad m => Text -> [Attribute] -> Text -> View v -> HtmlT m ()
    -- for HTML's other types: inputWithType("email", [], "mail", view)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(input_)([  #81 (line in Coconut source)
        type_(kind),  #82 (line in Coconut source)
        *_named(ref, view),  #83 (line in Coconut source)
        value_(fieldInputText(ref, view)),  #84 (line in Coconut source)
        *attributes])  #85 (line in Coconut source)


#: inputText :: Monad m => Text -> View v -> HtmlT m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputWithType)  #71 (line in Coconut source)


inputText: _coconut.typing.Callable[[str, View[T.Any]], _Html] = _coconut_partial(inputWithType, "text", [])  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)

#: inputPassword :: Monad m => Text -> View v -> HtmlT m ()
inputPassword: _coconut.typing.Callable[[str, View[T.Any]], _Html] = _coconut_partial(inputWithType, "password", [])  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)

#: inputHidden :: Monad m => Text -> View v -> HtmlT m ()
inputHidden: _coconut.typing.Callable[[str, View[T.Any]], _Html] = _coconut_partial(inputWithType, "hidden", [])  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def inputTextArea(  #99 (line in Coconut source)
    rows: Maybe[int],  #100 (line in Coconut source)
    cols: Maybe[int],  #101 (line in Coconut source)
    ref: str,  #102 (line in Coconut source)
    view: View[T.Any]  #103 (line in Coconut source)
    ) -> _Html:  #104 (line in Coconut source)
    """
    inputTextArea :: Monad m => Maybe Int -> Maybe Int -> Text -> View (HtmlT m ()) -> HtmlT m ()
    -- (what's in it is escaped, which it isn't in Haskell, where someone could
    --  put a script in there)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(textarea_)(  #110 (line in Coconut source)
        _named(ref, view) + [  #111 (line in Coconut source)
            attribute(show(n.x))  #112 (line in Coconut source)
            for attribute, n in [(rows_, rows), (cols_, cols)]  #113 (line in Coconut source)
            if (isinstance)(n, Just)],  #114 (line in Coconut source)
        fieldInputText(ref, view))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputTextArea)  #99 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    _Item = _coconut.TypeAliasType("_Item", '(_coconut.typing.Tuple[str, T.Any, bool])')  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    _Item = _coconut_type_alias('_Item', '(_coconut.typing.Tuple[str, T.Any, bool])', _coconut.globals())  #120 (line in Coconut source)



@_coconut_tco  #123 (line in Coconut source)
def _option(name: str, item: _Item) -> _Html:  #123 (line in Coconut source)
    _coconut_where_i_0, _coconut_where_shown_0, _coconut_where_chosen_0 = item  #127 (line in Coconut source)


    return _coconut_tail_call_of(option_)(  #124 (line in Coconut source)
        [value_(f"{name}.{_coconut_where_i_0}"), *ifSingleton(_coconut_where_chosen_0, selected_("selected"))], _coconut_where_shown_0)  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def inputSelect(ref: str, view: View[T.Any]) -> _Html:  #130 (line in Coconut source)
    """
    inputSelect :: Monad m => Text -> View (HtmlT m ()) -> HtmlT m ()
    -- a choice as a list to choose from
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(inputSelectWith)([], ref, view)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputSelect)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def inputSelectWith(attributes: _coconut.typing.Sequence[T.Any], ref: str, view: View[T.Any]) -> _Html:  #138 (line in Coconut source)
    """
    -- inputSelect with attributes, such as multiple_("multiple") for a
    --  choiceMultiple (which isn't in Haskell)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(select_)(  #143 (line in Coconut source)
        [*_named(ref, view), *attributes],  #144 (line in Coconut source)
        _all((_coconut_complex_partial(map, {1: fieldInputChoice(ref, view)}, 2, ()))(_coconut_partial(_option, absoluteRef(ref, view)))))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputSelectWith)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def inputSelectGroup(ref: str, view: View[T.Any]) -> _Html:  #149 (line in Coconut source)
    """
    inputSelectGroup :: Monad m => Text -> View (HtmlT m ()) -> HtmlT m ()
    -- the same with groups that have names
    """  #153 (line in Coconut source)
    _coconut_where_name_1 = absoluteRef(ref, view)  #158 (line in Coconut source)


    return _coconut_tail_call_of(select_)(_named(ref, view), _all([  #154 (line in Coconut source)
        optgroup_([_label_attribute(group),], _all(map(_coconut_partial(_option, _coconut_where_name_1), items)))  #155 (line in Coconut source)
        for group, items in fieldInputChoiceGroup(ref, view)]))  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputSelectGroup)  #149 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def inputRadio(breaks: bool, ref: str, view: View[T.Any]) -> _Html:  #161 (line in Coconut source)
    """
    inputRadio :: Monad m => Bool -> Text -> View (HtmlT m ()) -> HtmlT m ()
    -- a choice as buttons with labels, each on a line of its own if breaks
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_all)([  #166 (line in Coconut source)
        _radio(breaks, absoluteRef(ref, view), item)  #167 (line in Coconut source)
        for item in fieldInputChoice(ref, view)])  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputRadio)  #161 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _radio(breaks: bool, name: str, item: _Item) -> _Html:  #172 (line in Coconut source)
    _coconut_where_i_1, _coconut_where_shown_1, _coconut_where_chosen_1 = item  #184 (line in Coconut source)
    _coconut_where_value_0 = f"{name}.{_coconut_where_i_1}"  #185 (line in Coconut source)


    return _coconut_tail_call_of(_all)([  #173 (line in Coconut source)
        input_([  #174 (line in Coconut source)
            type_("radio"),  #175 (line in Coconut source)
            value_(_coconut_where_value_0),  #176 (line in Coconut source)
            id_(_coconut_where_value_0),  #177 (line in Coconut source)
            name_(name),  #178 (line in Coconut source)
            *ifSingleton(_coconut_where_chosen_1, checked_)]),  #179 (line in Coconut source)
        label_([for_(_coconut_where_value_0),], _coconut_where_shown_1),  #181 (line in Coconut source)
        *ifSingleton(breaks, br_([]))])  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_radio)  #172 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def inputCheckbox(ref: str, view: View[T.Any]) -> _Html:  #188 (line in Coconut source)
    """
    inputCheckbox :: Monad m => Text -> View (HtmlT m ()) -> HtmlT m ()
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(input_)([  #192 (line in Coconut source)
        type_("checkbox"),  #193 (line in Coconut source)
        *_named(ref, view),  #194 (line in Coconut source)
        *ifSingleton(fieldInputBool(ref, view), checked_)])  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputCheckbox)  #188 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def inputFile(ref: str, view: View[T.Any]) -> _Html:  #199 (line in Coconut source)
    """
    inputFile :: Monad m => Text -> View (HtmlT m ()) -> HtmlT m ()
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(input_)([type_("file"), *_named(ref, view)])  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputFile)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def inputSubmit(value: str) -> _Html:  #206 (line in Coconut source)
    """
    inputSubmit :: Monad m => Text -> HtmlT m ()
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(input_)([type_("submit"), value_(value)])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputSubmit)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def label(ref: str, view: View[T.Any], shown: T.Any) -> _Html:  #213 (line in Coconut source)
    """
    label :: Monad m => Text -> View v -> HtmlT m () -> HtmlT m ()
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(label_)([for_(absoluteRef(ref, view)),], shown)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def form(view: View[T.Any], action: str, inside: T.Any) -> _Html:  #220 (line in Coconut source)
    """
    form :: Monad m => View (HtmlT m ()) -> Text -> HtmlT m () -> HtmlT m ()
    -- the form itself, with what's in it, which is sent to action
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(form_)(  #225 (line in Coconut source)
        [method_("POST"), enctype_(show(viewEncType(view))), action_(action)], inside)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(form)  #220 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def errorList(ref: str, view: View[T.Any]) -> _Html:  #230 (line in Coconut source)
    """
    errorList :: Monad m => Text -> View (HtmlT m ()) -> HtmlT m ()
    -- what's wrong with a part of the form, or nothing
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(_listed)(errors(ref, view))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorList)  #230 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def childErrorList(ref: str, view: View[T.Any]) -> _Html:  #238 (line in Coconut source)
    """
    childErrorList :: Monad m => Text -> View (HtmlT m ()) -> HtmlT m ()
    -- also with what's wrong with what's in it; "" is the whole form
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_listed)(childErrors(ref, view))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(childErrorList)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _listed(errs: T.List[T.Any]) -> _Html:  #246 (line in Coconut source)
    if errs:  #250 (line in Coconut source)
        return _coconut_tail_call_of(ul_)(  #247 (line in Coconut source)
            [class_("digestive-functors-error-list"),],  #248 (line in Coconut source)
            _all([li_([class_("digestive-functors-error"),], err) for err in errs]))  #249 (line in Coconut source)
    return _coconut_tail_call_of(_all)([])  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #246 (line in Coconut source)


__all__ = [  #253 (line in Coconut source)
    "ifSingleton",  #254 (line in Coconut source)
    "inputWithType",  #255 (line in Coconut source)
    "inputText",  #256 (line in Coconut source)
    "inputPassword",  #257 (line in Coconut source)
    "inputHidden",  #258 (line in Coconut source)
    "inputTextArea",  #259 (line in Coconut source)
    "inputSelect",  #260 (line in Coconut source)
    "inputSelectWith",  #261 (line in Coconut source)
    "inputSelectGroup",  #262 (line in Coconut source)
    "inputRadio",  #263 (line in Coconut source)
    "inputCheckbox",  #264 (line in Coconut source)
    "inputFile",  #265 (line in Coconut source)
    "inputSubmit",  #266 (line in Coconut source)
    "label",  #267 (line in Coconut source)
    "form",  #268 (line in Coconut source)
    "errorList",  #269 (line in Coconut source)
    "childErrorList"]  #270 (line in Coconut source)
