#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa371bb4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_ginger.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger: Haskell's own examples, before and after optimizing, and the rest.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Monad.State import execState  #13 (line in Coconut source)
from prelude.Control.Monad.State import modify  #13 (line in Coconut source)
from prelude.Data.Aeson import encode as encodeJSON  #14 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #14 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #16 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #17 (line in Coconut source)
from prelude.Data.Time import LocalTime  #17 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #17 (line in Coconut source)
from prelude.Data.Time import TimeZone  #17 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #17 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #20 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #20 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #20 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #20 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #20 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #20 (line in Coconut source)
from prelude.Test.QuickCheck import vectorOf  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Ginger")  # NOQA (all of it is tested)  #23 (line in Coconut source)
from prelude.Text.Ginger import *  # NOQA (all of it is tested)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #23 (line in Coconut source)
from prelude.Text.Ginger import _coconut_op_U7e_U21  #24 (line in Coconut source)
from prelude.Text.Ginger import _coconut_op_U7e_U3e  #24 (line in Coconut source)
from prelude.tests.ginger_examples import html_examples  #25 (line in Coconut source)
from prelude.tests.ginger_examples import text_examples  #25 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)
from prelude.Text.Printf import printfString  #27 (line in Coconut source)


def _raise(err: BaseException) -> T.Any:  #30 (line in Coconut source)
    raise err  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #30 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _template(  #34 (line in Coconut source)
    source: str,  #35 (line in Coconut source)
    includes: T.Mapping[str, str]=frozendict(),  #36 (line in Coconut source)
    options: _coconut.typing.Callable[[ParserOptions], ParserOptions]=ident  #37 (line in Coconut source)
    ) -> Template[T.Any]:  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def resolver(name: str) -> IO[Maybe[str]]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Just(includes[name]) if name in includes else nothing)  #40 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolver, None, lambda: {"str": lambda: str, "IO": lambda: IO, "Maybe": lambda: Maybe})  #39 (line in Coconut source)


    return _coconut_tail_call_of(either)(  #42 (line in Coconut source)
        _raise,  #43 (line in Coconut source)
        ident,  #44 (line in Coconut source)
        unIO(parseGinger_(options(mkParserOptions(resolver)), source)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_template)  #34 (line in Coconut source)


def _render(  #49 (line in Coconut source)
    tp: T.Any,  #50 (line in Coconut source)
    source: str,  #51 (line in Coconut source)
    variables: T.Any=frozendict(),  #52 (line in Coconut source)
    includes: T.Mapping[str, str]=frozendict(),  #53 (line in Coconut source)
    options: _coconut.typing.Callable[[ParserOptions], ParserOptions]=ident  #54 (line in Coconut source)
    ) -> str:  #55 (line in Coconut source)
    """What a template writes, which is the same after it's optimized."""  #56 (line in Coconut source)
    template = _template(source, includes, options)  #57 (line in Coconut source)
    plain, optimized = [  #58 (line in Coconut source)
        _written(tp, variables, t) for t in (template, optimize(template))]  #59 (line in Coconut source)
    assert plain == optimized, TYPE_CHECKING or _coconut_assert_msg('plain == optimized', 'plain', plain, 'optimized', optimized)  #61 (line in Coconut source)
    return plain  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #49 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _written(tp: T.Any, variables: T.Any, template: Template[T.Any]) -> str:  #65 (line in Coconut source)
    output = unIO(newIORef(""))  #66 (line in Coconut source)
    unIO(easyRenderM(  #67 (line in Coconut source)
        tp,  #68 (line in Coconut source)
        lambda x: modifyIORef(output, (_coconut_complex_partial(_coconut.operator.add, {1: (x.unHtml if (isinstance)(x, Html) else x)}, 2, ()))),  #69 (line in Coconut source)
        variables,  #70 (line in Coconut source)
        template))  #71 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(readIORef(output))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #65 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _html(source: str, variables: T.Any=frozendict(), **rest: T.Any) -> str:  #76 (line in Coconut source)
    return _coconut_tail_call_of(_render)(Html, source, variables, **rest)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html)  #76 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _result(source: str, variables: T.Any=frozendict()) -> T.Any:  #80 (line in Coconut source)
    """How rendering ends, and what was written."""  #81 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #82 (line in Coconut source)
        runGingerT(easyContext(str, lambda _: IO.__pure__(()), variables), _template(source)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _warnings(source: str, variables: T.Any=frozendict()) -> T.List[str]:  #87 (line in Coconut source)
    found = unIO(newIORef(T.cast(T.Any, ())))  #88 (line in Coconut source)
    unIO(runGingerT(  #89 (line in Coconut source)
        easyContextEx(  #90 (line in Coconut source)
            str,  #91 (line in Coconut source)
            lambda _: IO.__pure__(()),  #92 (line in Coconut source)
            lambda err: modifyIORef(found, lambda xs: (*xs, runtimeErrorMessage(err))),  #93 (line in Coconut source)
            variables),  #94 (line in Coconut source)
        _template(source)))  #96 (line in Coconut source)
    return _coconut_tail_call_of(list)(unIO(readIORef(found)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warnings)  #87 (line in Coconut source)


@pytest.mark.parametrize(  #101 (line in Coconut source)
    "source, expected",  #102 (line in Coconut source)
    [pytest.param(source, expected, id=f"{i}") for i, (_, source, expected) in  #103 (line in Coconut source)
     enumerate(html_examples)])  #104 (line in Coconut source)
def test_haskells_html(source, expected):  #106 (line in Coconut source)
    assert _html(source) == expected  #107 (line in Coconut source)



@pytest.mark.parametrize("name, source, expected", text_examples)  #110 (line in Coconut source)
def test_haskells_text(name, source, expected):  #111 (line in Coconut source)
    assert _render(str, source) == expected  #112 (line in Coconut source)



def test_options_for_whitespace():  #115 (line in Coconut source)
    lstrip = ((lambda _coconut_obj: _coconut_obj._replace(poLStripBlocks=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poLStripBlocks=True))  #116 (line in Coconut source)
    trim = ((lambda _coconut_obj: _coconut_obj._replace(poTrimBlocks=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poTrimBlocks=True))  #117 (line in Coconut source)
    cases = [  #118 (line in Coconut source)
        (lstrip, "- {# Comment #}", "-"),  #119 (line in Coconut source)
        (lstrip, "- {{ '' }}", "-"),  #120 (line in Coconut source)
        (lstrip, "- {% set x=1 %}", "-"),  #121 (line in Coconut source)
        (lstrip, "- {{ 'a' }} -", "-a -"),  #122 (line in Coconut source)
        (trim, "{# Comment #} -", "-"),  #123 (line in Coconut source)
        (trim, "{{ '' }} -", "-"),  #124 (line in Coconut source)
        (trim, "{% set x=1 %} -", "-"),  #125 (line in Coconut source)
        (trim, "- {{ 'a' }} -", "- a-"),  #126 (line in Coconut source)
        (_coconut_base_compose(lstrip, (trim, 0, False)), "- {#+ Comment +#} -", "-  -"),  #127 (line in Coconut source)
        (_coconut_base_compose(lstrip, (trim, 0, False)), "- {{+ '' +}} -", "-  -"),  #128 (line in Coconut source)
        (_coconut_base_compose(lstrip, (trim, 0, False)), "- {%+ set x=1 +%} -", "-  -"), (  #129 (line in Coconut source)
            ((lambda _coconut_obj: _coconut_obj._replace(poKeepTrailingNewline=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poKeepTrailingNewline=True)),  #131 (line in Coconut source)
            "{% if true %}\nHello!\n{% endif %}\n",  #132 (line in Coconut source)
            "\nHello!\n\n")]  #133 (line in Coconut source)
    assert [_html(source, options=options) for options, source, _ in cases] == [  #136 (line in Coconut source)
        expected for _, _, expected in cases]  #137 (line in Coconut source)



def test_other_delimiters():  #141 (line in Coconut source)
    def using(*delimiters: str) -> _coconut.typing.Callable[[ParserOptions], ParserOptions]:  #142 (line in Coconut source)
        return (_coconut.operator.methodcaller("_replace", poDelimiters=Delimiters(*delimiters)))  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "ParserOptions": lambda: ParserOptions})  #142 (line in Coconut source)


    assert _html(  #146 (line in Coconut source)
        "<% for i in [1,2,3] %><# Comment! -#> << i >> <%- endfor %>",  #147 (line in Coconut source)
        options=using("<<", ">>", "<%", "%>", "<#", "#>")  #148 (line in Coconut source)
        ) == "123"  #149 (line in Coconut source)
    assert _html(  #150 (line in Coconut source)
        "<?for i in [1,2,3] ?><!-- Comment! ---> <?= i ?> <?- endfor ?>",  #151 (line in Coconut source)
        options=using("<?=", "?>", "<?", "?>", "<!--", "-->")  #152 (line in Coconut source)
        ) == "123"  #153 (line in Coconut source)



def test_includes_and_inheritance():  #156 (line in Coconut source)
    def including(source: str) -> T.Dict[str, str]:  #157 (line in Coconut source)
        return {"./included.html": source}  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(including, None, lambda: {"str": lambda: str, "T": lambda: T})  #157 (line in Coconut source)


    include = "{% include 'included.html' %}"  #158 (line in Coconut source)
    cases = [  #159 (line in Coconut source)
        (include, including("This is included"), "This is included"), (  #160 (line in Coconut source)
            "{% set user='world' %}" + include,  #162 (line in Coconut source)
            including("Hello, {{ user }}!"),  #163 (line in Coconut source)
            "Hello, world!"), (  #164 (line in Coconut source)
            include + "Hello, {{ user }}!",  #167 (line in Coconut source)
            including("{% set user = 'foobar' %}"),  #168 (line in Coconut source)
            "Hello, foobar!"), (  #169 (line in Coconut source)
            "{% script %}include('included.html');{% endscript %}",  #172 (line in Coconut source)
            including("This is included"),  #173 (line in Coconut source)
            "This is included"), (  #174 (line in Coconut source)
            '{% include "child.html" %}', {  #177 (line in Coconut source)
                "./child.html": '{% extends "parent.html" %}{% block test -%}'  #179 (line in Coconut source)
                + "This is right.{% endblock %}",  #180 (line in Coconut source)
                "./parent.html": "{%- block test -%}This is wrong.{% endblock -%}"},  #181 (line in Coconut source)
            "This is right."), (  #183 (line in Coconut source)
            '{%- extends "parent.html" -%}{%- block inner %} Space{%- endblock -%}', {  #186 (line in Coconut source)
                "./parent.html": '{%- extends "grandparent.html" %}{%- block outer -%}'  #188 (line in Coconut source)
                + "Outer{%- block inner -%}{%- endblock -%}{%- endblock -%}",  #189 (line in Coconut source)
                "./grandparent.html": "*{% block outer -%}{%- endblock %}*"},  #190 (line in Coconut source)
            "*Outer Space*")]  #192 (line in Coconut source)
    assert [_html(source, includes=files) for source, files, _ in cases] == [  #195 (line in Coconut source)
        expected for _, _, expected in cases]  #196 (line in Coconut source)
    assert _html(  #198 (line in Coconut source)
        "{% set user='world' %}" + include,  #199 (line in Coconut source)
        includes=including("Hello, {% if true %}\n{{ user }}{% endif %}\n!"),  #200 (line in Coconut source)
        options=((lambda _coconut_obj: _coconut_obj._replace(poKeepTrailingNewline=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poKeepTrailingNewline=True))  #201 (line in Coconut source)
        ) == "Hello, \nworld\n!"  #202 (line in Coconut source)



def test_files(tmp_path):  #205 (line in Coconut source)
    (tmp_path / "page.html").write_text(  #206 (line in Coconut source)
        '{% extends "base.html" %}{% block title %}{{ name }}{% endblock %}',  #207 (line in Coconut source)
        encoding="utf-8")  #208 (line in Coconut source)
    (tmp_path / "base.html").write_text(  #210 (line in Coconut source)
        "<h1>{% block title %}?{% endblock %}</h1>", encoding="utf-8")  #211 (line in Coconut source)

    @_coconut_tco  #214 (line in Coconut source)
    def resolver(name: str) -> IO[Maybe[str]]:  #214 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: Just((tmp_path / name).read_text(encoding="utf-8")))  #215 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolver, None, lambda: {"str": lambda: str, "IO": lambda: IO, "Maybe": lambda: Maybe})  #214 (line in Coconut source)


    _coconut_case_match_to_0 = unIO(parseGingerFile(resolver, str(tmp_path / "page.html")))  #217 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #218 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #218 (line in Coconut source)
        _coconut_match_set_name_template = _coconut.unmatched  #218 (line in Coconut source)
        template = _coconut.unmatched  #218 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #218 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #218 (line in Coconut source)
            _coconut_match_set_name_template = _coconut_match_temp_0[0]  #218 (line in Coconut source)
            _coconut_case_match_check_0 = True  #218 (line in Coconut source)
    if _coconut_case_match_check_0:  #218 (line in Coconut source)
        template = _coconut_match_set_name_template  #218 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #218 (line in Coconut source)
        assert htmlSource(easyRender(Html, {"name": "a<b"}, template)) == (  #219 (line in Coconut source)
            "<h1>a&lt;b</h1>")  #220 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #222 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #222 (line in Coconut source)
            err = _coconut.unmatched  #222 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #222 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #222 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #222 (line in Coconut source)
                _coconut_case_match_check_0 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_0:  #222 (line in Coconut source)
            err = _coconut_match_set_name_err  #222 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #222 (line in Coconut source)
            raise err  #223 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #217 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #217 (line in Coconut source)
                _coconut.match_already_handled()  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #217 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #217 (line in Coconut source)


def test_parser_errors():  #226 (line in Coconut source)
    sources = [  #227 (line in Coconut source)
        "{{ 1 + }}", "{% if x %}", "a\n{% nope %}", "{% include 'x.html' %}", "{{ 'a"]  #228 (line in Coconut source)
    errors: T.List[T.Any] = [raised(lambda: _template(source)) for source in sources]  # NOQA (used at once)  #230 (line in Coconut source)
    assert all(((isinstance)(err, ParserError) for err in errors))  #231 (line in Coconut source)
    assert [err.peSourcePosition.x.sourceLine for err in errors] == [1, 1, 2, 1, 1]  #232 (line in Coconut source)
    shown = formatParserError(Just(sources[2]), errors[2])  #233 (line in Coconut source)
    assert "{% nope %}" in shown, TYPE_CHECKING or _coconut_assert_msg('"{% nope %}" in shown', 'shown', shown)  #234 (line in Coconut source)



def test_any_type_of_output():  #237 (line in Coconut source)
    template = _template("{{ '<>' }}{{ 1 }}{{ {'foo': true} }}")  #238 (line in Coconut source)
    output = unIO(newIORef(()))  #239 (line in Coconut source)
    unIO(runGingerT(  #240 (line in Coconut source)
        makeContextM_(  #241 (line in Coconut source)
            lambda _: pure(null),  #242 (line in Coconut source)
            lambda x: modifyIORef(output, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))),  #243 (line in Coconut source)
            lambda x: (toJSON(x),)),  #244 (line in Coconut source)
        template))  #246 (line in Coconut source)
    assert encodeJSON(list(unIO(readIORef(output)))) == b'["<>",1,{"foo":true}]'  #248 (line in Coconut source)



def test_any_monad():  #251 (line in Coconut source)
    """A function of the context can be an action of the monad below."""  #252 (line in Coconut source)

    @_coconut_tco  #254 (line in Coconut source)
    def count_up(args: T.Any) -> Run[GVal]:  #254 (line in Coconut source)
        return _coconut_tail_call_of(liftRun(modify((_coconut_complex_partial(_coconut.operator.add, {1: len(args)}, 2, ())))).__fmap__)(const(null))  #255 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_up, None, lambda: {"T": lambda: T, "Run": lambda: Run, "GVal": lambda: GVal})  #254 (line in Coconut source)


    counted = runGingerT(  #257 (line in Coconut source)
        easyContext(str, lambda _: modify((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ()))), {"up": fromFunction(count_up)}),  #258 (line in Coconut source)
        _template("{% script %}up(1, 2); echo('-'); up(1);{% endscript %}"))  #259 (line in Coconut source)
    assert execState(counted, 0) == 103  #261 (line in Coconut source)



def test_any_number_of_steps():  #264 (line in Coconut source)
    assert len(_html(  #265 (line in Coconut source)
        "{% for x in xs %}{{ x + 1 }}{% endfor %}", {"xs": range(3000)}  #266 (line in Coconut source)
        )) == sum((len(str(x + 1)) for x in range(3000)))  #267 (line in Coconut source)
    deep = "{{ " + "(" * 50 + "1" + ")" * 50 + " }}"  #268 (line in Coconut source)
    assert _html(deep) == "1"  #269 (line in Coconut source)



def test_records_and_functions_as_variables():  #272 (line in Coconut source)
    class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int')])):  #273 (line in Coconut source)
        __slots__ = ()  #273 (line in Coconut source)
        _coconut_is_data = True  #273 (line in Coconut source)
        __match_args__ = ('name', 'age')  #273 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
        def __eq__(self, other):  #273 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #273 (line in Coconut source)
        def __hash__(self):  #273 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #273 (line in Coconut source)
        if not TYPE_CHECKING:  #273 (line in Coconut source)
            name: str  #273 (line in Coconut source)
            age: int  #273 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #273 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str, "int": lambda: int}, data_fields=('name', 'age'))  #273 (line in Coconut source)
    assert _html(  #274 (line in Coconut source)
        "{{ p.name }} {{ p.age }}{{ shout(p.name) }}{{ n }}{{ html }}", {  #275 (line in Coconut source)
            "p": Person("Ada <3", 36),  #277 (line in Coconut source)
            "shout": fromFunction(unaryShout),  #278 (line in Coconut source)
            "n": None,  #279 (line in Coconut source)
            "html": unsafeRawHtml("<br>")}  #280 (line in Coconut source)
        ) == "Ada &lt;3 36ADA &lt;3!<br>"  #282 (line in Coconut source)



@_coconut_tco  #285 (line in Coconut source)
def unaryShout(args: T.Any) -> Run[GVal]:  #285 (line in Coconut source)
    return _coconut_tail_call_of(pure)(toGVal(args[0][1].asText.upper() + "!"))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unaryShout)  #285 (line in Coconut source)


