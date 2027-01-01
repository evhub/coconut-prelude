#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdea5049e

# Compiled with Coconut version 3.4.0-post_dev141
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

class HamletRules(_coconut.NamedTuple("HamletRules", [("hrFromHtml", '_coconut.typing.Callable[[Html], T.Any]'), ("hrWithEnv", '_coconut.typing.Callable[[_coconut.typing.Callable[[Env], T.Any]], T.Any]'), ("hrEmbed", '_coconut.typing.Callable[[Env, T.Any], T.Any]'), ("hrJoin", '_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]')])):  #177 (line in Coconut source)
    """
    data HamletRules = HamletRules
        { hrFromHtml :: Html -> m ()
        , hrWithEnv :: (Env -> m ()) -> template
        , hrEmbed :: Env -> template -> m ()
        , hrJoin :: [m ()] -> m ()
        }
    -- how to make a type of template: m is a monad that has HTML in it, such
    --  as Html itself. (In Haskell, these are the code that does this, and
    --  parts are always joined with >>.)
    """  #193 (line in Coconut source)


    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('hrFromHtml', 'hrWithEnv', 'hrEmbed', 'hrJoin')  #177 (line in Coconut source)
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
        hrJoin: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hrFromHtml, hrWithEnv, hrEmbed, hrJoin,) = _coconut.data_field_getters(4)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    def __new__(cls,  #177 (line in Coconut source)
        hrFromHtml: _coconut.typing.Callable[[Html], T.Any],  #178 (line in Coconut source)
        hrWithEnv: _coconut.typing.Callable[[_coconut.typing.Callable[[Env], T.Any]], T.Any],  #179 (line in Coconut source)
        hrEmbed: _coconut.typing.Callable[[Env, T.Any], T.Any],  #180 (line in Coconut source)
        hrJoin: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]=_coconut_partial(reduce, seqM)):  #181 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (hrFromHtml, hrWithEnv, hrEmbed, hrJoin))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #177 (line in Coconut source)
        _field_defaults = {"hrJoin": __new__.__defaults__[0]}  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hrFromHtml', 'hrWithEnv', 'hrEmbed', 'hrJoin'))  #177 (line in Coconut source)

_no_env = Env(nothing, nothing)  #196 (line in Coconut source)


#: htmlRules :: HamletRules
#: -- for Html
htmlRules = HamletRules(ident, lambda f: f(_no_env), lambda _, html: toHtml(html))  #201 (line in Coconut source)

#: hamletRules :: HamletRules
#: -- for HtmlUrl
hamletRules = HamletRules(  #205 (line in Coconut source)
    ident,  #206 (line in Coconut source)
    lambda f: lambda render: f(Env(Just(render), nothing)),  #207 (line in Coconut source)
    lambda env, template: template(env.urlRender.x))  #208 (line in Coconut source)

#: ihamletRules :: HamletRules
#: -- for HtmlUrlI18n
ihamletRules = HamletRules(  #213 (line in Coconut source)
    ident,  #214 (line in Coconut source)
    lambda f: lambda translate, render: f(Env(Just(render), Just(translate))),  #215 (line in Coconut source)
    lambda env, template: template(env.msgRender.x, env.urlRender.x))  #216 (line in Coconut source)


# Running templates:


class _Run(_coconut.NamedTuple("_Run", [("rules", 'HamletRules'), ("env", 'Env')])):  #223 (line in Coconut source)
    """How a template is being run."""  #224 (line in Coconut source)


    __slots__ = ()  #223 (line in Coconut source)
    _coconut_is_data = True  #223 (line in Coconut source)
    __match_args__ = ('rules', 'env')  #223 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #223 (line in Coconut source)
    def __eq__(self, other):  #223 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #223 (line in Coconut source)
    def __hash__(self):  #223 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        rules: HamletRules  #223 (line in Coconut source)
        env: Env  #223 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #223 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #223 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #223 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #223 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #223 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rules, env,) = _coconut.data_field_getters(2)  #223 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #223 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rules', 'env'))  #223 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def _run_docs(run: _Run, scope: Scope, docs: _coconut.typing.Sequence[Doc]) -> T.Any:  #227 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(run, [_run_doc(run, scope, doc) for doc in docs])  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_docs)  #227 (line in Coconut source)


