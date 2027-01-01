#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc1d61c9

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/Hamlet/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Hamlet (the shakespeare package): HTML templates, where indentation says
what's inside of what, so there are no closing tags.

    page = hamlet(
        '''
$doctype 5
<html>
    <head>
        <title>#{title} - My site
    <body>
        <h1 .big #top>#{title}
        $if null people
            <p>Nobody is here.
        $else
            <ul>
                $forall person <- people
                    <li :isAdmin person:.admin>
                        <a href=@{Person (personId person)}>#{name person}
        ^{footer}
''',
        locals(),
        globals(),
    )
    renderHtml(page(render_url))

#{x} puts in a value, escaped; @{url} a URL, which a function that's given to
the template later turns into text, and @?{(url, query)} one with a query;
^{template} another template; and *{attributes} a tag's attributes. Besides
$if, $elseif, $else, and $forall, there are $maybe x <- y (with $nothing),
$with x <- y, $case x (with $of pattern), and $component. Attributes can depend
on a condition between colons, and .a and #b are short for class=a and id=b. A
line that starts with a backslash can have spaces at its start, and one that
ends with a # can at its end.

prelude.Text.Shakespeare.Base says what expressions can be, and how a template
gets its names: in Haskell it can use any that the code around it can, and here
it's given them, as keyword arguments or in dicts such as locals(). The functions
here are templates of different types:

    shamlet   Html                                 without URLs
    hamlet    HtmlUrl url = Render url -> Html
    ihamlet   HtmlUrlI18n msg url                  with messages, _{msg}, as well
    xhamlet   like hamlet, but for XHTML (and xshamlet, ixhamlet)

Those that end in File read the template from a file right away, and those that
end in FileReload read it each time that it's rendered, to work on one while a
server is running.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #51 (line in Coconut source)
    import typing as T  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    try:  #51 (line in Coconut source)
        T = _coconut.typing  #51 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #51 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #51 (line in Coconut source)

from prelude.base.classes import pure  #53 (line in Coconut source)
from prelude.base.classes import seqM  #53 (line in Coconut source)
from prelude.base.foldable import toList  #54 (line in Coconut source)
from prelude.base.instances import defines  #55 (line in Coconut source)
from prelude.base.instances import method  #55 (line in Coconut source)
from prelude.base.instances import noInstance  #55 (line in Coconut source)
from prelude.base.types import Either  #56 (line in Coconut source)
from prelude.base.types import Just  #56 (line in Coconut source)
from prelude.base.types import Left  #56 (line in Coconut source)
from prelude.base.types import Maybe  #56 (line in Coconut source)
from prelude.base.types import Nothing  #56 (line in Coconut source)
from prelude.base.types import nothing  #56 (line in Coconut source)
from prelude.base.types import Right  #56 (line in Coconut source)
from prelude.base.types import error  #56 (line in Coconut source)
from prelude.base.types import maybe  #56 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #67 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #68 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedString  #68 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #68 (line in Coconut source)
from prelude.Text.Hamlet.Parse import AlwaysNewlines  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import BindAs  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import BindConstr  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import Binding  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import BindList  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import BindRecord  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import BindTuple  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import BindVar  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import CloseInside  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import CloseSeparate  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import CloseStyle  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import Content  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import ContentAttrs  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import ContentEmbed  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import ContentMsg  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import ContentRaw  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import ContentUrl  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import ContentVar  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DataConstr  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DCQualified  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DCUnqualified  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DefaultNewlineStyle  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import defaultHamletSettings  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import Doc  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DocCase  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DocComponent  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DocCond  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DocContent  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DocForall  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DocMaybe  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import DocWith  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import HamletSettings  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import NewlinesText  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import NewlineStyle  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import NoClose  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import NoNewlines  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import parseDoc  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import specialOrIdent  #73 (line in Coconut source)
from prelude.Text.Hamlet.Parse import xhtmlHamletSettings  #73 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #114 (line in Coconut source)
from prelude.Text.Shakespeare.Base import derefValue  #114 (line in Coconut source)
from prelude.Text.Shakespeare.Base import extended  #114 (line in Coconut source)
from prelude.Text.Shakespeare.Base import lookup_module  #114 (line in Coconut source)
from prelude.Text.Shakespeare.Base import lookup_name  #114 (line in Coconut source)
from prelude.Text.Shakespeare.Base import make_scope  #114 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #114 (line in Coconut source)
from prelude.util import field_names  #123 (line in Coconut source)
from prelude.util import of  #123 (line in Coconut source)


#: type Render url = url -> [(Text, Text)] -> Text
_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #127 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    Render = _coconut.TypeAliasType("Render", '_coconut.typing.Callable[[_coconut_typevar_U_0, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]], str]', type_params=(_coconut_typevar_U_0,))  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    Render = _coconut_type_alias('Render', '_coconut.typing.Callable[[_coconut_typevar_U_0, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]], str]', _coconut.globals(), None, None, (_coconut_typevar_U_0,))  #127 (line in Coconut source)

#: type Translate msg = msg -> Html
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #129 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    Translate = _coconut.TypeAliasType("Translate", '_coconut.typing.Callable[[_coconut_typevar_M_0], Html]', type_params=(_coconut_typevar_M_0,))  # type: _coconut.typing.TypeAlias  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    Translate = _coconut_type_alias('Translate', '_coconut.typing.Callable[[_coconut_typevar_M_0], Html]', _coconut.globals(), None, None, (_coconut_typevar_M_0,))  #129 (line in Coconut source)

#: type HtmlUrl url = Render url -> Html
_coconut_typevar_U_1 = _coconut.typing.TypeVar("_coconut_typevar_U_1", infer_variance=True)  #131 (line in Coconut source)
if TYPE_CHECKING:  #131 (line in Coconut source)
    HtmlUrl = _coconut.TypeAliasType("HtmlUrl", '_coconut.typing.Callable[[Render[_coconut_typevar_U_1]], Html]', type_params=(_coconut_typevar_U_1,))  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    HtmlUrl = _coconut_type_alias('HtmlUrl', '_coconut.typing.Callable[[Render[_coconut_typevar_U_1]], Html]', _coconut.globals(), None, None, (_coconut_typevar_U_1,))  #131 (line in Coconut source)

#: type HtmlUrlI18n msg url = Translate msg -> Render url -> Html
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #133 (line in Coconut source)
_coconut_typevar_U_2 = _coconut.typing.TypeVar("_coconut_typevar_U_2", infer_variance=True)  #133 (line in Coconut source)
if TYPE_CHECKING:  #133 (line in Coconut source)
    HtmlUrlI18n = _coconut.TypeAliasType("HtmlUrlI18n", '_coconut.typing.Callable[[Translate[_coconut_typevar_M_1], Render[_coconut_typevar_U_2]], Html]', type_params=(_coconut_typevar_M_1, _coconut_typevar_U_2,))  # type: _coconut.typing.TypeAlias  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    HtmlUrlI18n = _coconut_type_alias('HtmlUrlI18n', '_coconut.typing.Callable[[Translate[_coconut_typevar_M_1], Render[_coconut_typevar_U_2]], Html]', _coconut.globals(), None, None, (_coconut_typevar_M_1, _coconut_typevar_U_2,))  #133 (line in Coconut source)



# Attributes:


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def toAttributes(x: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #139 (line in Coconut source)
        """
    toAttributes :: ToAttributes a => a -> [(Text, Text)]
    -- of a pair, or any number of them in a list or a dict
    """  #139 (line in Coconut source)

        _coconut_case_x_0 = x  #145 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toAttributes__"):  #145 (line in Coconut source)
            return method(_coconut_case_x_0, "__toAttributes__")()  #145 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #146 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 2 and _coconut.bool():  #146 (line in Coconut source)
            k = v = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_case_item_0 = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #146 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #146 (line in Coconut source)
            _coconut_case_item_1 = x[1]  # pyright: ignore[reportGeneralTypeIssues]  #146 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, str)  #146 (line in Coconut source)
            return [(k, v),]  #146 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #147 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #147 (line in Coconut source)
            d = _coconut_sentinel  #147 (line in Coconut source)
            return list(d.items())  #147 (line in Coconut source)
        _coconut_case_item_2 = x  #148 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(T.Iterable, _coconut.typing.cast(T.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
        if _coconut.bool():  #148 (line in Coconut source)
            xs = _coconut_sentinel  #148 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #148 (line in Coconut source)
            if not (_coconut.isinstance)(xs, str):  #148 (line in Coconut source)
                return list(xs)  #148 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #149 (line in Coconut source)
        return noInstance("ToAttributes", _coconut_case_x_1)  #149 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #139 (line in Coconut source)
    def toAttributes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """
    toAttributes :: ToAttributes a => a -> [(Text, Text)]
    -- of a pair, or any number of them in a list or a dict
    """  #139 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #139 (line in Coconut source)
        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)
                if (defines)(x, "__toAttributes__"):  #145 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toAttributes__"))()  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    _coconut_match_check_0 = False  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #146 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and ((_coconut.isinstance)(_coconut_match_temp_1[0], str)):  #146 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_1[0]  #146 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1[1], str):  #146 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[1]  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                k = _coconut_match_set_name_k  #146 (line in Coconut source)
                v = _coconut_match_set_name_v  #146 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #146 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((k `isinstance` str, v `isinstance` str))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)

                return [(k, v),]  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #147 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, T.Mapping):  #147 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_2  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                d = _coconut_match_set_name_d  #147 (line in Coconut source)

                return list(d.items())  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #148 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, T.Iterable):  #148 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_3  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #148 (line in Coconut source)
                if not (_coconut.isinstance)(xs, str):  #148 (line in Coconut source)

                    return list(xs)  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut_match_check_0 = False  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToAttributes", x)  #149 (line in Coconut source)



        if _coconut_match_check_0 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toAttributes', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