def test_runtime_errors():  #289 (line in Coconut source)
    _coconut_case_match_to_1 = _result("a\n{{ throw('oh', ' no') }}")  #290 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #291 (line in Coconut source)
    if TYPE_CHECKING:  #291 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #291 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #291 (line in Coconut source)
        err = _coconut.unmatched  #291 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #291 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #291 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_2[0]  #291 (line in Coconut source)
            _coconut_case_match_check_1 = True  #291 (line in Coconut source)
    if _coconut_case_match_check_1:  #291 (line in Coconut source)
        err = _coconut_match_set_name_err  #291 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #291 (line in Coconut source)
        assert runtimeErrorWhat(err) == "RuntimeError"  #292 (line in Coconut source)
        assert runtimeErrorMessage(err) == "oh no"  #293 (line in Coconut source)
        assert {at.sourceLine for at in runtimeErrorWhere(err)} == {1, 2}  #294 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #295 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #295 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #295 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #295 (line in Coconut source)
                _coconut_case_match_check_1 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #295 (line in Coconut source)
            assert False  #296 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #290 (line in Coconut source)
        if TYPE_CHECKING:  #290 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #290 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #290 (line in Coconut source)
                _coconut.match_already_handled()  #290 (line in Coconut source)
            else:  #290 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #290 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #290 (line in Coconut source)

    messages = [  #297 (line in Coconut source)
        runtimeErrorMessage(_result(source).x) for source in (  #298 (line in Coconut source)
            "{{ 1 % 0 }}",  #299 (line in Coconut source)
            "{{ split() | dictsort(1, 2, 3, 4) }}",  #300 (line in Coconut source)
            "{{ eval('{{') }}",  #301 (line in Coconut source)
            "{{ filter([1], 2) }}")]  #302 (line in Coconut source)
    assert messages[0] == "division by zero", TYPE_CHECKING or _coconut_assert_msg('messages[0] == "division by zero"', 'messages[0]', messages[0])  #305 (line in Coconut source)
    assert messages[1].startswith("invalid arguments to function 'dictsort'")  #306 (line in Coconut source)
    assert messages[2].startswith("parser error in eval()-ed code: ")  #307 (line in Coconut source)
    assert messages[3] == "attempted to call something that is not a function", TYPE_CHECKING or _coconut_assert_msg('messages[3] == "attempted to call something that is not a function"', 'messages[3]', messages[3])  #308 (line in Coconut source)