if TYPE_CHECKING:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    def _run_doc(run: _Run, scope: Scope, doc: Doc) -> T.Any:  #231 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #231 (line in Coconut source)
            if _coconut.isinstance(doc, _coconut.unhandled_data_type(DocContent, 1)[0] or DocContent) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocForall, 3)[0] or DocForall) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocWith, 2)[0] or DocWith) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocMaybe, 4)[0] or DocMaybe) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocCond, 2)[0] or DocCond) or _coconut.isinstance(doc, _coconut.unhandled_data_type(DocCase, 2)[0] or DocCase):  #231 (line in Coconut source)
                pass  #231 (line in Coconut source)
            elif _coconut.isinstance(doc, _coconut.unhandled_data_type(DocComponent, 3)[0] or DocComponent):  #231 (line in Coconut source)
                _coconut.match_unhandled(doc)  #231 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[0]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #231 (line in Coconut source)
                    pass  #231 (line in Coconut source)
                else:  #231 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #231 (line in Coconut source)
            else:  #231 (line in Coconut source)
                _coconut.match_must_be_total(doc)  #231 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, DocContent, 'DocContent', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DocForall, 'DocForall', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, DocWith, 'DocWith', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, DocComponent, 'DocComponent', 3)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, DocComponent, 'DocComponent', 3)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, DocMaybe, 'DocMaybe', 4)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, DocCond, 'DocCond', 2)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, DocCase, 'DocCase', 2)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        if _coconut.isinstance(doc, DocContent):  #233 (line in Coconut source)
            content = _coconut.data_fields_tuple(_coconut.fields_of(DocContent)(doc))[0]  #233 (line in Coconut source)
            return _run_content(run, scope, content)  #233 (line in Coconut source)
        if _coconut.isinstance(doc, DocForall):  #234 (line in Coconut source)
            _coconut_case_deref_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocForall)(doc))[0]  #234 (line in Coconut source)
            _coconut_case_binding_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocForall)(doc))[1]  #234 (line in Coconut source)
            _coconut_case_docs_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocForall)(doc))[2]  #234 (line in Coconut source)
            return _joined(  #234 (line in Coconut source)
                run, [  #235 (line in Coconut source)
                    _run_docs(run, _bound(scope, _coconut_case_binding_0, x), _coconut_case_docs_0)  #237 (line in Coconut source)
                    for x in toList(derefValue(scope, _coconut_case_deref_0))])  #238 (line in Coconut source)
        if _coconut.isinstance(doc, DocWith):  #241 (line in Coconut source)
            bindings = _coconut.data_fields_tuple(_coconut.fields_of(DocWith)(doc))[0]  #241 (line in Coconut source)
            _coconut_case_docs_1 = _coconut.data_fields_tuple(_coconut.fields_of(DocWith)(doc))[1]  #241 (line in Coconut source)
            return _run_docs(  #241 (line in Coconut source)
                run,  #242 (line in Coconut source)
                reduce(  #243 (line in Coconut source)
                    lambda inner, pair: _bound(inner, pair[1], derefValue(inner, pair[0])),  #244 (line in Coconut source)
                    bindings,  #245 (line in Coconut source)
                    scope), _coconut_case_docs_1)  #246 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #250 (line in Coconut source)
        if _coconut.isinstance(doc, DocComponent) and _coconut.bool():  #250 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[0]  #250 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #250 (line in Coconut source)
            _coconut_case_deref_1 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[1]  #250 (line in Coconut source)
            _coconut_case_docs_2 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[2]  #250 (line in Coconut source)
            return run.rules.hrEmbed(  #250 (line in Coconut source)
                run.env,  #251 (line in Coconut source)
                of(  #252 (line in Coconut source)
                    derefValue(scope, _coconut_case_deref_1),  #253 (line in Coconut source)
                    run.rules.hrWithEnv(lambda env: _run_docs(_Run(run.rules, env), scope, _coconut_case_docs_2))))  #254 (line in Coconut source)
        if _coconut.isinstance(doc, DocComponent) and _coconut.bool():  #257 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[0]  #257 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #257 (line in Coconut source)
            _coconut_case_binding_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #257 (line in Coconut source)
            _coconut_case_deref_2 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[1]  #257 (line in Coconut source)
            _coconut_case_docs_3 = _coconut.data_fields_tuple(_coconut.fields_of(DocComponent)(doc))[2]  #257 (line in Coconut source)
            return run.rules.hrEmbed(  #257 (line in Coconut source)
                run.env,  #258 (line in Coconut source)
                of(  #259 (line in Coconut source)
                    derefValue(scope, _coconut_case_deref_2),  #260 (line in Coconut source)
                    lambda x: run.rules.hrWithEnv(  #261 (line in Coconut source)
                        lambda env: _run_docs(_Run(run.rules, env), _bound(scope, _coconut_case_binding_1, x), _coconut_case_docs_3))))  #262 (line in Coconut source)
        if _coconut.isinstance(doc, DocMaybe):  #266 (line in Coconut source)
            _coconut_case_deref_3 = _coconut_sentinel  #266 (line in Coconut source)
            _coconut_case_binding_2 = _coconut.data_fields_tuple(_coconut.fields_of(DocMaybe)(doc))[1]  #266 (line in Coconut source)
            _coconut_case_docs_4 = _coconut.data_fields_tuple(_coconut.fields_of(DocMaybe)(doc))[2]  #266 (line in Coconut source)
            _coconut_case_otherwise_0 = _coconut.data_fields_tuple(_coconut.fields_of(DocMaybe)(doc))[3]  #266 (line in Coconut source)
            _coconut_case_match_to_0 = derefValue(scope, _coconut_case_deref_3)  #267 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #268 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #268 (line in Coconut source)
                _coconut_case_x_2 = _coconut.unmatched  #268 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #268 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #268 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #268 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_case_match_check_0:  #268 (line in Coconut source)
                _coconut_case_x_2 = _coconut_match_set_name_x  #268 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #268 (line in Coconut source)
                return _run_docs(run, _bound(scope, _coconut_case_binding_2, _coconut_case_x_2), _coconut_case_docs_4)  #268 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #269 (line in Coconut source)
                if TYPE_CHECKING:  #269 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #269 (line in Coconut source)
                _coconut_case_match_check_0 = True  #269 (line in Coconut source)
                if _coconut_case_match_check_0:  #269 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #269 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #269 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #269 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #269 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #269 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #269 (line in Coconut source)
                        if _coconut_case_match_to_0 is None:  #269 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #269 (line in Coconut source)

                if _coconut_case_match_check_0 is True:  #269 (line in Coconut source)
                    return _run_docs(run, scope, fromMaybe([], _coconut_case_otherwise_0))  #269 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #270 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)) and _coconut_case_match_to_0 is not None  #270 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_match_to_0  #270 (line in Coconut source)
            return error(f"$maybe needs a Maybe, not {_coconut_case_x_2!r}")  #270 (line in Coconut source)
        if _coconut.isinstance(doc, DocCond):  #271 (line in Coconut source)
            conds = _coconut_sentinel  #271 (line in Coconut source)
            _coconut_case_otherwise_1 = _coconut.data_fields_tuple(_coconut.fields_of(DocCond)(doc))[1]  #271 (line in Coconut source)
            _coconut_where_special_0 = extended(scope, {specialOrIdent: any})  #279 (line in Coconut source)
            return _run_docs(  #271 (line in Coconut source)
                run,  #272 (line in Coconut source)
                scope,  #273 (line in Coconut source)
                next(  #274 (line in Coconut source)
                    (docs for deref, docs in conds if derefValue(_coconut_where_special_0, deref)),  #275 (line in Coconut source)
                    fromMaybe([], _coconut_case_otherwise_1)))  #276 (line in Coconut source)

        if _coconut.isinstance(doc, DocCase):  #280 (line in Coconut source)
            _coconut_case_deref_4 = _coconut_sentinel  #280 (line in Coconut source)
            cases = _coconut.data_fields_tuple(_coconut.fields_of(DocCase)(doc))[1]  #280 (line in Coconut source)
            value = derefValue(scope, _coconut_case_deref_4)  #281 (line in Coconut source)
            matches = (  #282 (line in Coconut source)
                (names, docs)  #283 (line in Coconut source)
                for binding, docs in cases  #284 (line in Coconut source)
                for names in [bindingNames(scope, binding, value),]  #285 (line in Coconut source)
                if names is not None)  #286 (line in Coconut source)
            _coconut_case_match_to_1 = next(matches, None)  #288 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #289 (line in Coconut source)
                _coconut_match_set_name_names = _coconut.unmatched  #289 (line in Coconut source)
                _coconut_match_set_name_docs = _coconut.unmatched  #289 (line in Coconut source)
                names = _coconut.unmatched  #289 (line in Coconut source)
                _coconut_case_docs_5 = _coconut.unmatched  #289 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #289 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_case_match_to_1[0]  #289 (line in Coconut source)
                _coconut_match_set_name_docs = _coconut_case_match_to_1[1]  #289 (line in Coconut source)
                _coconut_case_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_case_match_check_1:  #289 (line in Coconut source)
                names = _coconut_match_set_name_names  #289 (line in Coconut source)
                _coconut_case_docs_5 = _coconut_match_set_name_docs  #289 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #289 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (names, docs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #289 (line in Coconut source)
                return _run_docs(run, extended(scope, names), _coconut_case_docs_5)  #290 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #291 (line in Coconut source)
                return error(f"Non-exhaustive patterns in $case: {value!r}")  #292 (line in Coconut source)



            return None  #280 (line in Coconut source)
        raise _coconut.NotImplementedError  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    @_coconut_match_params('3 run, scope, doc', {"run": '_Run', "scope": 'Scope', "doc": 'Doc', "return": 'T.Any'})  #231 (line in Coconut source)
    def _run_doc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
        if not TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_sentinel  #231 (line in Coconut source)
        if not _coconut_match_check_1:  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #233 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, DocContent if TYPE_CHECKING or _coconut_type(DocContent) is _coconut_type else _coconut_checkable(DocContent)):  #233 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, DocContent, 'DocContent', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_9[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_1 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #233 (line in Coconut source)
                        _coconut_match_check_1 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, DocContent, 'DocContent', 1, ())  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)
                run = _coconut_match_set_name_run  #233 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #233 (line in Coconut source)
                content = _coconut_match_set_name_content  #233 (line in Coconut source)

                return _coconut_tail_call_of(_run_content)(run, scope, content)  #233 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #234 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #234 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, DocForall if TYPE_CHECKING or _coconut_type(DocForall) is _coconut_type else _coconut_checkable(DocForall)):  #234 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, DocForall, 'DocForall', 3)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_11[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_binding = _coconut_match_temp_11[1]  #234 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_11[2]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_1 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #234 (line in Coconut source)
                        _coconut_match_check_1 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, DocForall, 'DocForall', 3, ())  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                run = _coconut_match_set_name_run  #234 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #234 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #234 (line in Coconut source)
                binding = _coconut_match_set_name_binding  #234 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #234 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(  #234 (line in Coconut source)
                    run, [  #235 (line in Coconut source)
                        _run_docs(run, _bound(scope, binding, x), docs)  #237 (line in Coconut source)
                        for x in toList(derefValue(scope, deref))])  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #241 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, DocWith if TYPE_CHECKING or _coconut_type(DocWith) is _coconut_type else _coconut_checkable(DocWith)):  #241 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, DocWith, 'DocWith', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_bindings = _coconut_match_temp_13[0]  #241 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_13[1]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_1 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #241 (line in Coconut source)
                        _coconut_match_check_1 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, DocWith, 'DocWith', 2, ())  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                run = _coconut_match_set_name_run  #241 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #241 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #241 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #241 (line in Coconut source)

                return _coconut_tail_call_of(_run_docs)(  #241 (line in Coconut source)
                    run,  #242 (line in Coconut source)
                    reduce(  #243 (line in Coconut source)
                        lambda inner, pair: _bound(inner, pair[1], derefValue(inner, pair[0])),  #244 (line in Coconut source)
                        bindings,  #245 (line in Coconut source)
                        scope), docs)  #246 (line in Coconut source)

        if not _coconut_match_check_1:  #250 (line in Coconut source)
            if not TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], DocComponent if TYPE_CHECKING or _coconut_type(DocComponent) is _coconut_type else _coconut_checkable(DocComponent))) if _coconut_match_args_len == 3 else False  #250 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #250 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_args[0]  #250 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_args[1]  #250 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[2]  #250 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, DocComponent if TYPE_CHECKING or _coconut_type(DocComponent) is _coconut_type else _coconut_checkable(DocComponent))):  #250 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_14, DocComponent, 'DocComponent', 3)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #250 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_7[0]  #250 (line in Coconut source)
                            _coconut_match_set_name_deref = _coconut_match_temp_7[1]  #250 (line in Coconut source)
                            _coconut_match_set_name_docs = _coconut_match_temp_7[2]  #250 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #250 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #250 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                                        _coconut_match_check_1 = True  #250 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #250 (line in Coconut source)
                                    _coconut_match_check_1 = None  #250 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #250 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #250 (line in Coconut source)
                            _coconut_match_check_1 = None  #250 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, DocComponent, 'DocComponent', 3, ())  #250 (line in Coconut source)
                if _coconut_match_check_1:  #250 (line in Coconut source)
                    run = _coconut_match_set_name_run  #250 (line in Coconut source)
                    scope = _coconut_match_set_name_scope  #250 (line in Coconut source)
                    deref = _coconut_match_set_name_deref  #250 (line in Coconut source)
                    docs = _coconut_match_set_name_docs  #250 (line in Coconut source)

                    return _coconut_tail_call_of(run.rules.hrEmbed)(  #250 (line in Coconut source)
                        run.env,  #251 (line in Coconut source)
                        of(  #252 (line in Coconut source)
                            derefValue(scope, deref),  #253 (line in Coconut source)
                            run.rules.hrWithEnv(lambda env: _run_docs(_Run(run.rules, env), scope, docs))))  #254 (line in Coconut source)

        if not _coconut_match_check_1:  #257 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #257 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_args[0]  #257 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_args[1]  #257 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2]  #257 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, DocComponent if TYPE_CHECKING or _coconut_type(DocComponent) is _coconut_type else _coconut_checkable(DocComponent))):  #257 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, DocComponent, 'DocComponent', 3) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_17 else _coconut_match_temp_17  # type: _coconut_matched_fields  #257 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #257 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18[0]  #257 (line in Coconut source)
                            _coconut_match_set_name_deref = _coconut_match_temp_18[1]  #257 (line in Coconut source)
                            _coconut_match_set_name_docs = _coconut_match_temp_18[2]  #257 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_19, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #257 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                                if _coconut_match_temp_20 is not None:  #257 (line in Coconut source)
                                    _coconut_match_set_name_binding = _coconut_match_temp_20[0]  #257 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                        _coconut_match_check_1 = True  #257 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #257 (line in Coconut source)
                                    _coconut_match_check_1 = None  #257 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_19, Just, 'Just', 1, ())  #257 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #257 (line in Coconut source)
                            _coconut_match_check_1 = None  #257 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, DocComponent, 'DocComponent', 3, ())  #257 (line in Coconut source)
                if _coconut_match_check_1:  #257 (line in Coconut source)
                    run = _coconut_match_set_name_run  #257 (line in Coconut source)
                    scope = _coconut_match_set_name_scope  #257 (line in Coconut source)
                    binding = _coconut_match_set_name_binding  #257 (line in Coconut source)
                    deref = _coconut_match_set_name_deref  #257 (line in Coconut source)
                    docs = _coconut_match_set_name_docs  #257 (line in Coconut source)

                    return _coconut_tail_call_of(run.rules.hrEmbed)(  #257 (line in Coconut source)
                        run.env,  #258 (line in Coconut source)
                        of(  #259 (line in Coconut source)
                            derefValue(scope, deref),  #260 (line in Coconut source)
                            lambda x: run.rules.hrWithEnv(  #261 (line in Coconut source)
                                lambda env: _run_docs(_Run(run.rules, env), _bound(scope, binding, x), docs))))  #262 (line in Coconut source)

        if not _coconut_match_check_1:  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #266 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DocMaybe if TYPE_CHECKING or _coconut_type(DocMaybe) is _coconut_type else _coconut_checkable(DocMaybe)):  #266 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, DocMaybe, 'DocMaybe', 4)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_22[0]  #266 (line in Coconut source)
                        _coconut_match_set_name_binding = _coconut_match_temp_22[1]  #266 (line in Coconut source)
                        _coconut_match_set_name_docs = _coconut_match_temp_22[2]  #266 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_22[3]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_1 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #266 (line in Coconut source)
                        _coconut_match_check_1 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, DocMaybe, 'DocMaybe', 4, ())  #266 (line in Coconut source)
            if _coconut_match_check_1:  #266 (line in Coconut source)
                run = _coconut_match_set_name_run  #266 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #266 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #266 (line in Coconut source)
                binding = _coconut_match_set_name_binding  #266 (line in Coconut source)
                docs = _coconut_match_set_name_docs  #266 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #266 (line in Coconut source)

                _coconut_case_match_to_0 = derefValue(scope, deref)  #267 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #268 (line in Coconut source)
                if TYPE_CHECKING:  #268 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #268 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #268 (line in Coconut source)
                    x = _coconut.unmatched  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #268 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #268 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #268 (line in Coconut source)
                if _coconut_case_match_check_0:  #268 (line in Coconut source)
                    x = _coconut_match_set_name_x  #268 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #268 (line in Coconut source)
                    return _coconut_tail_call_of(_run_docs)(run, _bound(scope, binding, x), docs)  #268 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #269 (line in Coconut source)
                    if TYPE_CHECKING:  #269 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #269 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #269 (line in Coconut source)
                    if _coconut_case_match_check_0:  #269 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #269 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #269 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #269 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                                if _coconut_match_temp_6 is not None:  #269 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #269 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #269 (line in Coconut source)
                            if _coconut_case_match_to_0 is None:  #269 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #269 (line in Coconut source)

                    if _coconut_case_match_check_0 is True:  #269 (line in Coconut source)
                        return _coconut_tail_call_of(_run_docs)(run, scope, fromMaybe([], otherwise))  #269 (line in Coconut source)
                if TYPE_CHECKING:  #270 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #270 (line in Coconut source)
                    assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)) and _coconut_case_match_to_0 is not None  #270 (line in Coconut source)
                x = _coconut_case_match_to_0  #270 (line in Coconut source)
                return _coconut_tail_call_of(error)(f"$maybe needs a Maybe, not {x!r}")  #270 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #271 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #271 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #271 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, DocCond if TYPE_CHECKING or _coconut_type(DocCond) is _coconut_type else _coconut_checkable(DocCond)):  #271 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, DocCond, 'DocCond', 2)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_conds = _coconut_match_temp_24[0]  #271 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_24[1]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_1 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #271 (line in Coconut source)
                        _coconut_match_check_1 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, DocCond, 'DocCond', 2, ())  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)
                run = _coconut_match_set_name_run  #271 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #271 (line in Coconut source)
                conds = _coconut_match_set_name_conds  #271 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #271 (line in Coconut source)

                _coconut_where_special_0 = extended(scope, {specialOrIdent: any})  #279 (line in Coconut source)
                return _coconut_tail_call_of(_run_docs)(  #271 (line in Coconut source)
                    run,  #272 (line in Coconut source)
                    scope,  #273 (line in Coconut source)
                    next(  #274 (line in Coconut source)
                        (docs for deref, docs in conds if derefValue(_coconut_where_special_0, deref)),  #275 (line in Coconut source)
                        fromMaybe([], otherwise)))  #276 (line in Coconut source)


        if not _coconut_match_check_1:  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #280 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DocCase if TYPE_CHECKING or _coconut_type(DocCase) is _coconut_type else _coconut_checkable(DocCase)):  #280 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, DocCase, 'DocCase', 2)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #280 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_26[0]  #280 (line in Coconut source)
                        _coconut_match_set_name_cases = _coconut_match_temp_26[1]  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_1 = True  #280 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #280 (line in Coconut source)
                        _coconut_match_check_1 = None  #280 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, DocCase, 'DocCase', 2, ())  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                run = _coconut_match_set_name_run  #280 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #280 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #280 (line in Coconut source)
                cases = _coconut_match_set_name_cases  #280 (line in Coconut source)

                value = derefValue(scope, deref)  #281 (line in Coconut source)
                matches = (  #282 (line in Coconut source)
                    (names, docs)  #283 (line in Coconut source)
                    for binding, docs in cases  #284 (line in Coconut source)
                    for names in [bindingNames(scope, binding, value),]  #285 (line in Coconut source)
                    if names is not None)  #286 (line in Coconut source)
                _coconut_case_match_to_1 = next(matches, None)  #288 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #289 (line in Coconut source)
                if TYPE_CHECKING:  #289 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #289 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut.unmatched  #289 (line in Coconut source)
                    _coconut_match_set_name_docs = _coconut.unmatched  #289 (line in Coconut source)
                    names = _coconut.unmatched  #289 (line in Coconut source)
                    docs = _coconut.unmatched  #289 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #289 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_case_match_to_1[0]  #289 (line in Coconut source)
                    _coconut_match_set_name_docs = _coconut_case_match_to_1[1]  #289 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #289 (line in Coconut source)
                if _coconut_case_match_check_1:  #289 (line in Coconut source)
                    names = _coconut_match_set_name_names  #289 (line in Coconut source)
                    docs = _coconut_match_set_name_docs  #289 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #289 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (names, docs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #289 (line in Coconut source)
                    return _coconut_tail_call_of(_run_docs)(run, extended(scope, names), docs)  #290 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #291 (line in Coconut source)
                    return _coconut_tail_call_of(error)(f"Non-exhaustive patterns in $case: {value!r}")  #292 (line in Coconut source)



        if not _coconut_match_check_1:  #231 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_doc', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #231 (line in Coconut source)