@_coconut_tco  #152 (line in Coconut source)
def attrsToHtml(attributes: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> Html:  #152 (line in Coconut source)
    """
    attrsToHtml :: [(Text, Text)] -> Html
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(toHtml)([  #156 (line in Coconut source)
            preEscapedString(f' {k}="').__mappend__(v).__mappend__(preEscapedString('"'))  #158 (line in Coconut source)
            for k, v in attributes])  #159 (line in Coconut source)


# What makes one type of template different from another:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrsToHtml)  #152 (line in Coconut source)


class Env(_coconut.NamedTuple("Env", [("urlRender", 'Maybe[Render[T.Any]]'), ("msgRender", 'Maybe[Translate[T.Any]]')])):  #167 (line in Coconut source)
    """
    data Env = Env
        { urlRender :: Maybe (Render url)
        , msgRender :: Maybe (Translate msg)
        }
    -- what a template can use to render URLs and messages
    """  #174 (line in Coconut source)


    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('urlRender', 'msgRender')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        urlRender: Maybe[Render[T.Any]]  #167 (line in Coconut source)
        msgRender: Maybe[Translate[T.Any]]  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (urlRender, msgRender,) = _coconut.data_field_getters(2)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('urlRender', 'msgRender'))  #167 (line in Coconut source)

class HamletRules(_coconut.NamedTuple("HamletRules", [("hrFromHtml", '_coconut.typing.Callable[[Html], T.Any]'), ("hrWithEnv", '_coconut.typing.Callable[[_coconut.typing.Callable[[Env], T.Any]], T.Any]'), ("hrEmbed", '_coconut.typing.Callable[[Env, T.Any], T.Any]')])):  #177 (line in Coconut source)
    """
    data HamletRules = HamletRules
        { hrFromHtml :: Html -> m ()
        , hrWithEnv :: (Env -> m ()) -> template
        , hrEmbed :: Env -> template -> m ()
        }
    -- how to make a type of template: m is a monad that has HTML in it, such
    --  as Html itself. (In Haskell, these are the code that does this.)
    """  #190 (line in Coconut source)


    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('hrFromHtml', 'hrWithEnv', 'hrEmbed')  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        hrFromHtml: _coconut.typing.Callable[[Html], T.Any]  #177 (line in Coconut source)
        hrWithEnv: _coconut.typing.Callable[[_coconut.typing.Callable[[Env], T.Any]], T.Any]  #177 (line in Coconut source)
        hrEmbed: _coconut.typing.Callable[[Env, T.Any], T.Any]  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hrFromHtml, hrWithEnv, hrEmbed,) = _coconut.data_field_getters(3)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hrFromHtml', 'hrWithEnv', 'hrEmbed'))  #177 (line in Coconut source)

_no_env = Env(nothing, nothing)  #193 (line in Coconut source)


#: htmlRules :: HamletRules
#: -- for Html
htmlRules = HamletRules(ident, lambda f: f(_no_env), lambda _, html: toHtml(html))  #198 (line in Coconut source)

#: hamletRules :: HamletRules
#: -- for HtmlUrl
hamletRules = HamletRules(  #202 (line in Coconut source)
    ident,  #203 (line in Coconut source)
    lambda f: lambda render: f(Env(Just(render), nothing)),  #204 (line in Coconut source)
    lambda env, template: template(env.urlRender.x))  #205 (line in Coconut source)

#: ihamletRules :: HamletRules
#: -- for HtmlUrlI18n
ihamletRules = HamletRules(  #210 (line in Coconut source)
    ident,  #211 (line in Coconut source)
    lambda f: lambda translate, render: f(Env(Just(render), Just(translate))),  #212 (line in Coconut source)
    lambda env, template: template(env.msgRender.x, env.urlRender.x))  #213 (line in Coconut source)


# Running templates:


class _Run(_coconut.NamedTuple("_Run", [("rules", 'HamletRules'), ("env", 'Env')])):  #220 (line in Coconut source)
    """How a template is being run."""  #221 (line in Coconut source)


    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('rules', 'env')  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        rules: HamletRules  #220 (line in Coconut source)
        env: Env  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rules, env,) = _coconut.data_field_getters(2)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rules', 'env'))  #220 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def _run_docs(run: _Run, scope: Scope, docs: _coconut.typing.Sequence[Doc]) -> T.Any:  #224 (line in Coconut source)
    _coconut_where_results_0 = [_run_doc(run, scope, doc) for doc in docs]  #226 (line in Coconut source)


    if _coconut_where_results_0:  #225 (line in Coconut source)
        return reduce(seqM, _coconut_where_results_0)  #225 (line in Coconut source)
    return _coconut_tail_call_of(run.rules.hrFromHtml)(toHtml(""))  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_docs)  #224 (line in Coconut source)


if TYPE_CHECKING:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def _run_doc(run: _Run, scope: Scope, doc: Doc) -> T.Any:  #229 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #229 (line in Coconut source)
            if _coconut.isinstance(doc, _coconut.unhandled_data_type(DocContent, 1)[0] or DocContent) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocForall, 3)[0] or DocForall) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocWith, 2)[0] or DocWith) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocMaybe, 4)[0] or DocMaybe) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocCond, 2)[0] or DocCond) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocCase, 2)[0] or DocCase):  #229 (line in Coconut source)
                pass  #229 (line in Coconut source)
            elif _coconut.isinstance(doc, _coconut.unhandled_data_type(DocComponent, 3)[0] or DocComponent):  #229 (line in Coconut source)
                _coconut.match_unhandled(doc)  #229 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #229 (line in Coconut source)
                    pass  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #229 (line in Coconut source)
            else:  #229 (line in Coconut source)
                _coconut.match_must_be_total(doc)  #229 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, DocContent, 'DocContent', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DocForall, 'DocForall', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, DocWith, 'DocWith', 2)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, DocComponent, 'DocComponent', 3)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, DocComponent, 'DocComponent', 3)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, DocMaybe, 'DocMaybe', 4)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, DocCond, 'DocCond', 2)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, DocCase, 'DocCase', 2)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        if _coconut.isinstance(doc, DocContent):  #231 (line in Coconut source)
            content = _coconut.data_fields_tuple(_coconut.fields_of(DocContent)(doc))[0]  #231 (line in Coconut source)
            return _run_content(run, scope, content)  #231 (line in Coconut source)
        if _coconut.isinstance(doc, DocForall):  #232 (line in Coconut source)
            _coconut_case_deref_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocForall)(doc))[0]  #232 (line in Coconut source)
            _coconut_case_binding_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocForall)(doc))[1]  #232 (line in Coconut source)
            _coconut_case_docs_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocForall)(doc))[2]  #232 (line in Coconut source)
            return _joined(  #232 (line in Coconut source)
                run, [  #233 (line in Coconut source)
                    _run_docs(run, _bound(scope, _coconut_case_binding_0, x), _coconut_case_docs_0)  #235 (line in Coconut source)
                    for x in toList(derefValue(scope, _coconut_case_deref_0))])  #236 (line in Coconut source)
        if _coconut.isinstance(doc, DocWith):  #239 (line in Coconut source)
            bindings = _coconut.data_fields_tuple(_coconut.fields_of(DocWith)(doc))[0]  #239 (line in Coconut source)
            _coconut_case_docs_1 = _coconut.data_fields_tuple(_coconut.fields_of(DocWith)(doc))[1]  #239 (line in Coconut source)
            return _run_docs(  #239 (line in Coconut source)
                run,  #240 (line in Coconut source)
                reduce(  #241 (line in Coconut source)
                    lambda inner, pair: _bound(inner, pair[1], derefValue(inner, pair[0])),  #242 (line in Coconut source)
                    bindings,  #243 (line in Coconut source)
                    scope), _coconut_case_docs_1)  #244 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #248 (line in Coconut source)
        if _coconut.isinstance(doc, DocComponent) and _coconut.bool():  #248 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[0]  #248 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #248 (line in Coconut source)
            _coconut_case_deref_1 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[1]  #248 (line in Coconut source)
            _coconut_case_docs_2 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[2]  #248 (line in Coconut source)
            return run.rules.hrEmbed(  #248 (line in Coconut source)
                run.env,  #249 (line in Coconut source)
                of(  #250 (line in Coconut source)
                    derefValue(scope, _coconut_case_deref_1),  #251 (line in Coconut source)
                    run.rules.hrWithEnv(lambda env: _run_docs(_Run(run.rules, env), scope, _coconut_case_docs_2))))  #252 (line in Coconut source)
        if _coconut.isinstance(doc, DocComponent) and _coconut.bool():  #255 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[0]  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #255 (line in Coconut source)
            _coconut_case_binding_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #255 (line in Coconut source)
            _coconut_case_deref_2 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[1]  #255 (line in Coconut source)
            _coconut_case_docs_3 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[2]  #255 (line in Coconut source)
            return run.rules.hrEmbed(  #255 (line in Coconut source)
                run.env,  #256 (line in Coconut source)
                of(  #257 (line in Coconut source)
                    derefValue(scope, _coconut_case_deref_2),  #258 (line in Coconut source)
                    lambda x: run.rules.hrWithEnv(  #259 (line in Coconut source)
                        lambda env: _run_docs(_Run(run.rules, env), _bound(scope, _coconut_case_binding_1, x), _coconut_case_docs_3))))  #260 (line in Coconut source)
        if _coconut.isinstance(doc, DocMaybe):  #264 (line in Coconut source)
            _coconut_case_deref_3 = _coconut_sentinel  #264 (line in Coconut source)
            _coconut_case_binding_2 = _coconut.data_fields_tuple(_coconut.fields_of(DocMaybe)(doc))[1]  #264 (line in Coconut source)
            _coconut_case_docs_4 = _coconut.data_fields_tuple(_coconut.fields_of(DocMaybe)(doc))[2]  #264 (line in Coconut source)
            _coconut_case_otherwise_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocMaybe)(doc))[3]  #264 (line in Coconut source)
            _coconut_case_match_to_0 = derefValue(scope, _coconut_case_deref_3)  #265 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #266 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #266 (line in Coconut source)
                _coconut_case_x_2 = _coconut_sentinel  #266 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #266 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #266 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #266 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #266 (line in Coconut source)
            if _coconut_case_match_check_0:  #266 (line in Coconut source)
                _coconut_case_x_2 = _coconut_match_set_name_x  #266 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
                return _run_docs(run, _bound(scope, _coconut_case_binding_2, _coconut_case_x_2), _coconut_case_docs_4)  #266 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
                if TYPE_CHECKING:  #267 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
                _coconut_case_match_check_0 = True  #267 (line in Coconut source)
                if _coconut_case_match_check_0:  #267 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #267 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #267 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #267 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #267 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #267 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #267 (line in Coconut source)
                        if _coconut_case_match_to_0 is None:  #267 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #267 (line in Coconut source)

                if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
                    return _run_docs(run, scope, fromMaybe([], _coconut_case_otherwise_0))  #267 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #268 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)) and _coconut_case_match_to_0 is not None  #268 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_match_to_0  #268 (line in Coconut source)
            return error(f"$maybe needs a Maybe, not {_coconut_case_x_2!r}")  #268 (line in Coconut source)
        if _coconut.isinstance(doc, DocCond):  #269 (line in Coconut source)
            conds = _coconut_sentinel  #269 (line in Coconut source)
            _coconut_case_otherwise_1 = _coconut.data_fields_tuple(_coconut.fields_of(DocCond)(doc))[1]  #269 (line in Coconut source)
            _coconut_where_special_0 = extended(scope, {specialOrIdent: any})  #277 (line in Coconut source)
            return _run_docs(  #269 (line in Coconut source)
                run,  #270 (line in Coconut source)
                scope,  #271 (line in Coconut source)
                next(  #272 (line in Coconut source)
                    (docs for deref, docs in conds if derefValue(_coconut_where_special_0, deref)),  #273 (line in Coconut source)
                    fromMaybe([], _coconut_case_otherwise_1)))  #274 (line in Coconut source)

        if _coconut.isinstance(doc, DocCase):  #278 (line in Coconut source)
            _coconut_case_deref_4 = _coconut_sentinel  #278 (line in Coconut source)
            cases = _coconut.data_fields_tuple(_coconut.fields_of(DocCase)(doc))[1]  #278 (line in Coconut source)
            value = derefValue(scope, _coconut_case_deref_4)  #279 (line in Coconut source)
            matches = (  #280 (line in Coconut source)
                (names, docs)  #281 (line in Coconut source)
                for binding, docs in cases  #282 (line in Coconut source)
                for names in [bindingNames(scope, binding, value),]  #283 (line in Coconut source)
                if names is not None)  #284 (line in Coconut source)
            _coconut_case_match_to_1 = next(matches, None)  #286 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #287 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_docs = _coconut_sentinel  #287 (line in Coconut source)
                names = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_case_docs_5 = _coconut_sentinel  #287 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #287 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_case_match_to_1[0]  #287 (line in Coconut source)
                _coconut_match_set_name_docs = _coconut_case_match_to_1[1]  #287 (line in Coconut source)
                _coconut_case_match_check_1 = True  #287 (line in Coconut source)
            if _coconut_case_match_check_1:  #287 (line in Coconut source)
                names = _coconut_match_set_name_names  #287 (line in Coconut source)
                _coconut_case_docs_5 = _coconut_match_set_name_docs  #287 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #287 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (names, docs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #287 (line in Coconut source)
                return _run_docs(run, extended(scope, names), _coconut_case_docs_5)  #288 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #289 (line in Coconut source)
                return error(f"Non-exhaustive patterns in $case: {value!r}")  #290 (line in Coconut source)



            return None  #278 (line in Coconut source)
        raise _coconut.NotImplementedError  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    @_coconut_match_params('3 run, scope, doc', {"run": '_Run', "scope": 'Scope', "doc": 'Doc', "return": 'T.Any'})  #229 (line in Coconut source)
    def _run_doc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
        if not _coconut_match_check_1:  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #231 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #231 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #231 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, DocContent if TYPE_CHECKING or _coconut_type(DocContent) is _coconut_type else _coconut_checkable(DocContent)):  #231 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, DocContent, 'DocContent', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_8[0]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_1 = True  #231 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #231 (line in Coconut source)
                        _coconut_match_check_1 = None  #231 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, DocContent, 'DocContent', 1, ())  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                run = _coconut_match_set_name_run  #231 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #231 (line in Coconut source)
                content = _coconut_match_set_name_content  #231 (line in Coconut source)

                return _coconut_tail_call_of(_run_content)(run, scope, content)  #231 (line in Coconut source)

        if not _coconut_match_check_1:  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #232 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #232 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #232 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, DocForall if TYPE_CHECKING or _coconut_type(DocForall) is _coconut_type else _coconut_checkable(DocForall)):  #232 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, DocForall, 'DocForall', 3)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_10[0]  #232 (line in Coconut source)
                        _coconut_match_set_name_binding = _coconut_match_temp_10[1]  #232 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_10[2]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_1 = True  #232 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #232 (line in Coconut source)
                        _coconut_match_check_1 = None  #232 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, DocForall, 'DocForall', 3, ())  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)
                run = _coconut_match_set_name_run  #232 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #232 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #232 (line in Coconut source)
                binding = _coconut_match_set_name_binding  #232 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #232 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(  #232 (line in Coconut source)
                    run, [  #233 (line in Coconut source)
                        _run_docs(run, _bound(scope, binding, x), docs)  #235 (line in Coconut source)
                        for x in toList(derefValue(scope, deref))])  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #239 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #239 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, DocWith if TYPE_CHECKING or _coconut_type(DocWith) is _coconut_type else _coconut_checkable(DocWith)):  #239 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, DocWith, 'DocWith', 2)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_bindings = _coconut_match_temp_12[0]  #239 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_12[1]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #239 (line in Coconut source)
                        _coconut_match_check_1 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, DocWith, 'DocWith', 2, ())  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                run = _coconut_match_set_name_run  #239 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #239 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #239 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #239 (line in Coconut source)

                return _coconut_tail_call_of(_run_docs)(  #239 (line in Coconut source)
                    run,  #240 (line in Coconut source)
                    reduce(  #241 (line in Coconut source)
                        lambda inner, pair: _bound(inner, pair[1], derefValue(inner, pair[0])),  #242 (line in Coconut source)
                        bindings,  #243 (line in Coconut source)
                        scope), docs)  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #248 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, DocComponent if TYPE_CHECKING or _coconut_type(DocComponent) is _coconut_type else _coconut_checkable(DocComponent)):  #248 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, DocComponent, 'DocComponent', 3)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #248 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #248 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_14[1]  #248 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_14[2]  #248 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #248 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #248 (line in Coconut source)
                                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                    _coconut_match_check_1 = True  #248 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #248 (line in Coconut source)
                                _coconut_match_check_1 = None  #248 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #248 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #248 (line in Coconut source)
                        _coconut_match_check_1 = None  #248 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, DocComponent, 'DocComponent', 3, ())  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                run = _coconut_match_set_name_run  #248 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #248 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #248 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #248 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrEmbed)(  #248 (line in Coconut source)
                    run.env,  #249 (line in Coconut source)
                    of(  #250 (line in Coconut source)
                        derefValue(scope, deref),  #251 (line in Coconut source)
                        run.rules.hrWithEnv(lambda env: _run_docs(_Run(run.rules, env), scope, docs))))  #252 (line in Coconut source)

        if not _coconut_match_check_1:  #255 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #255 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #255 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #255 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, DocComponent if TYPE_CHECKING or _coconut_type(DocComponent) is _coconut_type else _coconut_checkable(DocComponent)):  #255 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, DocComponent, 'DocComponent', 3)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #255 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_18[1]  #255 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_18[2]  #255 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_19, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #255 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                            if _coconut_match_temp_20 is not None:  #255 (line in Coconut source)
                                _coconut_match_set_name_binding = _coconut_match_temp_20[0]  #255 (line in Coconut source)
                                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                    _coconut_match_check_1 = True  #255 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #255 (line in Coconut source)
                                _coconut_match_check_1 = None  #255 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_19, Just, 'Just', 1, ())  #255 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #255 (line in Coconut source)
                        _coconut_match_check_1 = None  #255 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, DocComponent, 'DocComponent', 3, ())  #255 (line in Coconut source)
            if _coconut_match_check_1:  #255 (line in Coconut source)
                run = _coconut_match_set_name_run  #255 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #255 (line in Coconut source)
                binding = _coconut_match_set_name_binding  #255 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #255 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #255 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrEmbed)(  #255 (line in Coconut source)
                    run.env,  #256 (line in Coconut source)
                    of(  #257 (line in Coconut source)
                        derefValue(scope, deref),  #258 (line in Coconut source)
                        lambda x: run.rules.hrWithEnv(  #259 (line in Coconut source)
                            lambda env: _run_docs(_Run(run.rules, env), _bound(scope, binding, x), docs))))  #260 (line in Coconut source)

        if not _coconut_match_check_1:  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #264 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DocMaybe if TYPE_CHECKING or _coconut_type(DocMaybe) is _coconut_type else _coconut_checkable(DocMaybe)):  #264 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, DocMaybe, 'DocMaybe', 4)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #264 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_22[0]  #264 (line in Coconut source)
                        _coconut_match_set_name_binding = _coconut_match_temp_22[1]  #264 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_22[2]  #264 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_22[3]  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_1 = True  #264 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #264 (line in Coconut source)
                        _coconut_match_check_1 = None  #264 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, DocMaybe, 'DocMaybe', 4, ())  #264 (line in Coconut source)
            if _coconut_match_check_1:  #264 (line in Coconut source)
                run = _coconut_match_set_name_run  #264 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #264 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #264 (line in Coconut source)
                binding = _coconut_match_set_name_binding  #264 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #264 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #264 (line in Coconut source)

                _coconut_case_match_to_0 = derefValue(scope, deref)  #265 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #266 (line in Coconut source)
                if TYPE_CHECKING:  #266 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #266 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #266 (line in Coconut source)
                    x = _coconut_sentinel  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #266 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #266 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #266 (line in Coconut source)
                if _coconut_case_match_check_0:  #266 (line in Coconut source)
                    x = _coconut_match_set_name_x  #266 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
                    return _coconut_tail_call_of(_run_docs)(run, _bound(scope, binding, x), docs)  #266 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
                    if TYPE_CHECKING:  #267 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #267 (line in Coconut source)
                    if _coconut_case_match_check_0:  #267 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #267 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #267 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #267 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                                if _coconut_match_temp_6 is not None:  #267 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #267 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #267 (line in Coconut source)
                            if _coconut_case_match_to_0 is None:  #267 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #267 (line in Coconut source)

                    if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
                        return _coconut_tail_call_of(_run_docs)(run, scope, fromMaybe([], otherwise))  #267 (line in Coconut source)
                if TYPE_CHECKING:  #268 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #268 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)) and _coconut_case_match_to_0 is not None  #268 (line in Coconut source)
                x = _coconut_case_match_to_0  #268 (line in Coconut source)
                return _coconut_tail_call_of(error)(f"$maybe needs a Maybe, not {x!r}")  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #269 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, DocCond if TYPE_CHECKING or _coconut_type(DocCond) is _coconut_type else _coconut_checkable(DocCond)):  #269 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, DocCond, 'DocCond', 2)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_conds = _coconut_match_temp_24[0]  #269 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_24[1]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_1 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #269 (line in Coconut source)
                        _coconut_match_check_1 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, DocCond, 'DocCond', 2, ())  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                run = _coconut_match_set_name_run  #269 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #269 (line in Coconut source)
                conds = _coconut_match_set_name_conds  #269 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #269 (line in Coconut source)

                _coconut_where_special_0 = extended(scope, {specialOrIdent: any})  #277 (line in Coconut source)
                return _coconut_tail_call_of(_run_docs)(  #269 (line in Coconut source)
                    run,  #270 (line in Coconut source)
                    scope,  #271 (line in Coconut source)
                    next(  #272 (line in Coconut source)
                        (docs for deref, docs in conds if derefValue(_coconut_where_special_0, deref)),  #273 (line in Coconut source)
                        fromMaybe([], otherwise)))  #274 (line in Coconut source)


        if not _coconut_match_check_1:  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #278 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DocCase if TYPE_CHECKING or _coconut_type(DocCase) is _coconut_type else _coconut_checkable(DocCase)):  #278 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, DocCase, 'DocCase', 2)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_26[0]  #278 (line in Coconut source)
                        _coconut_match_set_name_cases = _coconut_match_temp_26[1]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_1 = True  #278 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #278 (line in Coconut source)
                        _coconut_match_check_1 = None  #278 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, DocCase, 'DocCase', 2, ())  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                run = _coconut_match_set_name_run  #278 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #278 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #278 (line in Coconut source)
                cases = _coconut_match_set_name_cases  #278 (line in Coconut source)

                value = derefValue(scope, deref)  #279 (line in Coconut source)
                matches = (  #280 (line in Coconut source)
                    (names, docs)  #281 (line in Coconut source)
                    for binding, docs in cases  #282 (line in Coconut source)
                    for names in [bindingNames(scope, binding, value),]  #283 (line in Coconut source)
                    if names is not None)  #284 (line in Coconut source)
                _coconut_case_match_to_1 = next(matches, None)  #286 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #287 (line in Coconut source)
                if TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #287 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_sentinel  #287 (line in Coconut source)
                    _coconut_match_set_name_docs = _coconut_sentinel  #287 (line in Coconut source)
                    names = _coconut_sentinel  #287 (line in Coconut source)
                    docs = _coconut_sentinel  #287 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #287 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_case_match_to_1[0]  #287 (line in Coconut source)
                    _coconut_match_set_name_docs = _coconut_case_match_to_1[1]  #287 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #287 (line in Coconut source)
                if _coconut_case_match_check_1:  #287 (line in Coconut source)
                    names = _coconut_match_set_name_names  #287 (line in Coconut source)
                    docs = _coconut_match_set_name_docs  #287 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #287 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (names, docs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #287 (line in Coconut source)
                    return _coconut_tail_call_of(_run_docs)(run, extended(scope, names), docs)  #288 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #289 (line in Coconut source)
                    return _coconut_tail_call_of(error)(f"Non-exhaustive patterns in $case: {value!r}")  #290 (line in Coconut source)



        if not _coconut_match_check_1:  #229 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_doc', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #229 (line in Coconut source)




@_coconut_tco  #293 (line in Coconut source)
def _joined(run: _Run, results: _coconut.typing.Sequence[T.Any]) -> T.Any:  #293 (line in Coconut source)
    if results:  #294 (line in Coconut source)
        return reduce(seqM, results)  #294 (line in Coconut source)
    return _coconut_tail_call_of(run.rules.hrFromHtml)(toHtml(""))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #293 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def _run_content(run: _Run, scope: Scope, content: Content) -> T.Any:  #297 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #297 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentRaw, 1)[0] or ContentRaw) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentVar, 1)[0] or ContentVar) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentUrl, 2)[0] or ContentUrl) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentEmbed, 1)[0] or ContentEmbed) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentMsg, 1)[0] or ContentMsg) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentAttrs, 1)[0] or ContentAttrs):  #297 (line in Coconut source)
                pass  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                _coconut.match_must_be_total(content)  #297 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #299 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, ContentVar, 'ContentVar', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ContentUrl, 'ContentUrl', 2)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ContentEmbed, 'ContentEmbed', 1)  # type: _coconut_matched_fields  #313 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, ContentMsg, 'ContentMsg', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, ContentAttrs, 'ContentAttrs', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw):  #299 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(content))[0]  #299 (line in Coconut source)
            return run.rules.hrFromHtml(preEscapedString(s))  #299 (line in Coconut source)
        if _coconut.isinstance(content, ContentVar):  #300 (line in Coconut source)
            _coconut_case_deref_5 = _coconut.data_fields_tuple(_coconut.fields_of(ContentVar)(content))[0]  #300 (line in Coconut source)
            return run.rules.hrFromHtml(toHtml(derefValue(scope, _coconut_case_deref_5)))  #301 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrl):  #302 (line in Coconut source)
            params = _coconut.data_fields_tuple(_coconut.fields_of(ContentUrl)(content))[0]  #302 (line in Coconut source)
            _coconut_case_deref_6 = _coconut.data_fields_tuple(_coconut.fields_of(ContentUrl)(content))[1]  #302 (line in Coconut source)
            _coconut_case_match_to_2 = run.env.urlRender  #303 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #304 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_sentinel  #304 (line in Coconut source)
                render = _coconut_sentinel  #304 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #304 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                if _coconut_match_temp_27 is not None:  #304 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_27[0]  #304 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #304 (line in Coconut source)
            if _coconut_case_match_check_2:  #304 (line in Coconut source)
                render = _coconut_match_set_name_render  #304 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #304 (line in Coconut source)
                return run.rules.hrFromHtml(  #304 (line in Coconut source)
                    toHtml(  #305 (line in Coconut source)
                        render(*derefValue(scope, _coconut_case_deref_6))  #306 (line in Coconut source)
                        if params  #307 (line in Coconut source)
                        else render(derefValue(scope, _coconut_case_deref_6), [])))  #308 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #311 (line in Coconut source)
                if TYPE_CHECKING:  #311 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #311 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #311 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #311 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #311 (line in Coconut source)
                    return error("URL interpolation used, but no URL renderer provided")  #312 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #303 (line in Coconut source)
                if TYPE_CHECKING:  #303 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #303 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #303 (line in Coconut source)
                        _coconut.match_already_handled()  #303 (line in Coconut source)
                    else:  #303 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #303 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #303 (line in Coconut source)

            raise _coconut_MatchError('match run.env.urlRender:', _coconut_case_match_to_2)  #303 (line in Coconut source)

        if _coconut.isinstance(content, ContentEmbed):  #313 (line in Coconut source)
            _coconut_case_deref_7 = _coconut.data_fields_tuple(_coconut.fields_of(ContentEmbed)(content))[0]  #313 (line in Coconut source)
            return run.rules.hrEmbed(run.env, derefValue(scope, _coconut_case_deref_7))  #314 (line in Coconut source)
        if _coconut.isinstance(content, ContentMsg):  #315 (line in Coconut source)
            _coconut_case_deref_8 = _coconut.data_fields_tuple(_coconut.fields_of(ContentMsg)(content))[0]  #315 (line in Coconut source)
            _coconut_case_match_to_3 = run.env.msgRender  #316 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #317 (line in Coconut source)
                _coconut_match_set_name_translate = _coconut_sentinel  #317 (line in Coconut source)
                translate = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #317 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #317 (line in Coconut source)
                    _coconut_match_set_name_translate = _coconut_match_temp_29[0]  #317 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #317 (line in Coconut source)
            if _coconut_case_match_check_3:  #317 (line in Coconut source)
                translate = _coconut_match_set_name_translate  #317 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #317 (line in Coconut source)
                return run.rules.hrFromHtml(translate(derefValue(scope, _coconut_case_deref_8)))  #318 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #319 (line in Coconut source)
                if TYPE_CHECKING:  #319 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #319 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #319 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #319 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #319 (line in Coconut source)
                    return error("Message interpolation used, but no message renderer provided")  #320 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #316 (line in Coconut source)
                if TYPE_CHECKING:  #316 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #316 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #316 (line in Coconut source)
                        _coconut.match_already_handled()  #316 (line in Coconut source)
                    else:  #316 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #316 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #316 (line in Coconut source)

            raise _coconut_MatchError('match run.env.msgRender:', _coconut_case_match_to_3)  #316 (line in Coconut source)

        if _coconut.isinstance(content, ContentAttrs):  #321 (line in Coconut source)
            _coconut_case_deref_9 = _coconut.data_fields_tuple(_coconut.fields_of(ContentAttrs)(content))[0]  #321 (line in Coconut source)
            return run.rules.hrFromHtml(attrsToHtml(toAttributes(derefValue(scope, _coconut_case_deref_9))))  #322 (line in Coconut source)


        # Patterns:


        raise _coconut.NotImplementedError  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('3 run, scope, content', {"run": '_Run', "scope": 'Scope', "content": 'Content', "return": 'T.Any'})  #297 (line in Coconut source)
    def _run_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        if not _coconut_match_check_2:  #299 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw)):  #299 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #299 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_32[0]  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_2 = True  #299 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #299 (line in Coconut source)
                        _coconut_match_check_2 = None  #299 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, ContentRaw, 'ContentRaw', 1, ())  #299 (line in Coconut source)
            if _coconut_match_check_2:  #299 (line in Coconut source)
                run = _coconut_match_set_name_run  #299 (line in Coconut source)
                s = _coconut_match_set_name_s  #299 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrFromHtml)(preEscapedString(s))  #299 (line in Coconut source)

        if not _coconut_match_check_2:  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #300 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #300 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #300 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #300 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ContentVar if TYPE_CHECKING or _coconut_type(ContentVar) is _coconut_type else _coconut_checkable(ContentVar)):  #300 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ContentVar, 'ContentVar', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #300 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_34[0]  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_2 = True  #300 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #300 (line in Coconut source)
                        _coconut_match_check_2 = None  #300 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, ContentVar, 'ContentVar', 1, ())  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)
                run = _coconut_match_set_name_run  #300 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #300 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #300 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrFromHtml)(toHtml(derefValue(scope, deref)))  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #302 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #302 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #302 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ContentUrl if TYPE_CHECKING or _coconut_type(ContentUrl) is _coconut_type else _coconut_checkable(ContentUrl)):  #302 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ContentUrl, 'ContentUrl', 2)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_36[0]  #302 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_36[1]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_2 = True  #302 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #302 (line in Coconut source)
                        _coconut_match_check_2 = None  #302 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_35, ContentUrl, 'ContentUrl', 2, ())  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)
                run = _coconut_match_set_name_run  #302 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #302 (line in Coconut source)
                params = _coconut_match_set_name_params  #302 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #302 (line in Coconut source)

                _coconut_case_match_to_2 = run.env.urlRender  #303 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #304 (line in Coconut source)
                if TYPE_CHECKING:  #304 (line in Coconut source)
                    _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #304 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_sentinel  #304 (line in Coconut source)
                    render = _coconut_sentinel  #304 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #304 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #304 (line in Coconut source)
                        _coconut_match_set_name_render = _coconut_match_temp_27[0]  #304 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #304 (line in Coconut source)
                if _coconut_case_match_check_2:  #304 (line in Coconut source)
                    render = _coconut_match_set_name_render  #304 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #304 (line in Coconut source)
                    return _coconut_tail_call_of(run.rules.hrFromHtml)(  #304 (line in Coconut source)
                        toHtml(  #305 (line in Coconut source)
                            render(*derefValue(scope, deref))  #306 (line in Coconut source)
                            if params  #307 (line in Coconut source)
                            else render(derefValue(scope, deref), [])))  #308 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #311 (line in Coconut source)
                    if TYPE_CHECKING:  #311 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #311 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #311 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #311 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #311 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #311 (line in Coconut source)
                        return _coconut_tail_call_of(error)("URL interpolation used, but no URL renderer provided")  #312 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #303 (line in Coconut source)
                    if TYPE_CHECKING:  #303 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #303 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #303 (line in Coconut source)
                            _coconut.match_already_handled()  #303 (line in Coconut source)
                        else:  #303 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_2)  #303 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_2)  #303 (line in Coconut source)

                raise _coconut_MatchError('match run.env.urlRender:', _coconut_case_match_to_2)  #303 (line in Coconut source)


        if not _coconut_match_check_2:  #313 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #313 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #313 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, ContentEmbed if TYPE_CHECKING or _coconut_type(ContentEmbed) is _coconut_type else _coconut_checkable(ContentEmbed)):  #313 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, ContentEmbed, 'ContentEmbed', 1)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_38[0]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_2 = True  #313 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #313 (line in Coconut source)
                        _coconut_match_check_2 = None  #313 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_37, ContentEmbed, 'ContentEmbed', 1, ())  #313 (line in Coconut source)
            if _coconut_match_check_2:  #313 (line in Coconut source)
                run = _coconut_match_set_name_run  #313 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #313 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #313 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrEmbed)(run.env, derefValue(scope, deref))  #314 (line in Coconut source)

        if not _coconut_match_check_2:  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #315 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #315 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, ContentMsg if TYPE_CHECKING or _coconut_type(ContentMsg) is _coconut_type else _coconut_checkable(ContentMsg)):  #315 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, ContentMsg, 'ContentMsg', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_40[0]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_2 = True  #315 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #315 (line in Coconut source)
                        _coconut_match_check_2 = None  #315 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_39, ContentMsg, 'ContentMsg', 1, ())  #315 (line in Coconut source)
            if _coconut_match_check_2:  #315 (line in Coconut source)
                run = _coconut_match_set_name_run  #315 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #315 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #315 (line in Coconut source)

                _coconut_case_match_to_3 = run.env.msgRender  #316 (line in Coconut source)
                _coconut_case_match_check_3 = False  # type: _coconut.bool  #317 (line in Coconut source)
                if TYPE_CHECKING:  #317 (line in Coconut source)
                    _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #317 (line in Coconut source)
                    _coconut_match_set_name_translate = _coconut_sentinel  #317 (line in Coconut source)
                    translate = _coconut_sentinel  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #317 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_translate = _coconut_match_temp_29[0]  #317 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #317 (line in Coconut source)
                if _coconut_case_match_check_3:  #317 (line in Coconut source)
                    translate = _coconut_match_set_name_translate  #317 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #317 (line in Coconut source)
                    return _coconut_tail_call_of(run.rules.hrFromHtml)(translate(derefValue(scope, deref)))  #318 (line in Coconut source)
                if _coconut_case_match_check_3 is False:  #319 (line in Coconut source)
                    if TYPE_CHECKING:  #319 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #319 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #319 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #319 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #319 (line in Coconut source)
                    if _coconut_case_match_check_3 is True:  #319 (line in Coconut source)
                        return _coconut_tail_call_of(error)("Message interpolation used, but no message renderer provided")  #320 (line in Coconut source)
                if _coconut_case_match_check_3 is False:  #316 (line in Coconut source)
                    if TYPE_CHECKING:  #316 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #316 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #316 (line in Coconut source)
                            _coconut.match_already_handled()  #316 (line in Coconut source)
                        else:  #316 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_3)  #316 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_3)  #316 (line in Coconut source)

                raise _coconut_MatchError('match run.env.msgRender:', _coconut_case_match_to_3)  #316 (line in Coconut source)


        if not _coconut_match_check_2:  #321 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #321 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #321 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, ContentAttrs if TYPE_CHECKING or _coconut_type(ContentAttrs) is _coconut_type else _coconut_checkable(ContentAttrs)):  #321 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, ContentAttrs, 'ContentAttrs', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #321 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_42[0]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_2 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #321 (line in Coconut source)
                        _coconut_match_check_2 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_41, ContentAttrs, 'ContentAttrs', 1, ())  #321 (line in Coconut source)
            if _coconut_match_check_2:  #321 (line in Coconut source)
                run = _coconut_match_set_name_run  #321 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #321 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #321 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrFromHtml)(attrsToHtml(toAttributes(derefValue(scope, deref))))  #322 (line in Coconut source)






        if not _coconut_match_check_2:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #297 (line in Coconut source)




@_coconut_tco  #328 (line in Coconut source)
def _bound(scope: Scope, binding: Binding, x: T.Any) -> Scope:  #328 (line in Coconut source)
    """The scope with the names in a pattern, which x has to match."""  #329 (line in Coconut source)
    return _coconut_tail_call_of(extended)(  #330 (line in Coconut source)
        scope,  #331 (line in Coconut source)
        (error(f"Non-exhaustive patterns: {x!r} doesn't match {binding!r}") if  #333 (line in Coconut source)
        (__coconut_none_coalesce_0__ := bindingNames(scope, binding, x)) is None else __coconut_none_coalesce_0__))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #328 (line in Coconut source)


if TYPE_CHECKING:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def bindingNames(scope: Scope, binding: Binding, value: T.Any) -> _coconut.typing.Optional[T.Mapping[str, T.Any]]:  #337 (line in Coconut source)
        """
    What the names in a pattern stand for when it's matched with a value, or
    None if it doesn't match. (Haskell's bindingPattern is the pattern's code.)
    """  #337 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #337 (line in Coconut source)
            if _coconut.isinstance(binding, _coconut.unhandled_data_type(BindVar, 1)[0] or BindVar) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindAs, 2)[0] or BindAs) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindTuple, 1)[0] or BindTuple) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindList, 1)[0] or BindList) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindConstr, 2)[0] or BindConstr) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindRecord, 3)[0] or BindRecord):  #337 (line in Coconut source)
                pass  #337 (line in Coconut source)
            else:  #337 (line in Coconut source)
                _coconut.match_must_be_total(binding)  #337 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, BindAs, 'BindAs', 2)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, BindTuple, 'BindTuple', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, BindList, 'BindList', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, BindConstr, 'BindConstr', 2)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, BindConstr, 'BindConstr', 2)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, BindRecord, 'BindRecord', 3)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        if _coconut.isinstance(binding, BindVar) and _coconut.bool():  #343 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(BindVar)(binding))[0]  #343 (line in Coconut source)
            assert _coconut_case_item_5 == "_"  #343 (line in Coconut source)
            return {}  #343 (line in Coconut source)
        if _coconut.isinstance(binding, BindVar):  #344 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(BindVar)(binding))[0]  #344 (line in Coconut source)
            _coconut_case_x_3 = value  #344 (line in Coconut source)
            if _coconut_case_name_0.isdigit():  #344 (line in Coconut source)
                return {} if _coconut_case_x_3 == int(_coconut_case_name_0) else None  #344 (line in Coconut source)
        if _coconut.isinstance(binding, BindVar):  #345 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(BindVar)(binding))[0]  #345 (line in Coconut source)
            _coconut_case_x_4 = value  #345 (line in Coconut source)
            return {_coconut_case_name_1: _coconut_case_x_4}  #345 (line in Coconut source)
        if _coconut.isinstance(binding, BindAs):  #346 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(BindAs)(binding))[0]  #346 (line in Coconut source)
            _coconut_case_binding_3 = _coconut.data_fields_tuple(_coconut.fields_of(BindAs)(binding))[1]  #346 (line in Coconut source)
            _coconut_case_x_5 = value  #346 (line in Coconut source)
            return _merged([{_coconut_case_name_2: _coconut_case_x_5}, bindingNames(scope, _coconut_case_binding_3, _coconut_case_x_5)])  #347 (line in Coconut source)
        if (_coconut.isinstance(binding, BindTuple) or _coconut.isinstance(binding, BindList)):  #348 (line in Coconut source)
            items = _coconut_sentinel  #348 (line in Coconut source)
            _coconut_case_xs_0 = value  #349 (line in Coconut source)
            return (_match_all(scope, items, list(_coconut_case_xs_0)) if _has_length(_coconut_case_xs_0, len(items)) else None)  #349 (line in Coconut source)
        if _coconut.isinstance(binding, BindConstr) and _coconut.bool():  #351 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(BindConstr)(binding))[0]  #351 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, DCUnqualified)  #351 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(DCUnqualified)(_coconut_case_item_6))[0]  #351 (line in Coconut source)
            assert _coconut_case_item_7 == ":"  #351 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(BindConstr)(binding))[1]  #351 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #351 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #351 (line in Coconut source)
            first = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #351 (line in Coconut source)
            rest = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #351 (line in Coconut source)
            _coconut_case_xs_1 = value  #352 (line in Coconut source)
            return (_match_all(scope, [first, rest], [_coconut_case_xs_1[0], _coconut_case_xs_1[1:]]) if len(_coconut_case_xs_1) > 0 else None)  #352 (line in Coconut source)
        if _coconut.isinstance(binding, BindConstr):  #354 (line in Coconut source)
            _coconut_case_constr_0 = args = _coconut_sentinel  #354 (line in Coconut source)
            _coconut_case_x_6 = value  #354 (line in Coconut source)
            _coconut_case_cls_0 = _constructor(scope, _coconut_case_constr_0)  #355 (line in Coconut source)
            _coconut_case_fields_26 = _fields_of(_coconut_case_cls_0)  #356 (line in Coconut source)
            if not _is_made_by(_coconut_case_cls_0, _coconut_case_x_6):  #357 (line in Coconut source)
                return None  #358 (line in Coconut source)
            if len(args) != len(_coconut_case_fields_26):  #359 (line in Coconut source)
                return error(  #360 (line in Coconut source)
                    f"The constructor {_coconut_case_constr_0.name} should have {len(_coconut_case_fields_26)} arguments,"  #361 (line in Coconut source)
                    + f" but has been given {len(args)}")  #362 (line in Coconut source)
            return _match_all(scope, args, [getattr(_coconut_case_x_6, name) for name in _coconut_case_fields_26])  #364 (line in Coconut source)
        if _coconut.isinstance(binding, BindRecord):  #365 (line in Coconut source)
            _coconut_case_constr_1 = _coconut_case_fields_27 = _coconut_sentinel  #365 (line in Coconut source)
            wild = _coconut.data_fields_tuple(_coconut.fields_of(BindRecord)(binding))[2]  #365 (line in Coconut source)
            _coconut_case_x_7 = value  #365 (line in Coconut source)
            _coconut_case_cls_1 = _constructor(scope, _coconut_case_constr_1)  #366 (line in Coconut source)
            if not _is_made_by(_coconut_case_cls_1, _coconut_case_x_7):  #367 (line in Coconut source)
                return None  #368 (line in Coconut source)
            named = {name for name, _ in _coconut_case_fields_27}  #369 (line in Coconut source)
            return _merged([  #370 (line in Coconut source)
                    {name: getattr(_coconut_case_x_7, name) for name in _fields_of(_coconut_case_cls_1) if name not in named}  #372 (line in Coconut source)
                    if wild  #373 (line in Coconut source)
                    else {},  #374 (line in Coconut source)
                    _match_all(  #375 (line in Coconut source)
                        scope,  #376 (line in Coconut source)
                        [binding for _, binding in _coconut_case_fields_27],  #377 (line in Coconut source)
                        [getattr(_coconut_case_x_7, name) for name, _ in _coconut_case_fields_27])])  #378 (line in Coconut source)


        raise _coconut.NotImplementedError  #337 (line in Coconut source)
else:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    @_coconut_match_params('3 scope, binding, value', {"scope": 'Scope', "binding": 'Binding', "value": 'T.Any', "return": '_coconut.typing.Optional[T.Mapping[str, T.Any]]'})  #337 (line in Coconut source)
    def bindingNames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)
        """
    What the names in a pattern stand for when it's matched with a value, or
    None if it doesn't match. (Haskell's bindingPattern is the pattern's code.)
    """  #337 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #337 (line in Coconut source)
        if not _coconut_match_check_3:  #343 (line in Coconut source)
            if _coconut_match_args_len == 3:  #343 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, BindVar if TYPE_CHECKING or _coconut_type(BindVar) is _coconut_type else _coconut_checkable(BindVar)):  #343 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                    if (_coconut_match_temp_44 is not None) and (_coconut_match_temp_44[0] == "_"):  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_3 = True  #343 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #343 (line in Coconut source)
                        _coconut_match_check_3 = None  #343 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_43, BindVar, 'BindVar', 1, ())  #343 (line in Coconut source)
            if _coconut_match_check_3:  #343 (line in Coconut source)

                return {}  #343 (line in Coconut source)

        if not _coconut_match_check_3:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #344 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, BindVar if TYPE_CHECKING or _coconut_type(BindVar) is _coconut_type else _coconut_checkable(BindVar)):  #344 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_46  #344 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_47[0]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_3 = True  #344 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #344 (line in Coconut source)
                        _coconut_match_check_3 = None  #344 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_45, BindVar, 'BindVar', 1, ())  #344 (line in Coconut source)
            if _coconut_match_check_3:  #344 (line in Coconut source)
                name = _coconut_match_set_name_name  #344 (line in Coconut source)
                x = _coconut_match_set_name_x  #344 (line in Coconut source)
                if name.isdigit():  #344 (line in Coconut source)

                    return {} if x == int(name) else None  #344 (line in Coconut source)
                else:  #344 (line in Coconut source)
                    _coconut_match_check_3 = False  #344 (line in Coconut source)

        if not _coconut_match_check_3:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #345 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, BindVar if TYPE_CHECKING or _coconut_type(BindVar) is _coconut_type else _coconut_checkable(BindVar)):  #345 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_49  #345 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #345 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_50[0]  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_3 = True  #345 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #345 (line in Coconut source)
                        _coconut_match_check_3 = None  #345 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_48, BindVar, 'BindVar', 1, ())  #345 (line in Coconut source)
            if _coconut_match_check_3:  #345 (line in Coconut source)
                name = _coconut_match_set_name_name  #345 (line in Coconut source)
                x = _coconut_match_set_name_x  #345 (line in Coconut source)

                return {name: x}  #345 (line in Coconut source)

        if not _coconut_match_check_3:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #346 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #346 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, BindAs if TYPE_CHECKING or _coconut_type(BindAs) is _coconut_type else _coconut_checkable(BindAs)):  #346 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_51, BindAs, 'BindAs', 2)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_52  #346 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #346 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_53[0]  #346 (line in Coconut source)
                        _coconut_match_set_name_binding = _coconut_match_temp_53[1]  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_3 = True  #346 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #346 (line in Coconut source)
                        _coconut_match_check_3 = None  #346 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_51, BindAs, 'BindAs', 2, ())  #346 (line in Coconut source)
            if _coconut_match_check_3:  #346 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #346 (line in Coconut source)
                name = _coconut_match_set_name_name  #346 (line in Coconut source)
                binding = _coconut_match_set_name_binding  #346 (line in Coconut source)
                x = _coconut_match_set_name_x  #346 (line in Coconut source)

                return _coconut_tail_call_of(_merged)([{name: x}, bindingNames(scope, binding, x)])  #347 (line in Coconut source)

        if not _coconut_match_check_3:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #348 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #348 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #348 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_55  #348 (line in Coconut source)
                if not _coconut_match_kwargs:  #348 (line in Coconut source)
                    _coconut_match_check_3 = True  #348 (line in Coconut source)
            if _coconut_match_check_3:  #348 (line in Coconut source)
                _coconut_match_check_3 = False  #348 (line in Coconut source)
                if not _coconut_match_check_3:  #348 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, BindTuple if TYPE_CHECKING or _coconut_type(BindTuple) is _coconut_type else _coconut_checkable(BindTuple)):  #348 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_54, BindTuple, 'BindTuple', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #348 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_56[0]  #348 (line in Coconut source)
                            _coconut_match_check_3 = True  #348 (line in Coconut source)
                    if _coconut_match_check_3:  #348 (line in Coconut source)
                        items = _coconut_match_set_name_items  #348 (line in Coconut source)

                if not _coconut_match_check_3:  #348 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_54  #348 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, BindList if TYPE_CHECKING or _coconut_type(BindList) is _coconut_type else _coconut_checkable(BindList)):  #348 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, BindList, 'BindList', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #348 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_58[0]  #348 (line in Coconut source)
                            _coconut_match_check_3 = True  #348 (line in Coconut source)
                    if _coconut_match_check_3:  #348 (line in Coconut source)
                        items = _coconut_match_set_name_items  #348 (line in Coconut source)

            if _coconut_match_check_3:  #348 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #348 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #348 (line in Coconut source)

                if _has_length(xs, len(items)):  #349 (line in Coconut source)
                    return _coconut_tail_call_of(_match_all)(scope, items, list(xs))  #349 (line in Coconut source)
                return None  #348 (line in Coconut source)

        if not _coconut_match_check_3:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #351 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #351 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, BindConstr if TYPE_CHECKING or _coconut_type(BindConstr) is _coconut_type else _coconut_checkable(BindConstr)):  #351 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_59, BindConstr, 'BindConstr', 2)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_60  #351 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #351 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61[0]  #351 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_61[1]  #351 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_62, DCUnqualified if TYPE_CHECKING or _coconut_type(DCUnqualified) is _coconut_type else _coconut_checkable(DCUnqualified))) and ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_63, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_63) == 2):  #351 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_62, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_63[0]  #351 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_63[1]  #351 (line in Coconut source)
                            if (_coconut_match_temp_64 is not None) and (_coconut_match_temp_64[0] == ":"):  #351 (line in Coconut source)
                                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                                    _coconut_match_check_3 = True  #351 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #351 (line in Coconut source)
                                _coconut_match_check_3 = None  #351 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_62, DCUnqualified, 'DCUnqualified', 1, ())  #351 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #351 (line in Coconut source)
                        _coconut_match_check_3 = None  #351 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_59, BindConstr, 'BindConstr', 2, ())  #351 (line in Coconut source)
            if _coconut_match_check_3:  #351 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #351 (line in Coconut source)
                first = _coconut_match_set_name_first  #351 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #351 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #351 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #351 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(scope, BindConstr(DCUnqualified(":"), [first, rest]), xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)

                if len(xs) > 0:  #352 (line in Coconut source)
                    return _coconut_tail_call_of(_match_all)(scope, [first, rest], [xs[0], xs[1:]])  #352 (line in Coconut source)
                return None  #351 (line in Coconut source)

        if not _coconut_match_check_3:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #354 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, BindConstr if TYPE_CHECKING or _coconut_type(BindConstr) is _coconut_type else _coconut_checkable(BindConstr)):  #354 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_65, BindConstr, 'BindConstr', 2)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_66  #354 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #354 (line in Coconut source)
                        _coconut_match_set_name_constr = _coconut_match_temp_67[0]  #354 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_67[1]  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_3 = True  #354 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #354 (line in Coconut source)
                        _coconut_match_check_3 = None  #354 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_65, BindConstr, 'BindConstr', 2, ())  #354 (line in Coconut source)
            if _coconut_match_check_3:  #354 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #354 (line in Coconut source)
                constr = _coconut_match_set_name_constr  #354 (line in Coconut source)
                args = _coconut_match_set_name_args  #354 (line in Coconut source)
                x = _coconut_match_set_name_x  #354 (line in Coconut source)

                cls = _constructor(scope, constr)  #355 (line in Coconut source)
                fields = _fields_of(cls)  #356 (line in Coconut source)
                if not _is_made_by(cls, x):  #357 (line in Coconut source)
                    return None  #358 (line in Coconut source)
                if len(args) != len(fields):  #359 (line in Coconut source)
                    return _coconut_tail_call_of(error)(  #360 (line in Coconut source)
                        f"The constructor {constr.name} should have {len(fields)} arguments,"  #361 (line in Coconut source)
                        + f" but has been given {len(args)}")  #362 (line in Coconut source)
                return _coconut_tail_call_of(_match_all)(scope, args, [getattr(x, name) for name in fields])  #364 (line in Coconut source)

        if not _coconut_match_check_3:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #365 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #365 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, BindRecord if TYPE_CHECKING or _coconut_type(BindRecord) is _coconut_type else _coconut_checkable(BindRecord)):  #365 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, BindRecord, 'BindRecord', 3)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_69  #365 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_constr = _coconut_match_temp_70[0]  #365 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_70[1]  #365 (line in Coconut source)
                        _coconut_match_set_name_wild = _coconut_match_temp_70[2]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_3 = True  #365 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #365 (line in Coconut source)
                        _coconut_match_check_3 = None  #365 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_68, BindRecord, 'BindRecord', 3, ())  #365 (line in Coconut source)
            if _coconut_match_check_3:  #365 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #365 (line in Coconut source)
                constr = _coconut_match_set_name_constr  #365 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #365 (line in Coconut source)
                wild = _coconut_match_set_name_wild  #365 (line in Coconut source)
                x = _coconut_match_set_name_x  #365 (line in Coconut source)

                cls = _constructor(scope, constr)  #366 (line in Coconut source)
                if not _is_made_by(cls, x):  #367 (line in Coconut source)
                    return None  #368 (line in Coconut source)
                named = {name for name, _ in fields}  #369 (line in Coconut source)
                return _coconut_tail_call_of(_merged)([  #370 (line in Coconut source)
                        {name: getattr(x, name) for name in _fields_of(cls) if name not in named}  #372 (line in Coconut source)
                        if wild  #373 (line in Coconut source)
                        else {},  #374 (line in Coconut source)
                        _match_all(  #375 (line in Coconut source)
                            scope,  #376 (line in Coconut source)
                            [binding for _, binding in fields],  #377 (line in Coconut source)
                            [getattr(x, name) for name, _ in fields])])  #378 (line in Coconut source)



        if not _coconut_match_check_3:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bindingNames', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #337 (line in Coconut source)




@_coconut_tco  #384 (line in Coconut source)
def _match_all(  #384 (line in Coconut source)
    scope: Scope,  #385 (line in Coconut source)
    bindings: _coconut.typing.Sequence[Binding],  #386 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Optional[T.Mapping[str, T.Any]]:  #387 (line in Coconut source)
    return _coconut_tail_call_of(_merged)([bindingNames(scope, b, x) for b, x in zip(bindings, xs)])  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_all)  #384 (line in Coconut source)


def _merged(matches: _coconut.typing.Sequence[(_coconut.typing.Optional[T.Mapping[str, T.Any]])]) -> _coconut.typing.Optional[T.Mapping[str, T.Any]]:  #392 (line in Coconut source)
    return (  #394 (line in Coconut source)
        None  #393 (line in Coconut source)
        if None in matches  #394 (line in Coconut source)
        else {name: x for names in matches for name, x in (({} if names is None else names)).items()})  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #392 (line in Coconut source)


def _has_length(xs: T.Any, n: int) -> bool:  #399 (line in Coconut source)
    return (hasattr)(xs, "__len__") and len(xs) == n  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_length)  #399 (line in Coconut source)


if TYPE_CHECKING:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    def _constructor(scope: Scope, constr: DataConstr) -> T.Any:  #402 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #402 (line in Coconut source)
            if _coconut.isinstance(constr, _coconut.unhandled_data_type(DCQualified, 2)[0] or DCQualified) or _coconut.isinstance(constr, _coconut.unhandled_data_type(DCUnqualified, 1)[0] or DCUnqualified):  #402 (line in Coconut source)
                pass  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                _coconut.match_must_be_total(constr)  #402 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, DCQualified, 'DCQualified', 2)  # type: _coconut_matched_fields  #404 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #405 (line in Coconut source)
        if _coconut.isinstance(constr, DCQualified):  #404 (line in Coconut source)
            modules = _coconut.data_fields_tuple(_coconut.fields_of(DCQualified)(constr))[0]  #404 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(DCQualified)(constr))[1]  #404 (line in Coconut source)
            return lookup_module(scope, modules, _coconut_case_name_3)  #404 (line in Coconut source)
        if _coconut.isinstance(constr, DCUnqualified):  #405 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(DCUnqualified)(constr))[0]  #405 (line in Coconut source)
            _coconut_case_match_to_4 = lookup_name(scope, _coconut_case_name_4)  #406 (line in Coconut source)
            _coconut_case_match_check_4 = False  # type: _coconut.bool  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #407 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_sentinel  #407 (line in Coconut source)
                cls = _coconut_sentinel  #407 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #407 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #407 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_71[0]  #407 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #407 (line in Coconut source)
            if _coconut_case_match_check_4:  #407 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #407 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #407 (line in Coconut source)
                return cls  #407 (line in Coconut source)
            if _coconut_case_match_check_4 is False:  #408 (line in Coconut source)
                if TYPE_CHECKING:  #408 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #408 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #408 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #408 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #408 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #408 (line in Coconut source)
                    return error("Data constructor not in scope: " + _coconut_case_name_4)  #408 (line in Coconut source)


            if _coconut_case_match_check_4 is False:  #406 (line in Coconut source)
                if TYPE_CHECKING:  #406 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #406 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #406 (line in Coconut source)
                        _coconut.match_already_handled()  #406 (line in Coconut source)
                    else:  #406 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_4)  #406 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_4)  #406 (line in Coconut source)

            raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_4)  #406 (line in Coconut source)

        raise _coconut.NotImplementedError  #402 (line in Coconut source)
else:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    @_coconut_match_params('2 scope, constr', {"scope": 'Scope', "constr": 'DataConstr', "return": 'T.Any'})  #402 (line in Coconut source)
    def _constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        if not _coconut_match_check_4:  #404 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #404 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, DCQualified if TYPE_CHECKING or _coconut_type(DCQualified) is _coconut_type else _coconut_checkable(DCQualified)):  #404 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_73, DCQualified, 'DCQualified', 2)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #404 (line in Coconut source)
                        _coconut_match_set_name_modules = _coconut_match_temp_74[0]  #404 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_74[1]  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_4 = True  #404 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_74 is None:  #404 (line in Coconut source)
                        _coconut_match_check_4 = None  #404 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_73, DCQualified, 'DCQualified', 2, ())  #404 (line in Coconut source)
            if _coconut_match_check_4:  #404 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #404 (line in Coconut source)
                modules = _coconut_match_set_name_modules  #404 (line in Coconut source)
                name = _coconut_match_set_name_name  #404 (line in Coconut source)

                return _coconut_tail_call_of(lookup_module)(scope, modules, name)  #404 (line in Coconut source)

        if not _coconut_match_check_4:  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #405 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #405 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1]  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, DCUnqualified if TYPE_CHECKING or _coconut_type(DCUnqualified) is _coconut_type else _coconut_checkable(DCUnqualified)):  #405 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #405 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #405 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_76[0]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_4 = True  #405 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #405 (line in Coconut source)
                        _coconut_match_check_4 = None  #405 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_75, DCUnqualified, 'DCUnqualified', 1, ())  #405 (line in Coconut source)
            if _coconut_match_check_4:  #405 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #405 (line in Coconut source)
                name = _coconut_match_set_name_name  #405 (line in Coconut source)

                _coconut_case_match_to_4 = lookup_name(scope, name)  #406 (line in Coconut source)
                _coconut_case_match_check_4 = False  # type: _coconut.bool  #407 (line in Coconut source)
                if TYPE_CHECKING:  #407 (line in Coconut source)
                    _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #407 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_sentinel  #407 (line in Coconut source)
                    cls = _coconut_sentinel  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #407 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_71[0]  #407 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #407 (line in Coconut source)
                if _coconut_case_match_check_4:  #407 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #407 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #407 (line in Coconut source)
                    return cls  #407 (line in Coconut source)
                if _coconut_case_match_check_4 is False:  #408 (line in Coconut source)
                    if TYPE_CHECKING:  #408 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #408 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #408 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #408 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #408 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #408 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #408 (line in Coconut source)
                        return _coconut_tail_call_of(error)("Data constructor not in scope: " + name)  #408 (line in Coconut source)


                if _coconut_case_match_check_4 is False:  #406 (line in Coconut source)
                    if TYPE_CHECKING:  #406 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #406 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #406 (line in Coconut source)
                            _coconut.match_already_handled()  #406 (line in Coconut source)
                        else:  #406 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_4)  #406 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_4)  #406 (line in Coconut source)

                raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_4)  #406 (line in Coconut source)


        if not _coconut_match_check_4:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constructor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #402 (line in Coconut source)




def _is_made_by(constr: T.Any, x: T.Any) -> bool:  #411 (line in Coconut source)
    """Whether constr, which is a class or a value such as True, made x."""  #412 (line in Coconut source)
    return (isinstance)(x, constr) if (_coconut.isinstance)(constr, type) else x == constr  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_made_by)  #411 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def _fields_of(constr: T.Any) -> _coconut.typing.Sequence[str]:  #416 (line in Coconut source)
    if (_coconut.isinstance)(constr, type):  #417 (line in Coconut source)
        return _coconut_tail_call_of(field_names)(constr)  #417 (line in Coconut source)
    return []  #417 (line in Coconut source)


# The kinds of templates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #416 (line in Coconut source)


@memoize(maxsize=256)  #423 (line in Coconut source)
@_coconut_tco  #424 (line in Coconut source)
@_coconut_lazy_annotated  #424 (line in Coconut source)
def _parsed(settings: HamletSettings, s: str) -> Either[str, _coconut.typing.Sequence[Doc]]:  #424 (line in Coconut source)
    return _coconut_tail_call_of(parseDoc(settings, s).__fmap__)(_coconut.operator.itemgetter((1)))  #425 (line in Coconut source)



@_coconut_tco  #428 (line in Coconut source)
def docFromString(settings: HamletSettings, s: str) -> _coconut.typing.Sequence[Doc]:  #428 (line in Coconut source)
    """
    docFromString :: HamletSettings -> String -> [Doc]
    """  #431 (line in Coconut source)
    _coconut_case_match_to_5 = _parsed(  #432 (line in Coconut source)
        settings._replace(hamletDoctypeNames=tuple(settings.hamletDoctypeNames)),  #433 (line in Coconut source)
        s)  #434 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #436 (line in Coconut source)
    if TYPE_CHECKING:  #436 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #436 (line in Coconut source)
        _coconut_match_set_name_docs = _coconut_sentinel  #436 (line in Coconut source)
        docs = _coconut_sentinel  #436 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #436 (line in Coconut source)
        _coconut_match_temp_77 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #436 (line in Coconut source)
        if _coconut_match_temp_77 is not None:  #436 (line in Coconut source)
            _coconut_match_set_name_docs = _coconut_match_temp_77[0]  #436 (line in Coconut source)
            _coconut_case_match_check_5 = True  #436 (line in Coconut source)
    if _coconut_case_match_check_5:  #436 (line in Coconut source)
        docs = _coconut_match_set_name_docs  #436 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #436 (line in Coconut source)
        return docs  #436 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #437 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #437 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #437 (line in Coconut source)
            err = _coconut_sentinel  #437 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #437 (line in Coconut source)
            _coconut_match_temp_78 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
            if _coconut_match_temp_78 is not None:  #437 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_78[0]  #437 (line in Coconut source)
                _coconut_case_match_check_5 = True  #437 (line in Coconut source)
        if _coconut_case_match_check_5:  #437 (line in Coconut source)
            err = _coconut_match_set_name_err  #437 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #437 (line in Coconut source)
            return _coconut_tail_call_of(error)(err)  #437 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #432 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #432 (line in Coconut source)
                _coconut.match_already_handled()  #432 (line in Coconut source)
            else:  #432 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #432 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #432 (line in Coconut source)

    raise _coconut_MatchError('match _parsed(settings._replace(hamletDoctypeNames=tuple(settings.hamletDoctypeNames)), s):', _coconut_case_match_to_5)  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(docFromString)  #428 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def _template(  #440 (line in Coconut source)
    rules: HamletRules,  #441 (line in Coconut source)
    settings: HamletSettings,  #442 (line in Coconut source)
    s: str,  #443 (line in Coconut source)
    scopes: T.Tuple[Scope, ...],  #444 (line in Coconut source)
    names: Scope  #445 (line in Coconut source)
    ) -> T.Any:  #446 (line in Coconut source)
    _coconut_where_docs_0 = docFromString(settings, s)  #447 (line in Coconut source)
    _coconut_where_scope_0 = make_scope(scopes, names)  #448 (line in Coconut source)


    return _coconut_tail_call_of(rules.hrWithEnv)(lambda env: _run_docs(_Run(rules, env), _coconut_where_scope_0, _coconut_where_docs_0))  #446 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_template)  #440 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def hamletWithSettings(  #451 (line in Coconut source)
    rules: HamletRules,  #452 (line in Coconut source)
    settings: HamletSettings,  #453 (line in Coconut source)
    s: str, /,  #454 (line in Coconut source)
    *scopes: Scope,  #456 (line in Coconut source)
    **names: T.Any  #457 (line in Coconut source)
    ) -> T.Any:  #458 (line in Coconut source)
    """
    hamletWithSettings :: HamletRules -> HamletSettings -> QuasiQuoter
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(_template)(rules, settings, s, scopes, names)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletWithSettings)  #451 (line in Coconut source)