def test_state_after_errors():  #311 (line in Coconut source)
    """What was changed for a part of a template is undone, also by an error."""  #312 (line in Coconut source)
    assert _render(  #313 (line in Coconut source)
        str,  #314 (line in Coconut source)
        "{% set x = 1 %}{% try %}{% scope %}{% set x = 2 %}{{ throw('') }}"  #315 (line in Coconut source)
        + "{% endscope %}{% catch * %}{{ x }}{% endtry %}"  #316 (line in Coconut source)
        ) == "1"  #317 (line in Coconut source)
    assert _render(  #318 (line in Coconut source)
        str,  #319 (line in Coconut source)
        "{% macro m() %}lost{{ throw('') }}{% endmacro %}"  #320 (line in Coconut source)
        + "{% try %}{{ m() }}{% catch * %}kept{% endtry %}"  #321 (line in Coconut source)
        ) == "kept"  #322 (line in Coconut source)



def test_warnings():  #325 (line in Coconut source)
    assert _warnings("{{ {'a': 1}.b }}{% for x in 3 %}{% endfor %}{{ 3() }}") == [  #326 (line in Coconut source)
        'invalid index "b"',  #327 (line in Coconut source)
        "wrong type, expected list or dictionary, found 3",  #328 (line in Coconut source)
        "attempted to call something that is not a function"]  #329 (line in Coconut source)
    assert _warnings("{{ raw(1, 2) }}{{ {'a': 1}.a }}") == [  #331 (line in Coconut source)
        "invalid arguments: expected exactly one argument (more given)",]  #332 (line in Coconut source)