@_coconut_tco  #295 (line in Coconut source)
def _joined(run: _Run, results: _coconut.typing.Sequence[T.Any]) -> T.Any:  #295 (line in Coconut source)
    if results:  #296 (line in Coconut source)
        return _coconut_tail_call_of(run.rules.hrJoin)(results)  #296 (line in Coconut source)
    return _coconut_tail_call_of(run.rules.hrFromHtml)(toHtml(""))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #295 (line in Coconut source)


if TYPE_CHECKING:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    def _run_content(run: _Run, scope: Scope, content: Content) -> T.Any:  #299 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #299 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(ContentRaw, 1)[0] or ContentRaw) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentVar, 1)[0] or ContentVar) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentUrl, 2)[0] or ContentUrl) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentEmbed, 1)[0] or ContentEmbed) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentMsg, 1)[0] or ContentMsg) or _coconut.isinstance(content, _coconut.unhandled_data_type(ContentAttrs, 1)[0] or ContentAttrs):  #299 (line in Coconut source)
                pass  #299 (line in Coconut source)
            else:  #299 (line in Coconut source)
                _coconut.match_must_be_total(content)  #299 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, ContentVar, 'ContentVar', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ContentUrl, 'ContentUrl', 2)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ContentEmbed, 'ContentEmbed', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, ContentMsg, 'ContentMsg', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, ContentAttrs, 'ContentAttrs', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        if _coconut.isinstance(content, ContentRaw):  #301 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(ContentRaw)(content))[0]  #301 (line in Coconut source)
            return run.rules.hrFromHtml(preEscapedString(s))  #301 (line in Coconut source)
        if _coconut.isinstance(content, ContentVar):  #302 (line in Coconut source)
            _coconut_case_deref_5 = _coconut.data_fields_tuple(_coconut.fields_of(ContentVar)(content))[0]  #302 (line in Coconut source)
            return run.rules.hrFromHtml(toHtml(derefValue(scope, _coconut_case_deref_5)))  #303 (line in Coconut source)
        if _coconut.isinstance(content, ContentUrl):  #304 (line in Coconut source)
            params = _coconut.data_fields_tuple(_coconut.fields_of(ContentUrl)(content))[0]  #304 (line in Coconut source)
            _coconut_case_deref_6 = _coconut.data_fields_tuple(_coconut.fields_of(ContentUrl)(content))[1]  #304 (line in Coconut source)
            _coconut_case_match_to_2 = run.env.urlRender  #305 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #306 (line in Coconut source)
                _coconut_match_set_name_render = _coconut.unmatched  #306 (line in Coconut source)
                render = _coconut.unmatched  #306 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #306 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                if _coconut_match_temp_27 is not None:  #306 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_27[0]  #306 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #306 (line in Coconut source)
            if _coconut_case_match_check_2:  #306 (line in Coconut source)
                render = _coconut_match_set_name_render  #306 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #306 (line in Coconut source)
                return run.rules.hrFromHtml(  #306 (line in Coconut source)
                    toHtml(  #307 (line in Coconut source)
                        render(*derefValue(scope, _coconut_case_deref_6))  #308 (line in Coconut source)
                        if params  #309 (line in Coconut source)
                        else render(derefValue(scope, _coconut_case_deref_6), [])))  #310 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #313 (line in Coconut source)
                if TYPE_CHECKING:  #313 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #313 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #313 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #313 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #313 (line in Coconut source)
                    return error("URL interpolation used, but no URL renderer provided")  #314 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #305 (line in Coconut source)
                if TYPE_CHECKING:  #305 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #305 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #305 (line in Coconut source)
                        _coconut.match_already_handled()  #305 (line in Coconut source)
                    else:  #305 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #305 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #305 (line in Coconut source)

            raise _coconut_MatchError('match run.env.urlRender:', _coconut_case_match_to_2)  #305 (line in Coconut source)

        if _coconut.isinstance(content, ContentEmbed):  #315 (line in Coconut source)
            _coconut_case_deref_7 = _coconut.data_fields_tuple(_coconut.fields_of(ContentEmbed)(content))[0]  #315 (line in Coconut source)
            return run.rules.hrEmbed(run.env, derefValue(scope, _coconut_case_deref_7))  #316 (line in Coconut source)
        if _coconut.isinstance(content, ContentMsg):  #317 (line in Coconut source)
            _coconut_case_deref_8 = _coconut.data_fields_tuple(_coconut.fields_of(ContentMsg)(content))[0]  #317 (line in Coconut source)
            _coconut_case_match_to_3 = run.env.msgRender  #318 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #319 (line in Coconut source)
                _coconut_match_set_name_translate = _coconut.unmatched  #319 (line in Coconut source)
                translate = _coconut.unmatched  #319 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #319 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #319 (line in Coconut source)
                    _coconut_match_set_name_translate = _coconut_match_temp_29[0]  #319 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #319 (line in Coconut source)
            if _coconut_case_match_check_3:  #319 (line in Coconut source)
                translate = _coconut_match_set_name_translate  #319 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #319 (line in Coconut source)
                return run.rules.hrFromHtml(translate(derefValue(scope, _coconut_case_deref_8)))  #320 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #321 (line in Coconut source)
                if TYPE_CHECKING:  #321 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #321 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #321 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #321 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #321 (line in Coconut source)
                    return error("Message interpolation used, but no message renderer provided")  #322 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #318 (line in Coconut source)
                if TYPE_CHECKING:  #318 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #318 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #318 (line in Coconut source)
                        _coconut.match_already_handled()  #318 (line in Coconut source)
                    else:  #318 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #318 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #318 (line in Coconut source)

            raise _coconut_MatchError('match run.env.msgRender:', _coconut_case_match_to_3)  #318 (line in Coconut source)

        if _coconut.isinstance(content, ContentAttrs):  #323 (line in Coconut source)
            _coconut_case_deref_9 = _coconut.data_fields_tuple(_coconut.fields_of(ContentAttrs)(content))[0]  #323 (line in Coconut source)
            return run.rules.hrFromHtml(attrsToHtml(toAttributes(derefValue(scope, _coconut_case_deref_9))))  #324 (line in Coconut source)


        # Patterns:


        raise _coconut.NotImplementedError  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    @_coconut_match_params('3 run, scope, content', {"run": '_Run', "scope": 'Scope', "content": 'Content', "return": 'T.Any'})  #299 (line in Coconut source)
    def _run_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        if not _coconut_match_check_2:  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #301 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, ContentRaw if TYPE_CHECKING or _coconut_type(ContentRaw) is _coconut_type else _coconut_checkable(ContentRaw)):  #301 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, ContentRaw, 'ContentRaw', 1)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_32[0]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_2 = True  #301 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #301 (line in Coconut source)
                        _coconut_match_check_2 = None  #301 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, ContentRaw, 'ContentRaw', 1, ())  #301 (line in Coconut source)
            if _coconut_match_check_2:  #301 (line in Coconut source)
                run = _coconut_match_set_name_run  #301 (line in Coconut source)
                s = _coconut_match_set_name_s  #301 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrFromHtml)(preEscapedString(s))  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #302 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #302 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #302 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, ContentVar if TYPE_CHECKING or _coconut_type(ContentVar) is _coconut_type else _coconut_checkable(ContentVar)):  #302 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, ContentVar, 'ContentVar', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_34[0]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_2 = True  #302 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #302 (line in Coconut source)
                        _coconut_match_check_2 = None  #302 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, ContentVar, 'ContentVar', 1, ())  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)
                run = _coconut_match_set_name_run  #302 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #302 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #302 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrFromHtml)(toHtml(derefValue(scope, deref)))  #303 (line in Coconut source)

        if not _coconut_match_check_2:  #304 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #304 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #304 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #304 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #304 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, ContentUrl if TYPE_CHECKING or _coconut_type(ContentUrl) is _coconut_type else _coconut_checkable(ContentUrl)):  #304 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, ContentUrl, 'ContentUrl', 2)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #304 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_36[0]  #304 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_36[1]  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_2 = True  #304 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #304 (line in Coconut source)
                        _coconut_match_check_2 = None  #304 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_35, ContentUrl, 'ContentUrl', 2, ())  #304 (line in Coconut source)
            if _coconut_match_check_2:  #304 (line in Coconut source)
                run = _coconut_match_set_name_run  #304 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #304 (line in Coconut source)
                params = _coconut_match_set_name_params  #304 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #304 (line in Coconut source)

                _coconut_case_match_to_2 = run.env.urlRender  #305 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #306 (line in Coconut source)
                if TYPE_CHECKING:  #306 (line in Coconut source)
                    _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #306 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut.unmatched  #306 (line in Coconut source)
                    render = _coconut.unmatched  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #306 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_render = _coconut_match_temp_27[0]  #306 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #306 (line in Coconut source)
                if _coconut_case_match_check_2:  #306 (line in Coconut source)
                    render = _coconut_match_set_name_render  #306 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #306 (line in Coconut source)
                    return _coconut_tail_call_of(run.rules.hrFromHtml)(  #306 (line in Coconut source)
                        toHtml(  #307 (line in Coconut source)
                            render(*derefValue(scope, deref))  #308 (line in Coconut source)
                            if params  #309 (line in Coconut source)
                            else render(derefValue(scope, deref), [])))  #310 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #313 (line in Coconut source)
                    if TYPE_CHECKING:  #313 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #313 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #313 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #313 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #313 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #313 (line in Coconut source)
                        return _coconut_tail_call_of(error)("URL interpolation used, but no URL renderer provided")  #314 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #305 (line in Coconut source)
                    if TYPE_CHECKING:  #305 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #305 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #305 (line in Coconut source)
                            _coconut.match_already_handled()  #305 (line in Coconut source)
                        else:  #305 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_2)  #305 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_2)  #305 (line in Coconut source)

                raise _coconut_MatchError('match run.env.urlRender:', _coconut_case_match_to_2)  #305 (line in Coconut source)


        if not _coconut_match_check_2:  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #315 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #315 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, ContentEmbed if TYPE_CHECKING or _coconut_type(ContentEmbed) is _coconut_type else _coconut_checkable(ContentEmbed)):  #315 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, ContentEmbed, 'ContentEmbed', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_38[0]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_2 = True  #315 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #315 (line in Coconut source)
                        _coconut_match_check_2 = None  #315 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_37, ContentEmbed, 'ContentEmbed', 1, ())  #315 (line in Coconut source)
            if _coconut_match_check_2:  #315 (line in Coconut source)
                run = _coconut_match_set_name_run  #315 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #315 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #315 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrEmbed)(run.env, derefValue(scope, deref))  #316 (line in Coconut source)

        if not _coconut_match_check_2:  #317 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #317 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #317 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, ContentMsg if TYPE_CHECKING or _coconut_type(ContentMsg) is _coconut_type else _coconut_checkable(ContentMsg)):  #317 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, ContentMsg, 'ContentMsg', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_40[0]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_2 = True  #317 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #317 (line in Coconut source)
                        _coconut_match_check_2 = None  #317 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_39, ContentMsg, 'ContentMsg', 1, ())  #317 (line in Coconut source)
            if _coconut_match_check_2:  #317 (line in Coconut source)
                run = _coconut_match_set_name_run  #317 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #317 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #317 (line in Coconut source)

                _coconut_case_match_to_3 = run.env.msgRender  #318 (line in Coconut source)
                _coconut_case_match_check_3 = False  # type: _coconut.bool  #319 (line in Coconut source)
                if TYPE_CHECKING:  #319 (line in Coconut source)
                    _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #319 (line in Coconut source)
                    _coconut_match_set_name_translate = _coconut.unmatched  #319 (line in Coconut source)
                    translate = _coconut.unmatched  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #319 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #319 (line in Coconut source)
                        _coconut_match_set_name_translate = _coconut_match_temp_29[0]  #319 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #319 (line in Coconut source)
                if _coconut_case_match_check_3:  #319 (line in Coconut source)
                    translate = _coconut_match_set_name_translate  #319 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #319 (line in Coconut source)
                    return _coconut_tail_call_of(run.rules.hrFromHtml)(translate(derefValue(scope, deref)))  #320 (line in Coconut source)
                if _coconut_case_match_check_3 is False:  #321 (line in Coconut source)
                    if TYPE_CHECKING:  #321 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #321 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #321 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #321 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #321 (line in Coconut source)
                    if _coconut_case_match_check_3 is True:  #321 (line in Coconut source)
                        return _coconut_tail_call_of(error)("Message interpolation used, but no message renderer provided")  #322 (line in Coconut source)
                if _coconut_case_match_check_3 is False:  #318 (line in Coconut source)
                    if TYPE_CHECKING:  #318 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #318 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #318 (line in Coconut source)
                            _coconut.match_already_handled()  #318 (line in Coconut source)
                        else:  #318 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_3)  #318 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_3)  #318 (line in Coconut source)

                raise _coconut_MatchError('match run.env.msgRender:', _coconut_case_match_to_3)  #318 (line in Coconut source)


        if not _coconut_match_check_2:  #323 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("run" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #323 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, ContentAttrs if TYPE_CHECKING or _coconut_type(ContentAttrs) is _coconut_type else _coconut_checkable(ContentAttrs)):  #323 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, ContentAttrs, 'ContentAttrs', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_deref = _coconut_match_temp_42[0]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_2 = True  #323 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #323 (line in Coconut source)
                        _coconut_match_check_2 = None  #323 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_41, ContentAttrs, 'ContentAttrs', 1, ())  #323 (line in Coconut source)
            if _coconut_match_check_2:  #323 (line in Coconut source)
                run = _coconut_match_set_name_run  #323 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #323 (line in Coconut source)
                deref = _coconut_match_set_name_deref  #323 (line in Coconut source)

                return _coconut_tail_call_of(run.rules.hrFromHtml)(attrsToHtml(toAttributes(derefValue(scope, deref))))  #324 (line in Coconut source)






        if not _coconut_match_check_2:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #299 (line in Coconut source)