hamletFromString = hamletWithSettings  #465 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def hamletFileWithSettings(  #468 (line in Coconut source)
    rules: HamletRules,  #469 (line in Coconut source)
    settings: HamletSettings,  #470 (line in Coconut source)
    path: str, /,  #471 (line in Coconut source)
    *scopes: Scope,  #473 (line in Coconut source)
    **names: T.Any  #474 (line in Coconut source)
    ) -> T.Any:  #475 (line in Coconut source)
    """
    hamletFileWithSettings :: HamletRules -> HamletSettings -> FilePath -> Q Exp
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(_template)(rules, settings, read_template(path), scopes, names)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFileWithSettings)  #468 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def hamletFileReloadWithSettings(  #482 (line in Coconut source)
    rules: HamletRules,  #483 (line in Coconut source)
    settings: HamletSettings,  #484 (line in Coconut source)
    path: str, /,  #485 (line in Coconut source)
    *scopes: Scope,  #487 (line in Coconut source)
    **names: T.Any  #488 (line in Coconut source)
    ) -> T.Any:  #489 (line in Coconut source)
    """
    hamletFileReloadWithSettings :: HamletRules -> HamletSettings -> FilePath -> Q Exp
    """  #492 (line in Coconut source)
    _coconut_where_scope_1 = make_scope(scopes, names)  #498 (line in Coconut source)


    return _coconut_tail_call_of(rules.hrWithEnv)(  #493 (line in Coconut source)
        lambda env: _run_docs(  #494 (line in Coconut source)
            _Run(rules, env), _coconut_where_scope_1, docFromString(settings, read_template(path))))  #495 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFileReloadWithSettings)  #482 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def shamlet(s: str, /, *scopes: Scope, **names: T.Any) -> Html:  #501 (line in Coconut source)
    """
    shamlet :: QuasiQuoter
    -- HTML with no URLs in it
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(htmlRules, defaultHamletSettings, s, *scopes, **names)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shamlet)  #501 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def xshamlet(s: str, /, *scopes: Scope, **names: T.Any) -> Html:  #509 (line in Coconut source)
    """
    xshamlet :: QuasiQuoter
    -- like shamlet, for XHTML
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(htmlRules, xhtmlHamletSettings, s, *scopes, **names)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xshamlet)  #509 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def hamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #517 (line in Coconut source)
    """
    hamlet :: QuasiQuoter
    -- HTML with URLs in it, as a function of what renders them
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(hamletRules, defaultHamletSettings, s, *scopes, **names)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamlet)  #517 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def xhamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #525 (line in Coconut source)
    """
    xhamlet :: QuasiQuoter
    -- like hamlet, for XHTML
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(hamletRules, xhtmlHamletSettings, s, *scopes, **names)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xhamlet)  #525 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def ihamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrlI18n[T.Any, T.Any]:  #533 (line in Coconut source)
    """
    ihamlet :: QuasiQuoter
    -- HTML with messages and URLs in it
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(ihamletRules, defaultHamletSettings, s, *scopes, **names)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ihamlet)  #533 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def ixhamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrlI18n[T.Any, T.Any]:  #541 (line in Coconut source)
    """
    ixhamlet :: QuasiQuoter
    -- like ihamlet, for XHTML
    """  #545 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(ihamletRules, xhtmlHamletSettings, s, *scopes, **names)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixhamlet)  #541 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def shamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> Html:  #549 (line in Coconut source)
    """
    shamletFile :: FilePath -> Q Exp
    -- shamlet, with a template from a file
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(htmlRules, defaultHamletSettings, path, *scopes, **names)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shamletFile)  #549 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def xshamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> Html:  #557 (line in Coconut source)
    """
    xshamletFile :: FilePath -> Q Exp
    -- xshamlet, with a template from a file
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(htmlRules, xhtmlHamletSettings, path, *scopes, **names)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xshamletFile)  #557 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def hamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #565 (line in Coconut source)
    """
    hamletFile :: FilePath -> Q Exp
    -- hamlet, with a template from a file
    """  #569 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(hamletRules, defaultHamletSettings, path, *scopes, **names)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFile)  #565 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def xhamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #573 (line in Coconut source)
    """
    xhamletFile :: FilePath -> Q Exp
    -- xhamlet, with a template from a file
    """  #577 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(hamletRules, xhtmlHamletSettings, path, *scopes, **names)  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xhamletFile)  #573 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def ihamletFile(  #581 (line in Coconut source)
    path: str, /,  #582 (line in Coconut source)
    *scopes: Scope,  #584 (line in Coconut source)
    **names: T.Any  #585 (line in Coconut source)
    ) -> HtmlUrlI18n[T.Any, T.Any]:  #586 (line in Coconut source)
    """
    ihamletFile :: FilePath -> Q Exp
    -- ihamlet, with a template from a file
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(ihamletRules, defaultHamletSettings, path, *scopes, **names)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ihamletFile)  #581 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def hamletFileReload(path: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #594 (line in Coconut source)
    """
    hamletFileReload :: FilePath -> Q Exp
    -- hamlet, with a file that's read each time it's rendered
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileReloadWithSettings)(  #599 (line in Coconut source)
        hamletRules, defaultHamletSettings, path, *scopes, **names)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFileReload)  #594 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def ihamletFileReload(  #604 (line in Coconut source)
    path: str, /,  #605 (line in Coconut source)
    *scopes: Scope,  #607 (line in Coconut source)
    **names: T.Any  #608 (line in Coconut source)
    ) -> HtmlUrlI18n[T.Any, T.Any]:  #609 (line in Coconut source)
    """
    ihamletFileReload :: FilePath -> Q Exp
    -- ihamlet, with a file that's read each time it's rendered
    """  #613 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileReloadWithSettings)(  #614 (line in Coconut source)
        ihamletRules, defaultHamletSettings, path, *scopes, **names)  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ihamletFileReload)  #604 (line in Coconut source)