def test_locales():  #336 (line in Coconut source)
    silly = {  #337 (line in Coconut source)
        "dateTimeFmt": "It be %A, in the year %y, the clock striketh %H",  #338 (line in Coconut source)
        "wDays": [  #339 (line in Coconut source)
            [f"The Day Of {name}", name[:3]] for name in (  #340 (line in Coconut source)
                "Sunshine", "Monning", "Two", "Woden", "Thor", "Freya", "Saturn")]}  #341 (line in Coconut source)
    source = "{{ '2015-06-13 12:05:43'|date('%c', locale=silly) }}"  #345 (line in Coconut source)
    expected = "It be The Day Of Saturn, in the year 15, the clock striketh 12"  #346 (line in Coconut source)
    assert _html(source, {"silly": silly}) == expected  #347 (line in Coconut source)

    # (or from a function of the context, by its name)
    @_coconut_tco  #350 (line in Coconut source)
    def getlocale(args: T.Any) -> Run[GVal]:  #350 (line in Coconut source)
        return _coconut_tail_call_of(pure)(  #350 (line in Coconut source)
            toGVal(silly if args[1][1].asText == "silly" else None))  #351 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(getlocale, None, lambda: {"T": lambda: T, "Run": lambda: Run, "GVal": lambda: GVal})  #350 (line in Coconut source)


    assert _html(  #354 (line in Coconut source)
        source.replace("=silly", "='silly'"), {"getlocale": fromFunction(getlocale)}  #355 (line in Coconut source)
        ) == expected  #356 (line in Coconut source)