@_coconut_tco  #330 (line in Coconut source)
def _bound(scope: Scope, binding: Binding, x: T.Any) -> Scope:  #330 (line in Coconut source)
    """The scope with the names in a pattern, which x has to match."""  #331 (line in Coconut source)
    return _coconut_tail_call_of(extended)(  #332 (line in Coconut source)
        scope,  #333 (line in Coconut source)
        (error(f"Non-exhaustive patterns: {x!r} doesn't match {binding!r}") if  #335 (line in Coconut source)
        (__coconut_none_coalesce_0__ := bindingNames(scope, binding, x)) is None else __coconut_none_coalesce_0__))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #330 (line in Coconut source)


if TYPE_CHECKING:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    def bindingNames(scope: Scope, binding: Binding, value: T.Any) -> _coconut.typing.Optional[T.Mapping[str, T.Any]]:  #339 (line in Coconut source)
        """
    What the names in a pattern stand for when it's matched with a value, or
    None if it doesn't match. (Haskell's bindingPattern is the pattern's code.)
    """  #339 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #339 (line in Coconut source)
            if _coconut.isinstance(binding, _coconut.unhandled_data_type(BindVar, 1)[0] or BindVar) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindAs, 2)[0] or BindAs) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindTuple, 1)[0] or BindTuple) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindList, 1)[0] or BindList) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindConstr, 2)[0] or BindConstr) or _coconut.isinstance(binding, _coconut.unhandled_data_type(BindRecord, 3)[0] or BindRecord):  #339 (line in Coconut source)
                pass  #339 (line in Coconut source)
            else:  #339 (line in Coconut source)
                _coconut.match_must_be_total(binding)  #339 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, BindAs, 'BindAs', 2)  # type: _coconut_matched_fields  #348 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, BindTuple, 'BindTuple', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, BindList, 'BindList', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, BindConstr, 'BindConstr', 2)  # type: _coconut_matched_fields  #353 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, BindConstr, 'BindConstr', 2)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, BindRecord, 'BindRecord', 3)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        if _coconut.isinstance(binding, BindVar) and _coconut.bool():  #345 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(BindVar)(binding))[0]  #345 (line in Coconut source)
            assert _coconut_case_item_5 == "_"  #345 (line in Coconut source)
            return {}  #345 (line in Coconut source)
        if _coconut.isinstance(binding, BindVar):  #346 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(BindVar)(binding))[0]  #346 (line in Coconut source)
            _coconut_case_x_3 = value  #346 (line in Coconut source)
            if _coconut_case_name_0.isdigit():  #346 (line in Coconut source)
                return {} if _coconut_case_x_3 == int(_coconut_case_name_0) else None  #346 (line in Coconut source)
        if _coconut.isinstance(binding, BindVar):  #347 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(BindVar)(binding))[0]  #347 (line in Coconut source)
            _coconut_case_x_4 = value  #347 (line in Coconut source)
            return {_coconut_case_name_1: _coconut_case_x_4}  #347 (line in Coconut source)
        if _coconut.isinstance(binding, BindAs):  #348 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(BindAs)(binding))[0]  #348 (line in Coconut source)
            _coconut_case_binding_3 = _coconut.data_fields_tuple(_coconut.fields_of(BindAs)(binding))[1]  #348 (line in Coconut source)
            _coconut_case_x_5 = value  #348 (line in Coconut source)
            return _merged([{_coconut_case_name_2: _coconut_case_x_5}, bindingNames(scope, _coconut_case_binding_3, _coconut_case_x_5)])  #349 (line in Coconut source)
        if (_coconut.isinstance(binding, BindTuple) or _coconut.isinstance(binding, BindList)):  #350 (line in Coconut source)
            items = _coconut_sentinel  #350 (line in Coconut source)
            _coconut_case_xs_0 = value  #351 (line in Coconut source)
            return (_match_all(scope, items, list(_coconut_case_xs_0)) if _has_length(_coconut_case_xs_0, len(items)) else None)  #351 (line in Coconut source)
        if _coconut.isinstance(binding, BindConstr) and _coconut.bool():  #353 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(BindConstr)(binding))[0]  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, DCUnqualified)  #353 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(DCUnqualified)(_coconut_case_item_6))[0]  #353 (line in Coconut source)
            assert _coconut_case_item_7 == ":"  #353 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(BindConstr)(binding))[1]  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #353 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #353 (line in Coconut source)
            first = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            rest = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            _coconut_case_xs_1 = value  #354 (line in Coconut source)
            return (_match_all(scope, [first, rest], [_coconut_case_xs_1[0], _coconut_case_xs_1[1:]]) if len(_coconut_case_xs_1) > 0 else None)  #354 (line in Coconut source)
        if _coconut.isinstance(binding, BindConstr):  #356 (line in Coconut source)
            _coconut_case_constr_0 = args = _coconut_sentinel  #356 (line in Coconut source)
            _coconut_case_x_6 = value  #356 (line in Coconut source)
            _coconut_case_cls_0 = _constructor(scope, _coconut_case_constr_0)  #357 (line in Coconut source)
            _coconut_case_fields_26 = _fields_of(_coconut_case_cls_0)  #358 (line in Coconut source)
            if not _is_made_by(_coconut_case_cls_0, _coconut_case_x_6):  #359 (line in Coconut source)
                return None  #360 (line in Coconut source)
            if len(args) != len(_coconut_case_fields_26):  #361 (line in Coconut source)
                return error(  #362 (line in Coconut source)
                    f"The constructor {_coconut_case_constr_0.name} should have {len(_coconut_case_fields_26)} arguments,"  #363 (line in Coconut source)
                    + f" but has been given {len(args)}")  #364 (line in Coconut source)
            return _match_all(scope, args, [getattr(_coconut_case_x_6, name) for name in _coconut_case_fields_26])  #366 (line in Coconut source)
        if _coconut.isinstance(binding, BindRecord):  #367 (line in Coconut source)
            _coconut_case_constr_1 = _coconut_case_fields_27 = _coconut_sentinel  #367 (line in Coconut source)
            wild = _coconut.data_fields_tuple(_coconut.fields_of(BindRecord)(binding))[2]  #367 (line in Coconut source)
            _coconut_case_x_7 = value  #367 (line in Coconut source)
            _coconut_case_cls_1 = _constructor(scope, _coconut_case_constr_1)  #368 (line in Coconut source)
            if not _is_made_by(_coconut_case_cls_1, _coconut_case_x_7):  #369 (line in Coconut source)
                return None  #370 (line in Coconut source)
            named = {name for name, _ in _coconut_case_fields_27}  #371 (line in Coconut source)
            return _merged([  #372 (line in Coconut source)
                    {name: getattr(_coconut_case_x_7, name) for name in _fields_of(_coconut_case_cls_1) if name not in named}  #374 (line in Coconut source)
                    if wild  #375 (line in Coconut source)
                    else {},  #376 (line in Coconut source)
                    _match_all(  #377 (line in Coconut source)
                        scope,  #378 (line in Coconut source)
                        [binding for _, binding in _coconut_case_fields_27],  #379 (line in Coconut source)
                        [getattr(_coconut_case_x_7, name) for name, _ in _coconut_case_fields_27])])  #380 (line in Coconut source)


        raise _coconut.NotImplementedError  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    @_coconut_match_params('3 scope, binding, value', {"scope": 'Scope', "binding": 'Binding', "value": 'T.Any', "return": '_coconut.typing.Optional[T.Mapping[str, T.Any]]'})  #339 (line in Coconut source)
    def bindingNames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)
        """
    What the names in a pattern stand for when it's matched with a value, or
    None if it doesn't match. (Haskell's bindingPattern is the pattern's code.)
    """  #339 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #339 (line in Coconut source)
        if not TYPE_CHECKING:  #339 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_temp_44 = _coconut_sentinel  #339 (line in Coconut source)
        if not _coconut_match_check_3:  #345 (line in Coconut source)
            if _coconut_match_args_len == 3:  #345 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, BindVar if TYPE_CHECKING or _coconut_type(BindVar) is _coconut_type else _coconut_checkable(BindVar)):  #345 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_45, BindVar, 'BindVar', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_43[0] == "_"):  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_3 = True  #345 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #345 (line in Coconut source)
                        _coconut_match_check_3 = None  #345 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_45, BindVar, 'BindVar', 1, ())  #345 (line in Coconut source)
            if _coconut_match_check_3:  #345 (line in Coconut source)

                return {}  #345 (line in Coconut source)

        if not _coconut_match_check_3:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #346 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_43 is _coconut_match_temp_46 or _coconut.isinstance(_coconut_match_temp_46, BindVar if TYPE_CHECKING or _coconut_type(BindVar) is _coconut_type else _coconut_checkable(BindVar))):  #346 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, BindVar, 'BindVar', 1) if TYPE_CHECKING or _coconut_match_temp_43 is not _coconut_match_temp_46 else _coconut_match_temp_46  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_47  #346 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #346 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_48[0]  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_3 = True  #346 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #346 (line in Coconut source)
                        _coconut_match_check_3 = None  #346 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_46, BindVar, 'BindVar', 1, ())  #346 (line in Coconut source)
            if _coconut_match_check_3:  #346 (line in Coconut source)
                name = _coconut_match_set_name_name  #346 (line in Coconut source)
                x = _coconut_match_set_name_x  #346 (line in Coconut source)
                if name.isdigit():  #346 (line in Coconut source)

                    return {} if x == int(name) else None  #346 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    _coconut_match_check_3 = False  #346 (line in Coconut source)

        if not _coconut_match_check_3:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #347 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_43 is _coconut_match_temp_49 or _coconut.isinstance(_coconut_match_temp_49, BindVar if TYPE_CHECKING or _coconut_type(BindVar) is _coconut_type else _coconut_checkable(BindVar))):  #347 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, BindVar, 'BindVar', 1) if TYPE_CHECKING or _coconut_match_temp_43 is not _coconut_match_temp_49 else _coconut_match_temp_49  # type: _coconut_matched_fields  #347 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_50  #347 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #347 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_51[0]  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_3 = True  #347 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #347 (line in Coconut source)
                        _coconut_match_check_3 = None  #347 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_49, BindVar, 'BindVar', 1, ())  #347 (line in Coconut source)
            if _coconut_match_check_3:  #347 (line in Coconut source)
                name = _coconut_match_set_name_name  #347 (line in Coconut source)
                x = _coconut_match_set_name_x  #347 (line in Coconut source)

                return {name: x}  #347 (line in Coconut source)

        if not _coconut_match_check_3:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #348 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #348 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, BindAs if TYPE_CHECKING or _coconut_type(BindAs) is _coconut_type else _coconut_checkable(BindAs)):  #348 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_52, BindAs, 'BindAs', 2)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_53  #348 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #348 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_54[0]  #348 (line in Coconut source)
                        _coconut_match_set_name_binding = _coconut_match_temp_54[1]  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_3 = True  #348 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #348 (line in Coconut source)
                        _coconut_match_check_3 = None  #348 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_52, BindAs, 'BindAs', 2, ())  #348 (line in Coconut source)
            if _coconut_match_check_3:  #348 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #348 (line in Coconut source)
                name = _coconut_match_set_name_name  #348 (line in Coconut source)
                binding = _coconut_match_set_name_binding  #348 (line in Coconut source)
                x = _coconut_match_set_name_x  #348 (line in Coconut source)

                return _coconut_tail_call_of(_merged)([{name: x}, bindingNames(scope, binding, x)])  #349 (line in Coconut source)

        if not _coconut_match_check_3:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #350 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #350 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #350 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_56  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_3 = True  #350 (line in Coconut source)
            if _coconut_match_check_3:  #350 (line in Coconut source)
                _coconut_match_check_3 = False  #350 (line in Coconut source)
                if not _coconut_match_check_3:  #350 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, BindTuple if TYPE_CHECKING or _coconut_type(BindTuple) is _coconut_type else _coconut_checkable(BindTuple)):  #350 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, BindTuple, 'BindTuple', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #350 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_57[0]  #350 (line in Coconut source)
                            _coconut_match_check_3 = True  #350 (line in Coconut source)
                    if _coconut_match_check_3:  #350 (line in Coconut source)
                        items = _coconut_match_set_name_items  #350 (line in Coconut source)

                if not _coconut_match_check_3:  #350 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_55  #350 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, BindList if TYPE_CHECKING or _coconut_type(BindList) is _coconut_type else _coconut_checkable(BindList)):  #350 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, BindList, 'BindList', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #350 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_59[0]  #350 (line in Coconut source)
                            _coconut_match_check_3 = True  #350 (line in Coconut source)
                    if _coconut_match_check_3:  #350 (line in Coconut source)
                        items = _coconut_match_set_name_items  #350 (line in Coconut source)

            if _coconut_match_check_3:  #350 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #350 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #350 (line in Coconut source)

                if _has_length(xs, len(items)):  #351 (line in Coconut source)
                    return _coconut_tail_call_of(_match_all)(scope, items, list(xs))  #351 (line in Coconut source)
                return None  #350 (line in Coconut source)

        if not _coconut_match_check_3:  #353 (line in Coconut source)
            if not TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], BindConstr if TYPE_CHECKING or _coconut_type(BindConstr) is _coconut_type else _coconut_checkable(BindConstr))) if 2 <= _coconut_match_args_len <= 3 else False  #353 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #353 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #353 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #353 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_args[0]  #353 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1]  #353 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #353 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_60, BindConstr if TYPE_CHECKING or _coconut_type(BindConstr) is _coconut_type else _coconut_checkable(BindConstr))):  #353 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_60, BindConstr, 'BindConstr', 2)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_61  #353 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #353 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_44[0]  #353 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut_match_temp_44[1]  #353 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_62, DCUnqualified if TYPE_CHECKING or _coconut_type(DCUnqualified) is _coconut_type else _coconut_checkable(DCUnqualified))) and ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_63, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_63) == 2):  #353 (line in Coconut source)
                                _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_62, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                                _coconut_match_set_name_first = _coconut_match_temp_63[0]  #353 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_63[1]  #353 (line in Coconut source)
                                if (_coconut_match_temp_64 is not None) and (_coconut_match_temp_64[0] == ":"):  #353 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #353 (line in Coconut source)
                                        _coconut_match_check_3 = True  #353 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #353 (line in Coconut source)
                                    _coconut_match_check_3 = None  #353 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_62, DCUnqualified, 'DCUnqualified', 1, ())  #353 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #353 (line in Coconut source)
                            _coconut_match_check_3 = None  #353 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_60, BindConstr, 'BindConstr', 2, ())  #353 (line in Coconut source)
                if _coconut_match_check_3:  #353 (line in Coconut source)
                    scope = _coconut_match_set_name_scope  #353 (line in Coconut source)
                    first = _coconut_match_set_name_first  #353 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #353 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #353 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #353 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(scope, BindConstr(DCUnqualified(":"), [first, rest]), xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)

                    if len(xs) > 0:  #354 (line in Coconut source)
                        return _coconut_tail_call_of(_match_all)(scope, [first, rest], [xs[0], xs[1:]])  #354 (line in Coconut source)
                    return None  #353 (line in Coconut source)

        if not _coconut_match_check_3:  #356 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #356 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_args[0]  #356 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1]  #356 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #356 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_65, BindConstr if TYPE_CHECKING or _coconut_type(BindConstr) is _coconut_type else _coconut_checkable(BindConstr))):  #356 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_65, BindConstr, 'BindConstr', 2) if TYPE_CHECKING or _coconut_match_temp_44 is not _coconut_match_temp_65 else _coconut_match_temp_65  # type: _coconut_matched_fields  #356 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_66  #356 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #356 (line in Coconut source)
                            _coconut_match_set_name_constr = _coconut_match_temp_67[0]  #356 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_67[1]  #356 (line in Coconut source)
                            if not _coconut_match_kwargs:  #356 (line in Coconut source)
                                _coconut_match_check_3 = True  #356 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #356 (line in Coconut source)
                            _coconut_match_check_3 = None  #356 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_65, BindConstr, 'BindConstr', 2, ())  #356 (line in Coconut source)
                if _coconut_match_check_3:  #356 (line in Coconut source)
                    scope = _coconut_match_set_name_scope  #356 (line in Coconut source)
                    constr = _coconut_match_set_name_constr  #356 (line in Coconut source)
                    args = _coconut_match_set_name_args  #356 (line in Coconut source)
                    x = _coconut_match_set_name_x  #356 (line in Coconut source)

                    cls = _constructor(scope, constr)  #357 (line in Coconut source)
                    fields = _fields_of(cls)  #358 (line in Coconut source)
                    if not _is_made_by(cls, x):  #359 (line in Coconut source)
                        return None  #360 (line in Coconut source)
                    if len(args) != len(fields):  #361 (line in Coconut source)
                        return _coconut_tail_call_of(error)(  #362 (line in Coconut source)
                            f"The constructor {constr.name} should have {len(fields)} arguments,"  #363 (line in Coconut source)
                            + f" but has been given {len(args)}")  #364 (line in Coconut source)
                    return _coconut_tail_call_of(_match_all)(scope, args, [getattr(x, name) for name in fields])  #366 (line in Coconut source)

        if not _coconut_match_check_3:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #367 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #367 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #367 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, BindRecord if TYPE_CHECKING or _coconut_type(BindRecord) is _coconut_type else _coconut_checkable(BindRecord)):  #367 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, BindRecord, 'BindRecord', 3)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_69  #367 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #367 (line in Coconut source)
                        _coconut_match_set_name_constr = _coconut_match_temp_70[0]  #367 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_70[1]  #367 (line in Coconut source)
                        _coconut_match_set_name_wild = _coconut_match_temp_70[2]  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_3 = True  #367 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #367 (line in Coconut source)
                        _coconut_match_check_3 = None  #367 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_68, BindRecord, 'BindRecord', 3, ())  #367 (line in Coconut source)
            if _coconut_match_check_3:  #367 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #367 (line in Coconut source)
                constr = _coconut_match_set_name_constr  #367 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #367 (line in Coconut source)
                wild = _coconut_match_set_name_wild  #367 (line in Coconut source)
                x = _coconut_match_set_name_x  #367 (line in Coconut source)

                cls = _constructor(scope, constr)  #368 (line in Coconut source)
                if not _is_made_by(cls, x):  #369 (line in Coconut source)
                    return None  #370 (line in Coconut source)
                named = {name for name, _ in fields}  #371 (line in Coconut source)
                return _coconut_tail_call_of(_merged)([  #372 (line in Coconut source)
                        {name: getattr(x, name) for name in _fields_of(cls) if name not in named}  #374 (line in Coconut source)
                        if wild  #375 (line in Coconut source)
                        else {},  #376 (line in Coconut source)
                        _match_all(  #377 (line in Coconut source)
                            scope,  #378 (line in Coconut source)
                            [binding for _, binding in fields],  #379 (line in Coconut source)
                            [getattr(x, name) for name, _ in fields])])  #380 (line in Coconut source)



        if not _coconut_match_check_3:  #339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bindingNames', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #339 (line in Coconut source)