_coconut_typevar_U_3 = _coconut.typing.TypeVar("_coconut_typevar_U_3", infer_variance=True)  #619 (line in Coconut source)

def asHtmlUrl(template: HtmlUrl[_coconut_typevar_U_3]) -> HtmlUrl[_coconut_typevar_U_3]:  #619 (line in Coconut source)
    """
    asHtmlUrl :: HtmlUrl url -> HtmlUrl url
    """  #622 (line in Coconut source)
    return template  #623 (line in Coconut source)


# For code that Haskell's templates are compiled to:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHtmlUrl)  #619 (line in Coconut source)


def condH(conds: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, T.Any])], otherwise: Maybe[T.Any]) -> T.Any:  #629 (line in Coconut source)
    """
    condH :: Monad m => [(Bool, m ())] -> Maybe (m ()) -> m ()
    """  #632 (line in Coconut source)
    return next((m for cond, m in conds if cond), fromMaybe(pure(()), otherwise))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condH)  #629 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #636 (line in Coconut source)

@_coconut_tco  #639 (line in Coconut source)
def maybeH(mx: Maybe[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], otherwise: Maybe[T.Any]) -> T.Any:  #636 (line in Coconut source)
    """
    maybeH :: Monad m => Maybe v -> (v -> m ()) -> Maybe (m ()) -> m ()
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(fromMaybe(pure(()), otherwise), func, mx)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeH)  #636 (line in Coconut source)


__all__ = [  #643 (line in Coconut source)
    "Html",  #644 (line in Coconut source)
    "shamlet",  #645 (line in Coconut source)
    "xshamlet",  #646 (line in Coconut source)
    "hamlet",  #647 (line in Coconut source)
    "xhamlet",  #648 (line in Coconut source)
    "ihamlet",  #649 (line in Coconut source)
    "ixhamlet",  #650 (line in Coconut source)
    "shamletFile",  #651 (line in Coconut source)
    "xshamletFile",  #652 (line in Coconut source)
    "hamletFile",  #653 (line in Coconut source)
    "xhamletFile",  #654 (line in Coconut source)
    "ihamletFile",  #655 (line in Coconut source)
    "hamletFileReload",  #656 (line in Coconut source)
    "ihamletFileReload",  #657 (line in Coconut source)
    "HtmlUrl",  #658 (line in Coconut source)
    "Render",  #659 (line in Coconut source)
    "HtmlUrlI18n",  #660 (line in Coconut source)
    "Translate",  #661 (line in Coconut source)
    "toAttributes",  #662 (line in Coconut source)
    "attrsToHtml",  #663 (line in Coconut source)
    "HamletSettings",  #664 (line in Coconut source)
    "NewlineStyle",  #665 (line in Coconut source)
    "NoNewlines",  #666 (line in Coconut source)
    "NewlinesText",  #667 (line in Coconut source)
    "AlwaysNewlines",  #668 (line in Coconut source)
    "DefaultNewlineStyle",  #669 (line in Coconut source)
    "CloseStyle",  #670 (line in Coconut source)
    "NoClose",  #671 (line in Coconut source)
    "CloseInside",  #672 (line in Coconut source)
    "CloseSeparate",  #673 (line in Coconut source)
    "hamletWithSettings",  #674 (line in Coconut source)
    "hamletFileWithSettings",  #675 (line in Coconut source)
    "hamletFileReloadWithSettings",  #676 (line in Coconut source)
    "defaultHamletSettings",  #677 (line in Coconut source)
    "xhtmlHamletSettings",  #678 (line in Coconut source)
    "Env",  #679 (line in Coconut source)
    "HamletRules",  #680 (line in Coconut source)
    "hamletRules",  #681 (line in Coconut source)
    "ihamletRules",  #682 (line in Coconut source)
    "htmlRules",  #683 (line in Coconut source)
    "condH",  #684 (line in Coconut source)
    "maybeH",  #685 (line in Coconut source)
    "asHtmlUrl",  #686 (line in Coconut source)
    "hamletFromString"]  #687 (line in Coconut source)