def test_filters_that_haskell_has_no_examples_of():  #359 (line in Coconut source)
    cases = [  #360 (line in Coconut source)
        ("{{ 'a b'|urlencode }}", "a%20b"),  #361 (line in Coconut source)
        ("{{ 1500|filesizeformat }} {{ 2048|filesizeformat(true) }}", "1.5 kB 2 kiB"),  #362 (line in Coconut source)
        ("{{ 'a<b'|length }}", "3"),  #363 (line in Coconut source)
        ("{{ [3, 1, 2]|sort(reverse=true) }}", "321"),  #364 (line in Coconut source)
        ("{{ reverse([1, 2]) }}", "21"),  #365 (line in Coconut source)
        ("{{ zip([1, 2], [3, 4])|json(pretty=false) }}", "[[1,3],[2,4]]"),  #366 (line in Coconut source)
        ("{{ zipwith(sum, [1, 2], [3, 4])|json(pretty=false) }}", "[4,6]"),  #367 (line in Coconut source)
        ("{{ apply(sum, [1, 2], 3) }}", "6"),  #368 (line in Coconut source)
        ("{{ partial(sum, 1)(2) }}", "3"),  #369 (line in Coconut source)
        ("{{ [{'a': 1}, {'a': 2}]|map(attribute='a') }}", "12"),  #370 (line in Coconut source)
        ("{{ printf('%03i|%5.1f|%s', 7, 2.25, 'x') }}", "007|  2.2|x"),  #371 (line in Coconut source)
        ("{{ 2 is in [1, 2] }}{{ 'b' is in {'a': 1} }}", "1"),  #372 (line in Coconut source)
        ("{% if 4 is divisibleby 2 %}yes{% endif %}", "yes"),  #373 (line in Coconut source)
        ("{{ 'aXbX'|replace('X', '-') }}", "a-b-"),  #374 (line in Coconut source)
        ("{{ 2.5|round }}{{ -2.5|truncate }}{{ -2.5|floor }}", "2-2-3")]  #375 (line in Coconut source)
    assert [_render(str, source) for source, _ in cases] == [e for _, e in cases]  #377 (line in Coconut source)