@_coconut_tco  #386 (line in Coconut source)
def _match_all(  #386 (line in Coconut source)
    scope: Scope,  #387 (line in Coconut source)
    bindings: _coconut.typing.Sequence[Binding],  #388 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Optional[T.Mapping[str, T.Any]]:  #389 (line in Coconut source)
    return _coconut_tail_call_of(_merged)([bindingNames(scope, b, x) for b, x in zip(bindings, xs)])  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_all)  #386 (line in Coconut source)


def _merged(matches: _coconut.typing.Sequence[(_coconut.typing.Optional[T.Mapping[str, T.Any]])]) -> _coconut.typing.Optional[T.Mapping[str, T.Any]]:  #394 (line in Coconut source)
    return (  #396 (line in Coconut source)
        None  #395 (line in Coconut source)
        if None in matches  #396 (line in Coconut source)
        else {name: x for names in matches for name, x in (({} if names is None else names)).items()})  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #394 (line in Coconut source)


def _has_length(xs: T.Any, n: int) -> bool:  #401 (line in Coconut source)
    return (hasattr)(xs, "__len__") and len(xs) == n  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_length)  #401 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def _constructor(scope: Scope, constr: DataConstr) -> T.Any:  #404 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #404 (line in Coconut source)
            if _coconut.isinstance(constr, _coconut.unhandled_data_type(DCQualified, 2)[0] or DCQualified) or _coconut.isinstance(constr, _coconut.unhandled_data_type(DCUnqualified, 1)[0] or DCUnqualified):  #404 (line in Coconut source)
                pass  #404 (line in Coconut source)
            else:  #404 (line in Coconut source)
                _coconut.match_must_be_total(constr)  #404 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, DCQualified, 'DCQualified', 2)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        if _coconut.isinstance(constr, DCQualified):  #406 (line in Coconut source)
            modules = _coconut.data_fields_tuple(_coconut.fields_of(DCQualified)(constr))[0]  #406 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(DCQualified)(constr))[1]  #406 (line in Coconut source)
            return lookup_module(scope, modules, _coconut_case_name_3)  #406 (line in Coconut source)
        if _coconut.isinstance(constr, DCUnqualified):  #407 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(DCUnqualified)(constr))[0]  #407 (line in Coconut source)
            _coconut_case_match_to_4 = lookup_name(scope, _coconut_case_name_4)  #408 (line in Coconut source)
            _coconut_case_match_check_4 = False  # type: _coconut.bool  #409 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #409 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut.unmatched  #409 (line in Coconut source)
                cls = _coconut.unmatched  #409 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #409 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #409 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #409 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut_match_temp_71[0]  #409 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #409 (line in Coconut source)
            if _coconut_case_match_check_4:  #409 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #409 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #409 (line in Coconut source)
                return cls  #409 (line in Coconut source)
            if _coconut_case_match_check_4 is False:  #410 (line in Coconut source)
                if TYPE_CHECKING:  #410 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #410 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #410 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #410 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #410 (line in Coconut source)
                    return error("Data constructor not in scope: " + _coconut_case_name_4)  #410 (line in Coconut source)


            if _coconut_case_match_check_4 is False:  #408 (line in Coconut source)
                if TYPE_CHECKING:  #408 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #408 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #408 (line in Coconut source)
                        _coconut.match_already_handled()  #408 (line in Coconut source)
                    else:  #408 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_4)  #408 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_4)  #408 (line in Coconut source)

            raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_4)  #408 (line in Coconut source)

        raise _coconut.NotImplementedError  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('2 scope, constr', {"scope": 'Scope', "constr": 'DataConstr', "return": 'T.Any'})  #404 (line in Coconut source)
    def _constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        if not _coconut_match_check_4:  #406 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #406 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, DCQualified if TYPE_CHECKING or _coconut_type(DCQualified) is _coconut_type else _coconut_checkable(DCQualified)):  #406 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_73, DCQualified, 'DCQualified', 2)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #406 (line in Coconut source)
                        _coconut_match_set_name_modules = _coconut_match_temp_74[0]  #406 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_74[1]  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_4 = True  #406 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_74 is None:  #406 (line in Coconut source)
                        _coconut_match_check_4 = None  #406 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_73, DCQualified, 'DCQualified', 2, ())  #406 (line in Coconut source)
            if _coconut_match_check_4:  #406 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #406 (line in Coconut source)
                modules = _coconut_match_set_name_modules  #406 (line in Coconut source)
                name = _coconut_match_set_name_name  #406 (line in Coconut source)

                return _coconut_tail_call_of(lookup_module)(scope, modules, name)  #406 (line in Coconut source)

        if not _coconut_match_check_4:  #407 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #407 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #407 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, DCUnqualified if TYPE_CHECKING or _coconut_type(DCUnqualified) is _coconut_type else _coconut_checkable(DCUnqualified)):  #407 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, DCUnqualified, 'DCUnqualified', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_76[0]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_4 = True  #407 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #407 (line in Coconut source)
                        _coconut_match_check_4 = None  #407 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_75, DCUnqualified, 'DCUnqualified', 1, ())  #407 (line in Coconut source)
            if _coconut_match_check_4:  #407 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #407 (line in Coconut source)
                name = _coconut_match_set_name_name  #407 (line in Coconut source)

                _coconut_case_match_to_4 = lookup_name(scope, name)  #408 (line in Coconut source)
                _coconut_case_match_check_4 = False  # type: _coconut.bool  #409 (line in Coconut source)
                if TYPE_CHECKING:  #409 (line in Coconut source)
                    _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #409 (line in Coconut source)
                    _coconut_match_set_name_cls = _coconut.unmatched  #409 (line in Coconut source)
                    cls = _coconut.unmatched  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #409 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #409 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #409 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_71[0]  #409 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #409 (line in Coconut source)
                if _coconut_case_match_check_4:  #409 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #409 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #409 (line in Coconut source)
                    return cls  #409 (line in Coconut source)
                if _coconut_case_match_check_4 is False:  #410 (line in Coconut source)
                    if TYPE_CHECKING:  #410 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #410 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #410 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #410 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #410 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #410 (line in Coconut source)
                        return _coconut_tail_call_of(error)("Data constructor not in scope: " + name)  #410 (line in Coconut source)


                if _coconut_case_match_check_4 is False:  #408 (line in Coconut source)
                    if TYPE_CHECKING:  #408 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #408 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #408 (line in Coconut source)
                            _coconut.match_already_handled()  #408 (line in Coconut source)
                        else:  #408 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_4)  #408 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_4)  #408 (line in Coconut source)

                raise _coconut_MatchError('match lookup_name(scope, name):', _coconut_case_match_to_4)  #408 (line in Coconut source)


        if not _coconut_match_check_4:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _constructor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #404 (line in Coconut source)




def _is_made_by(constr: T.Any, x: T.Any) -> bool:  #413 (line in Coconut source)
    """Whether constr, which is a class or a value such as True, made x."""  #414 (line in Coconut source)
    return (isinstance)(x, constr) if (_coconut.isinstance)(constr, type) else x == constr  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_made_by)  #413 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def _fields_of(constr: T.Any) -> _coconut.typing.Sequence[str]:  #418 (line in Coconut source)
    if (_coconut.isinstance)(constr, type):  #419 (line in Coconut source)
        return _coconut_tail_call_of(field_names)(constr)  #419 (line in Coconut source)
    return []  #419 (line in Coconut source)


# The kinds of templates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #418 (line in Coconut source)


@memoize(maxsize=256)  #425 (line in Coconut source)
@_coconut_tco  #426 (line in Coconut source)
@_coconut_lazy_annotated  #426 (line in Coconut source)
def _parsed(settings: HamletSettings, s: str) -> Either[str, _coconut.typing.Sequence[Doc]]:  #426 (line in Coconut source)
    return _coconut_tail_call_of(parseDoc(settings, s).__fmap__)(_coconut.operator.itemgetter((1)))  #427 (line in Coconut source)



@_coconut_tco  #430 (line in Coconut source)
def docFromString(settings: HamletSettings, s: str) -> _coconut.typing.Sequence[Doc]:  #430 (line in Coconut source)
    """
    docFromString :: HamletSettings -> String -> [Doc]
    """  #433 (line in Coconut source)
    _coconut_case_match_to_5 = _parsed(  #434 (line in Coconut source)
        settings._replace(hamletDoctypeNames=tuple(settings.hamletDoctypeNames)),  #435 (line in Coconut source)
        s)  #436 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #438 (line in Coconut source)
    if TYPE_CHECKING:  #438 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #438 (line in Coconut source)
        _coconut_match_set_name_docs = _coconut.unmatched  #438 (line in Coconut source)
        docs = _coconut.unmatched  #438 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #438 (line in Coconut source)
        _coconut_match_temp_77 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut_match_temp_77 is not None:  #438 (line in Coconut source)
            _coconut_match_set_name_docs = _coconut_match_temp_77[0]  #438 (line in Coconut source)
            _coconut_case_match_check_5 = True  #438 (line in Coconut source)
    if _coconut_case_match_check_5:  #438 (line in Coconut source)
        docs = _coconut_match_set_name_docs  #438 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #438 (line in Coconut source)
        return docs  #438 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #439 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #439 (line in Coconut source)
            err = _coconut.unmatched  #439 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #439 (line in Coconut source)
            _coconut_match_temp_78 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
            if _coconut_match_temp_78 is not None:  #439 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_78[0]  #439 (line in Coconut source)
                _coconut_case_match_check_5 = True  #439 (line in Coconut source)
        if _coconut_case_match_check_5:  #439 (line in Coconut source)
            err = _coconut_match_set_name_err  #439 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #439 (line in Coconut source)
            return _coconut_tail_call_of(error)(err)  #439 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #434 (line in Coconut source)
        if TYPE_CHECKING:  #434 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #434 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #434 (line in Coconut source)
                _coconut.match_already_handled()  #434 (line in Coconut source)
            else:  #434 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #434 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #434 (line in Coconut source)

    raise _coconut_MatchError('match _parsed(settings._replace(hamletDoctypeNames=tuple(settings.hamletDoctypeNames)), s):', _coconut_case_match_to_5)  #434 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(docFromString)  #430 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def _template(  #442 (line in Coconut source)
    rules: HamletRules,  #443 (line in Coconut source)
    settings: HamletSettings,  #444 (line in Coconut source)
    s: str,  #445 (line in Coconut source)
    scopes: T.Tuple[Scope, ...],  #446 (line in Coconut source)
    names: Scope  #447 (line in Coconut source)
    ) -> T.Any:  #448 (line in Coconut source)
    _coconut_where_docs_0 = docFromString(settings, s)  #449 (line in Coconut source)
    _coconut_where_scope_0 = make_scope(scopes, names)  #450 (line in Coconut source)


    return _coconut_tail_call_of(rules.hrWithEnv)(lambda env: _run_docs(_Run(rules, env), _coconut_where_scope_0, _coconut_where_docs_0))  #448 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_template)  #442 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def hamletWithSettings(  #453 (line in Coconut source)
    rules: HamletRules,  #454 (line in Coconut source)
    settings: HamletSettings,  #455 (line in Coconut source)
    s: str, /,  #456 (line in Coconut source)
    *scopes: Scope,  #458 (line in Coconut source)
    **names: T.Any  #459 (line in Coconut source)
    ) -> T.Any:  #460 (line in Coconut source)
    """
    hamletWithSettings :: HamletRules -> HamletSettings -> QuasiQuoter
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(_template)(rules, settings, s, scopes, names)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletWithSettings)  #453 (line in Coconut source)


hamletFromString = hamletWithSettings  #467 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def hamletFileWithSettings(  #470 (line in Coconut source)
    rules: HamletRules,  #471 (line in Coconut source)
    settings: HamletSettings,  #472 (line in Coconut source)
    path: str, /,  #473 (line in Coconut source)
    *scopes: Scope,  #475 (line in Coconut source)
    **names: T.Any  #476 (line in Coconut source)
    ) -> T.Any:  #477 (line in Coconut source)
    """
    hamletFileWithSettings :: HamletRules -> HamletSettings -> FilePath -> Q Exp
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(_template)(rules, settings, read_template(path), scopes, names)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFileWithSettings)  #470 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def hamletFileReloadWithSettings(  #484 (line in Coconut source)
    rules: HamletRules,  #485 (line in Coconut source)
    settings: HamletSettings,  #486 (line in Coconut source)
    path: str, /,  #487 (line in Coconut source)
    *scopes: Scope,  #489 (line in Coconut source)
    **names: T.Any  #490 (line in Coconut source)
    ) -> T.Any:  #491 (line in Coconut source)
    """
    hamletFileReloadWithSettings :: HamletRules -> HamletSettings -> FilePath -> Q Exp
    """  #494 (line in Coconut source)
    _coconut_where_scope_1 = make_scope(scopes, names)  #500 (line in Coconut source)


    return _coconut_tail_call_of(rules.hrWithEnv)(  #495 (line in Coconut source)
        lambda env: _run_docs(  #496 (line in Coconut source)
            _Run(rules, env), _coconut_where_scope_1, docFromString(settings, read_template(path))))  #497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFileReloadWithSettings)  #484 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def shamlet(s: str, /, *scopes: Scope, **names: T.Any) -> Html:  #503 (line in Coconut source)
    """
    shamlet :: QuasiQuoter
    -- HTML with no URLs in it
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(htmlRules, defaultHamletSettings, s, *scopes, **names)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shamlet)  #503 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def xshamlet(s: str, /, *scopes: Scope, **names: T.Any) -> Html:  #511 (line in Coconut source)
    """
    xshamlet :: QuasiQuoter
    -- like shamlet, for XHTML
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(htmlRules, xhtmlHamletSettings, s, *scopes, **names)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xshamlet)  #511 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def hamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #519 (line in Coconut source)
    """
    hamlet :: QuasiQuoter
    -- HTML with URLs in it, as a function of what renders them
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(hamletRules, defaultHamletSettings, s, *scopes, **names)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamlet)  #519 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def xhamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #527 (line in Coconut source)
    """
    xhamlet :: QuasiQuoter
    -- like hamlet, for XHTML
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(hamletRules, xhtmlHamletSettings, s, *scopes, **names)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xhamlet)  #527 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def ihamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrlI18n[T.Any, T.Any]:  #535 (line in Coconut source)
    """
    ihamlet :: QuasiQuoter
    -- HTML with messages and URLs in it
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(ihamletRules, defaultHamletSettings, s, *scopes, **names)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ihamlet)  #535 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def ixhamlet(s: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrlI18n[T.Any, T.Any]:  #543 (line in Coconut source)
    """
    ixhamlet :: QuasiQuoter
    -- like ihamlet, for XHTML
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(hamletWithSettings)(ihamletRules, xhtmlHamletSettings, s, *scopes, **names)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixhamlet)  #543 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def shamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> Html:  #551 (line in Coconut source)
    """
    shamletFile :: FilePath -> Q Exp
    -- shamlet, with a template from a file
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(htmlRules, defaultHamletSettings, path, *scopes, **names)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shamletFile)  #551 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def xshamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> Html:  #559 (line in Coconut source)
    """
    xshamletFile :: FilePath -> Q Exp
    -- xshamlet, with a template from a file
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(htmlRules, xhtmlHamletSettings, path, *scopes, **names)  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xshamletFile)  #559 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def hamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #567 (line in Coconut source)
    """
    hamletFile :: FilePath -> Q Exp
    -- hamlet, with a template from a file
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(hamletRules, defaultHamletSettings, path, *scopes, **names)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFile)  #567 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def xhamletFile(path: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #575 (line in Coconut source)
    """
    xhamletFile :: FilePath -> Q Exp
    -- xhamlet, with a template from a file
    """  #579 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(hamletRules, xhtmlHamletSettings, path, *scopes, **names)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xhamletFile)  #575 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def ihamletFile(  #583 (line in Coconut source)
    path: str, /,  #584 (line in Coconut source)
    *scopes: Scope,  #586 (line in Coconut source)
    **names: T.Any  #587 (line in Coconut source)
    ) -> HtmlUrlI18n[T.Any, T.Any]:  #588 (line in Coconut source)
    """
    ihamletFile :: FilePath -> Q Exp
    -- ihamlet, with a template from a file
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileWithSettings)(ihamletRules, defaultHamletSettings, path, *scopes, **names)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ihamletFile)  #583 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def hamletFileReload(path: str, /, *scopes: Scope, **names: T.Any) -> HtmlUrl[T.Any]:  #596 (line in Coconut source)
    """
    hamletFileReload :: FilePath -> Q Exp
    -- hamlet, with a file that's read each time it's rendered
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileReloadWithSettings)(  #601 (line in Coconut source)
        hamletRules, defaultHamletSettings, path, *scopes, **names)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hamletFileReload)  #596 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def ihamletFileReload(  #606 (line in Coconut source)
    path: str, /,  #607 (line in Coconut source)
    *scopes: Scope,  #609 (line in Coconut source)
    **names: T.Any  #610 (line in Coconut source)
    ) -> HtmlUrlI18n[T.Any, T.Any]:  #611 (line in Coconut source)
    """
    ihamletFileReload :: FilePath -> Q Exp
    -- ihamlet, with a file that's read each time it's rendered
    """  #615 (line in Coconut source)
    return _coconut_tail_call_of(hamletFileReloadWithSettings)(  #616 (line in Coconut source)
        ihamletRules, defaultHamletSettings, path, *scopes, **names)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ihamletFileReload)  #606 (line in Coconut source)


_coconut_typevar_U_3 = _coconut.typing.TypeVar("_coconut_typevar_U_3", infer_variance=True)  #621 (line in Coconut source)

def asHtmlUrl(template: HtmlUrl[_coconut_typevar_U_3]) -> HtmlUrl[_coconut_typevar_U_3]:  #621 (line in Coconut source)
    """
    asHtmlUrl :: HtmlUrl url -> HtmlUrl url
    """  #624 (line in Coconut source)
    return template  #625 (line in Coconut source)


# For code that Haskell's templates are compiled to:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asHtmlUrl)  #621 (line in Coconut source)


def condH(conds: _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, T.Any])], otherwise: Maybe[T.Any]) -> T.Any:  #631 (line in Coconut source)
    """
    condH :: Monad m => [(Bool, m ())] -> Maybe (m ()) -> m ()
    """  #634 (line in Coconut source)
    return next((m for cond, m in conds if cond), fromMaybe(pure(()), otherwise))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condH)  #631 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #638 (line in Coconut source)

@_coconut_tco  #641 (line in Coconut source)
def maybeH(mx: Maybe[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], otherwise: Maybe[T.Any]) -> T.Any:  #638 (line in Coconut source)
    """
    maybeH :: Monad m => Maybe v -> (v -> m ()) -> Maybe (m ()) -> m ()
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(fromMaybe(pure(()), otherwise), func, mx)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeH)  #638 (line in Coconut source)