def test_eval():  #380 (line in Coconut source)
    assert _html("{{ eval('<b>{{ x }}</b>', {'x': '<'}) }}{{ x }}") == "<b>&lt;</b>"  #381 (line in Coconut source)



def test_gvals():  #384 (line in Coconut source)
    g = dict([((_coconut_op_U7e_U3e)("name", "Ada")), ((_coconut_op_U7e_U3e)("langs", ["en", "fr"])), ((_coconut_op_U7e_U3e)("n", 3))])  #385 (line in Coconut source)
    assert show(g) == '{"name": "Ada", "langs": ["en", "fr"], "n": 3}'  #386 (line in Coconut source)
    assert keys(g) == Just(["name", "langs", "n"])  #387 (line in Coconut source)
    assert ((_coconut_op_U7e_U21)(g, "name")).__bind__(_coconut_partial(fromGVal, str)) == Just("Ada")  #388 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #389 (line in Coconut source)
    assert ((_coconut_op_U7e_U21)(g, "langs")).__bind__(_coconut_partial(fromGVal, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0])) == Just(["en", "fr"])  #389 (line in Coconut source)
    assert lookupIndex(1, toGVal(["a", "b"])).__fmap__(((lambda _coconut_obj: _coconut_obj.asText) if TYPE_CHECKING else _coconut.operator.attrgetter("asText"))) == Just("b")  #390 (line in Coconut source)
    assert [toInt(toGVal(x)) for x in (3, 2.5, "7", "x", None)] == [  #391 (line in Coconut source)
        Just(3), nothing, Just(7), nothing, nothing]  #392 (line in Coconut source)
    assert gappend(toGVal("a"), toGVal(1)).asText == "a1"  #394 (line in Coconut source)
    assert toJSON(gappend(toGVal([1,]), toGVal([2,]))) == toJSON([1, 2])  #395 (line in Coconut source)
    assert show(list_(gcons(1, [toGVal("x"),]))) == '[1, "x"]'  #396 (line in Coconut source)
    assert printfString("%s is %d", toGVal("x"), toGVal(3.0)) == "x is 3"  #397 (line in Coconut source)
    assert show(marshalGVal(toGVal([fromFunction(unaryShout),]))) == '[""]'  #398 (line in Coconut source)
    assert fromGValEither(int, toGVal("x")) == Left("Conversion from GVal failed")  #399 (line in Coconut source)
    class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #400 (line in Coconut source)
        __slots__ = ()  #400 (line in Coconut source)
        _coconut_is_data = True  #400 (line in Coconut source)
        __match_args__ = ('x', 'y')  #400 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #400 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #400 (line in Coconut source)
        def __eq__(self, other):  #400 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #400 (line in Coconut source)
        def __hash__(self):  #400 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #400 (line in Coconut source)
        if not TYPE_CHECKING:  #400 (line in Coconut source)
            x: int  #400 (line in Coconut source)
            y: int  #400 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #400 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #400 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #400 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #400 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #400 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #400 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #400 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('x', 'y'))  #400 (line in Coconut source)
    assert fromGVal(Point, toGVal(Point(1, 2))) == Just(Point(1, 2))  #401 (line in Coconut source)



def test_arguments():  #404 (line in Coconut source)
    args = [(nothing, 1), (Just("c"), 3), (Just("z"), 26), (nothing, 2)]  #405 (line in Coconut source)
    assert extractArgs(["a", "b", "c"], args) == (  #406 (line in Coconut source)
        {"a": 1, "c": 3}, [2,], {"z": 26}, ["b",])  #407 (line in Coconut source)
    assert extractArgsDefL([("a", 0), ("b", 0), ("c", 0)], args[:2]) == Right([1, 0, 3])  #409 (line in Coconut source)
    assert extractArgsL(["a",], args) == Left(([2,], {"c": 3, "z": 26}, []))  #410 (line in Coconut source)



def test_hoisting():  #413 (line in Coconut source)
    """A context for text, used by a template for HTML."""  #414 (line in Coconut source)
    output = unIO(newIORef(""))  #415 (line in Coconut source)
    context = easyContext(str, lambda x: modifyIORef(output, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), {"x": "<"})  #416 (line in Coconut source)
    unIO(runGingerT(  #417 (line in Coconut source)
        hoistContext(Html, ((lambda _coconut_obj: _coconut_obj.unHtml) if TYPE_CHECKING else _coconut.operator.attrgetter("unHtml")), context), _template("{{ x }}{% set y = 2 %}{{ y }}")))  #418 (line in Coconut source)
    assert unIO(readIORef(output)) == "<2"  #420 (line in Coconut source)