__all__ = [  #645 (line in Coconut source)
    "Html",  #646 (line in Coconut source)
    "shamlet",  #647 (line in Coconut source)
    "xshamlet",  #648 (line in Coconut source)
    "hamlet",  #649 (line in Coconut source)
    "xhamlet",  #650 (line in Coconut source)
    "ihamlet",  #651 (line in Coconut source)
    "ixhamlet",  #652 (line in Coconut source)
    "shamletFile",  #653 (line in Coconut source)
    "xshamletFile",  #654 (line in Coconut source)
    "hamletFile",  #655 (line in Coconut source)
    "xhamletFile",  #656 (line in Coconut source)
    "ihamletFile",  #657 (line in Coconut source)
    "hamletFileReload",  #658 (line in Coconut source)
    "ihamletFileReload",  #659 (line in Coconut source)
    "HtmlUrl",  #660 (line in Coconut source)
    "Render",  #661 (line in Coconut source)
    "HtmlUrlI18n",  #662 (line in Coconut source)
    "Translate",  #663 (line in Coconut source)
    "toAttributes",  #664 (line in Coconut source)
    "attrsToHtml",  #665 (line in Coconut source)
    "HamletSettings",  #666 (line in Coconut source)
    "NewlineStyle",  #667 (line in Coconut source)
    "NoNewlines",  #668 (line in Coconut source)
    "NewlinesText",  #669 (line in Coconut source)
    "AlwaysNewlines",  #670 (line in Coconut source)
    "DefaultNewlineStyle",  #671 (line in Coconut source)
    "CloseStyle",  #672 (line in Coconut source)
    "NoClose",  #673 (line in Coconut source)
    "CloseInside",  #674 (line in Coconut source)
    "CloseSeparate",  #675 (line in Coconut source)
    "hamletWithSettings",  #676 (line in Coconut source)
    "hamletFileWithSettings",  #677 (line in Coconut source)
    "hamletFileReloadWithSettings",  #678 (line in Coconut source)
    "defaultHamletSettings",  #679 (line in Coconut source)
    "xhtmlHamletSettings",  #680 (line in Coconut source)
    "Env",  #681 (line in Coconut source)
    "HamletRules",  #682 (line in Coconut source)
    "hamletRules",  #683 (line in Coconut source)
    "ihamletRules",  #684 (line in Coconut source)
    "htmlRules",  #685 (line in Coconut source)
    "condH",  #686 (line in Coconut source)
    "maybeH",  #687 (line in Coconut source)
    "asHtmlUrl",  #688 (line in Coconut source)
    "hamletFromString"]  #689 (line in Coconut source)