def test_round_trips():  #423 (line in Coconut source)
    time = TimeOfDay(3, 4, 5)  #424 (line in Coconut source)
    zoned = ZonedTime(  #425 (line in Coconut source)
        LocalTime(fromGregorian(-20, 2, 3), time), TimeZone(-90, True, "X"))  #426 (line in Coconut source)
    def ok(tp: T.Any, x: T.Any) -> bool:  #428 (line in Coconut source)
        return fromGVal(tp, toGVal(x)) == Just(x)  #428 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #428 (line in Coconut source)


    assert ok(LocalTime, zoned.zonedTimeToLocalTime)  #429 (line in Coconut source)
    assert ok(TimeZone, zoned.zonedTimeZone)  #430 (line in Coconut source)
    assert ok(ZonedTime, zoned)  #431 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[str]  #432 (line in Coconut source)
    assert ok(_coconut.Annotated['_coconut.typing.Optional[str]', _coconut_type_expr_1], "x") and ok(type(None), None)  #432 (line in Coconut source)
    assertProperty(forAll(arbitrary(int), _coconut_partial(ok, int)))  #433 (line in Coconut source)
    assertProperty(forAll(arbitrary(bool), _coconut_partial(ok, bool)))  #434 (line in Coconut source)
    assertProperty(forAll(arbitrary(str), _coconut_partial(ok, str)))  #435 (line in Coconut source)
    assertProperty(forAll(arbitrary(bytes), _coconut_partial(ok, bytes)))  #436 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #437 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #437 (line in Coconut source)
    assertProperty(forAll(arbitrary(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_2]), _coconut_partial(ok, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_3])))  #437 (line in Coconut source)
    assertProperty(forAll(  #438 (line in Coconut source)
        arbitrary(Maybe[int]), lambda x: fromGVal(Maybe[int], toGVal(x)) == Just(x)))  #439 (line in Coconut source)



@_coconut_tco  #443 (line in Coconut source)
def _statements(depth: int) -> Gen[Statement[Unit]]:  #443 (line in Coconut source)
    _coconut_where_text_0 = arbitrary(str).__fmap__(lambda s: LiteralS((), html(s)))  #445 (line in Coconut source)
    _coconut_where_simple_0 = oneof([  #446 (line in Coconut source)
        Gen.__pure__(NullS(())),  #447 (line in Coconut source)
        _coconut_where_text_0,  #448 (line in Coconut source)
        *([_statements(depth - 1).__fmap__(_coconut_partial(ScopedS, ())),] if depth else [])])  #449 (line in Coconut source)
    _coconut_where_many__0 = choose((0, 5)).__bind__(  #451 (line in Coconut source)
        lambda n: vectorOf(n, _statements(depth - 1))  #452 (line in Coconut source)
        ).__fmap__(_coconut_partial(MultiS, ())) if depth else _coconut_where_simple_0  #453 (line in Coconut source)


    return _coconut_tail_call_of(oneof)([_coconut_where_simple_0, *([_coconut_where_many__0,] if depth else [])])  #444 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statements)  #443 (line in Coconut source)


def test_optimizing_changes_nothing():  #456 (line in Coconut source)
    context = makeContextText(lambda _: null)  #457 (line in Coconut source)
    assertProperty(forAll(  #458 (line in Coconut source)
        _statements(3).__fmap__(lambda s: Template(s)),  #459 (line in Coconut source)
        lambda t: runGinger(context, t) == runGinger(context, optimize(t))))  #460 (line in Coconut source)



def test_what_the_optimizer_does():  #464 (line in Coconut source)
    def optimized(source: str) -> T.Any:  #465 (line in Coconut source)
        return fmap(const(()), optimize(_template(source))).templateBody  #466 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optimized, None, lambda: {"str": lambda: str, "T": lambda: T})  #465 (line in Coconut source)


    assert (isinstance)(optimized("a{# - #}b{% if 1 + 1 == 2 %}c{% else %}d{% endif %}"), (  #468 (line in Coconut source)
        LiteralS))  #469 (line in Coconut source)
    assert optimized("{{ 2 * 3 }}") == InterpolationS(  #471 (line in Coconut source)
        (), NumberLiteralE((), Scientific(6)))  #472 (line in Coconut source)
    # not if the function could be another one
    assert not (  #475 (line in Coconut source)
        (isinstance)(  #477 (line in Coconut source)
        optimized("{% set product = raw %}{{ 2 * 3 }}").statements[-1].expression,  #476 (line in Coconut source)
        NumberLiteralE))  #477 (line in Coconut source)
    # an error is still there
    assert (isinstance)(_result("{{ 1 // 0 }}"), Left)  #480 (line in Coconut source)
