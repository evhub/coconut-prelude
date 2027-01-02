#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x606c506f

# Compiled with Coconut version 3.4.0-post_dev144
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
from prelude.tests.helpers import posix  #26 (line in Coconut source)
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
        return _coconut_tail_call_of(IO.__pure__)(  #40 (line in Coconut source)
            # (on Windows, Haskell's </> puts a backslash in them)
            Just(includes[posix(name)]) if posix(name) in includes else nothing)  #42 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolver, None, lambda: {"str": lambda: str, "IO": lambda: IO, "Maybe": lambda: Maybe})  #39 (line in Coconut source)


    return _coconut_tail_call_of(either)(  #45 (line in Coconut source)
        _raise,  #46 (line in Coconut source)
        ident,  #47 (line in Coconut source)
        unIO(parseGinger_(options(mkParserOptions(resolver)), source)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_template)  #34 (line in Coconut source)


def _render(  #52 (line in Coconut source)
    tp: T.Any,  #53 (line in Coconut source)
    source: str,  #54 (line in Coconut source)
    variables: T.Any=frozendict(),  #55 (line in Coconut source)
    includes: T.Mapping[str, str]=frozendict(),  #56 (line in Coconut source)
    options: _coconut.typing.Callable[[ParserOptions], ParserOptions]=ident  #57 (line in Coconut source)
    ) -> str:  #58 (line in Coconut source)
    """What a template writes, which is the same after it's optimized."""  #59 (line in Coconut source)
    template = _template(source, includes, options)  #60 (line in Coconut source)
    plain, optimized = [  #61 (line in Coconut source)
        _written(tp, variables, t) for t in (template, optimize(template))]  #62 (line in Coconut source)
    assert plain == optimized, TYPE_CHECKING or _coconut_assert_msg('plain == optimized', 'plain', plain, 'optimized', optimized)  #64 (line in Coconut source)
    return plain  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #52 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _written(tp: T.Any, variables: T.Any, template: Template[T.Any]) -> str:  #68 (line in Coconut source)
    output = unIO(newIORef(""))  #69 (line in Coconut source)
    unIO(easyRenderM(  #70 (line in Coconut source)
        tp,  #71 (line in Coconut source)
        lambda x: modifyIORef(output, (_coconut_complex_partial(_coconut.operator.add, {1: (x.unHtml if (isinstance)(x, Html) else x)}, 2, ()))),  #72 (line in Coconut source)
        variables,  #73 (line in Coconut source)
        template))  #74 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(readIORef(output))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written)  #68 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _html(source: str, variables: T.Any=frozendict(), **rest: T.Any) -> str:  #79 (line in Coconut source)
    return _coconut_tail_call_of(_render)(Html, source, variables, **rest)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html)  #79 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _result(source: str, variables: T.Any=frozendict()) -> T.Any:  #83 (line in Coconut source)
    """How rendering ends, and what was written."""  #84 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #85 (line in Coconut source)
        runGingerT(easyContext(str, lambda _: IO.__pure__(()), variables), _template(source)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _warnings(source: str, variables: T.Any=frozendict()) -> T.List[str]:  #90 (line in Coconut source)
    found = unIO(newIORef(T.cast(T.Any, ())))  #91 (line in Coconut source)
    unIO(runGingerT(  #92 (line in Coconut source)
        easyContextEx(  #93 (line in Coconut source)
            str,  #94 (line in Coconut source)
            lambda _: IO.__pure__(()),  #95 (line in Coconut source)
            lambda err: modifyIORef(found, lambda xs: (*xs, runtimeErrorMessage(err))),  #96 (line in Coconut source)
            variables),  #97 (line in Coconut source)
        _template(source)))  #99 (line in Coconut source)
    return _coconut_tail_call_of(list)(unIO(readIORef(found)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warnings)  #90 (line in Coconut source)


@pytest.mark.parametrize(  #104 (line in Coconut source)
    "source, expected",  #105 (line in Coconut source)
    [pytest.param(source, expected, id=f"{i}") for i, (_, source, expected) in  #106 (line in Coconut source)
     enumerate(html_examples)])  #107 (line in Coconut source)
def test_haskells_html(source, expected):  #109 (line in Coconut source)
    assert _html(source) == expected  #110 (line in Coconut source)



@pytest.mark.parametrize("name, source, expected", text_examples)  #113 (line in Coconut source)
def test_haskells_text(name, source, expected):  #114 (line in Coconut source)
    assert _render(str, source) == expected  #115 (line in Coconut source)



def test_options_for_whitespace():  #118 (line in Coconut source)
    lstrip = ((lambda _coconut_obj: _coconut_obj._replace(poLStripBlocks=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poLStripBlocks=True))  #119 (line in Coconut source)
    trim = ((lambda _coconut_obj: _coconut_obj._replace(poTrimBlocks=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poTrimBlocks=True))  #120 (line in Coconut source)
    cases = [  #121 (line in Coconut source)
        (lstrip, "- {# Comment #}", "-"),  #122 (line in Coconut source)
        (lstrip, "- {{ '' }}", "-"),  #123 (line in Coconut source)
        (lstrip, "- {% set x=1 %}", "-"),  #124 (line in Coconut source)
        (lstrip, "- {{ 'a' }} -", "-a -"),  #125 (line in Coconut source)
        (trim, "{# Comment #} -", "-"),  #126 (line in Coconut source)
        (trim, "{{ '' }} -", "-"),  #127 (line in Coconut source)
        (trim, "{% set x=1 %} -", "-"),  #128 (line in Coconut source)
        (trim, "- {{ 'a' }} -", "- a-"),  #129 (line in Coconut source)
        (_coconut_base_compose(lstrip, (trim, 0, False)), "- {#+ Comment +#} -", "-  -"),  #130 (line in Coconut source)
        (_coconut_base_compose(lstrip, (trim, 0, False)), "- {{+ '' +}} -", "-  -"),  #131 (line in Coconut source)
        (_coconut_base_compose(lstrip, (trim, 0, False)), "- {%+ set x=1 +%} -", "-  -"), (  #132 (line in Coconut source)
            ((lambda _coconut_obj: _coconut_obj._replace(poKeepTrailingNewline=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poKeepTrailingNewline=True)),  #134 (line in Coconut source)
            "{% if true %}\nHello!\n{% endif %}\n",  #135 (line in Coconut source)
            "\nHello!\n\n")]  #136 (line in Coconut source)
    assert [_html(source, options=options) for options, source, _ in cases] == [  #139 (line in Coconut source)
        expected for _, _, expected in cases]  #140 (line in Coconut source)



def test_other_delimiters():  #144 (line in Coconut source)
    def using(*delimiters: str) -> _coconut.typing.Callable[[ParserOptions], ParserOptions]:  #145 (line in Coconut source)
        return (_coconut.operator.methodcaller("_replace", poDelimiters=Delimiters(*delimiters)))  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "ParserOptions": lambda: ParserOptions})  #145 (line in Coconut source)


    assert _html(  #149 (line in Coconut source)
        "<% for i in [1,2,3] %><# Comment! -#> << i >> <%- endfor %>",  #150 (line in Coconut source)
        options=using("<<", ">>", "<%", "%>", "<#", "#>")  #151 (line in Coconut source)
        ) == "123"  #152 (line in Coconut source)
    assert _html(  #153 (line in Coconut source)
        "<?for i in [1,2,3] ?><!-- Comment! ---> <?= i ?> <?- endfor ?>",  #154 (line in Coconut source)
        options=using("<?=", "?>", "<?", "?>", "<!--", "-->")  #155 (line in Coconut source)
        ) == "123"  #156 (line in Coconut source)



def test_includes_and_inheritance():  #159 (line in Coconut source)
    def including(source: str) -> T.Dict[str, str]:  #160 (line in Coconut source)
        return {"./included.html": source}  #160 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(including, None, lambda: {"str": lambda: str, "T": lambda: T})  #160 (line in Coconut source)


    include = "{% include 'included.html' %}"  #161 (line in Coconut source)
    cases = [  #162 (line in Coconut source)
        (include, including("This is included"), "This is included"), (  #163 (line in Coconut source)
            "{% set user='world' %}" + include,  #165 (line in Coconut source)
            including("Hello, {{ user }}!"),  #166 (line in Coconut source)
            "Hello, world!"), (  #167 (line in Coconut source)
            include + "Hello, {{ user }}!",  #170 (line in Coconut source)
            including("{% set user = 'foobar' %}"),  #171 (line in Coconut source)
            "Hello, foobar!"), (  #172 (line in Coconut source)
            "{% script %}include('included.html');{% endscript %}",  #175 (line in Coconut source)
            including("This is included"),  #176 (line in Coconut source)
            "This is included"), (  #177 (line in Coconut source)
            '{% include "child.html" %}', {  #180 (line in Coconut source)
                "./child.html": '{% extends "parent.html" %}{% block test -%}'  #182 (line in Coconut source)
                + "This is right.{% endblock %}",  #183 (line in Coconut source)
                "./parent.html": "{%- block test -%}This is wrong.{% endblock -%}"},  #184 (line in Coconut source)
            "This is right."), (  #186 (line in Coconut source)
            '{%- extends "parent.html" -%}{%- block inner %} Space{%- endblock -%}', {  #189 (line in Coconut source)
                "./parent.html": '{%- extends "grandparent.html" %}{%- block outer -%}'  #191 (line in Coconut source)
                + "Outer{%- block inner -%}{%- endblock -%}{%- endblock -%}",  #192 (line in Coconut source)
                "./grandparent.html": "*{% block outer -%}{%- endblock %}*"},  #193 (line in Coconut source)
            "*Outer Space*")]  #195 (line in Coconut source)
    assert [_html(source, includes=files) for source, files, _ in cases] == [  #198 (line in Coconut source)
        expected for _, _, expected in cases]  #199 (line in Coconut source)
    assert _html(  #201 (line in Coconut source)
        "{% set user='world' %}" + include,  #202 (line in Coconut source)
        includes=including("Hello, {% if true %}\n{{ user }}{% endif %}\n!"),  #203 (line in Coconut source)
        options=((lambda _coconut_obj: _coconut_obj._replace(poKeepTrailingNewline=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", poKeepTrailingNewline=True))  #204 (line in Coconut source)
        ) == "Hello, \nworld\n!"  #205 (line in Coconut source)



def test_files(tmp_path):  #208 (line in Coconut source)
    (tmp_path / "page.html").write_text(  #209 (line in Coconut source)
        '{% extends "base.html" %}{% block title %}{{ name }}{% endblock %}',  #210 (line in Coconut source)
        encoding="utf-8")  #211 (line in Coconut source)
    (tmp_path / "base.html").write_text(  #213 (line in Coconut source)
        "<h1>{% block title %}?{% endblock %}</h1>", encoding="utf-8")  #214 (line in Coconut source)

    @_coconut_tco  #217 (line in Coconut source)
    def resolver(name: str) -> IO[Maybe[str]]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: Just((tmp_path / name).read_text(encoding="utf-8")))  #218 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolver, None, lambda: {"str": lambda: str, "IO": lambda: IO, "Maybe": lambda: Maybe})  #217 (line in Coconut source)


    _coconut_case_match_to_0 = unIO(parseGingerFile(resolver, str(tmp_path / "page.html")))  #220 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #221 (line in Coconut source)
        _coconut_match_set_name_template = _coconut.unmatched  #221 (line in Coconut source)
        template = _coconut.unmatched  #221 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #221 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #221 (line in Coconut source)
            _coconut_match_set_name_template = _coconut_match_temp_0[0]  #221 (line in Coconut source)
            _coconut_case_match_check_0 = True  #221 (line in Coconut source)
    if _coconut_case_match_check_0:  #221 (line in Coconut source)
        template = _coconut_match_set_name_template  #221 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #221 (line in Coconut source)
        assert htmlSource(easyRender(Html, {"name": "a<b"}, template)) == (  #222 (line in Coconut source)
            "<h1>a&lt;b</h1>")  #223 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #225 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #225 (line in Coconut source)
            err = _coconut.unmatched  #225 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #225 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #225 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #225 (line in Coconut source)
                _coconut_case_match_check_0 = True  #225 (line in Coconut source)
        if _coconut_case_match_check_0:  #225 (line in Coconut source)
            err = _coconut_match_set_name_err  #225 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #225 (line in Coconut source)
            raise err  #226 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #220 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #220 (line in Coconut source)
                _coconut.match_already_handled()  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #220 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #220 (line in Coconut source)


def test_parser_errors():  #229 (line in Coconut source)
    sources = [  #230 (line in Coconut source)
        "{{ 1 + }}", "{% if x %}", "a\n{% nope %}", "{% include 'x.html' %}", "{{ 'a"]  #231 (line in Coconut source)
    errors: T.List[T.Any] = [raised(lambda: _template(source)) for source in sources]  # NOQA (used at once)  #233 (line in Coconut source)
    assert all(((isinstance)(err, ParserError) for err in errors))  #234 (line in Coconut source)
    assert [err.peSourcePosition.x.sourceLine for err in errors] == [1, 1, 2, 1, 1]  #235 (line in Coconut source)
    shown = formatParserError(Just(sources[2]), errors[2])  #236 (line in Coconut source)
    assert "{% nope %}" in shown, TYPE_CHECKING or _coconut_assert_msg('"{% nope %}" in shown', 'shown', shown)  #237 (line in Coconut source)



def test_any_type_of_output():  #240 (line in Coconut source)
    template = _template("{{ '<>' }}{{ 1 }}{{ {'foo': true} }}")  #241 (line in Coconut source)
    output = unIO(newIORef(()))  #242 (line in Coconut source)
    unIO(runGingerT(  #243 (line in Coconut source)
        makeContextM_(  #244 (line in Coconut source)
            lambda _: pure(null),  #245 (line in Coconut source)
            lambda x: modifyIORef(output, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))),  #246 (line in Coconut source)
            lambda x: (toJSON(x),)),  #247 (line in Coconut source)
        template))  #249 (line in Coconut source)
    assert encodeJSON(list(unIO(readIORef(output)))) == b'["<>",1,{"foo":true}]'  #251 (line in Coconut source)



def test_any_monad():  #254 (line in Coconut source)
    """A function of the context can be an action of the monad below."""  #255 (line in Coconut source)

    @_coconut_tco  #257 (line in Coconut source)
    def count_up(args: T.Any) -> Run[GVal]:  #257 (line in Coconut source)
        return _coconut_tail_call_of(liftRun(modify((_coconut_complex_partial(_coconut.operator.add, {1: len(args)}, 2, ())))).__fmap__)(const(null))  #258 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_up, None, lambda: {"T": lambda: T, "Run": lambda: Run, "GVal": lambda: GVal})  #257 (line in Coconut source)


    counted = runGingerT(  #260 (line in Coconut source)
        easyContext(str, lambda _: modify((_coconut_complex_partial(_coconut.operator.add, {1: 100}, 2, ()))), {"up": fromFunction(count_up)}),  #261 (line in Coconut source)
        _template("{% script %}up(1, 2); echo('-'); up(1);{% endscript %}"))  #262 (line in Coconut source)
    assert execState(counted, 0) == 103  #264 (line in Coconut source)



def test_any_number_of_steps():  #267 (line in Coconut source)
    assert len(_html(  #268 (line in Coconut source)
        "{% for x in xs %}{{ x + 1 }}{% endfor %}", {"xs": range(3000)}  #269 (line in Coconut source)
        )) == sum((len(str(x + 1)) for x in range(3000)))  #270 (line in Coconut source)
    deep = "{{ " + "(" * 50 + "1" + ")" * 50 + " }}"  #271 (line in Coconut source)
    assert _html(deep) == "1"  #272 (line in Coconut source)



def test_records_and_functions_as_variables():  #275 (line in Coconut source)
    class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int')])):  #276 (line in Coconut source)
        __slots__ = ()  #276 (line in Coconut source)
        _coconut_is_data = True  #276 (line in Coconut source)
        __match_args__ = ('name', 'age')  #276 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
        def __eq__(self, other):  #276 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #276 (line in Coconut source)
        def __hash__(self):  #276 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #276 (line in Coconut source)
        if not TYPE_CHECKING:  #276 (line in Coconut source)
            name: str  #276 (line in Coconut source)
            age: int  #276 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #276 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str, "int": lambda: int}, data_fields=('name', 'age'))  #276 (line in Coconut source)
    assert _html(  #277 (line in Coconut source)
        "{{ p.name }} {{ p.age }}{{ shout(p.name) }}{{ n }}{{ html }}", {  #278 (line in Coconut source)
            "p": Person("Ada <3", 36),  #280 (line in Coconut source)
            "shout": fromFunction(unaryShout),  #281 (line in Coconut source)
            "n": None,  #282 (line in Coconut source)
            "html": unsafeRawHtml("<br>")}  #283 (line in Coconut source)
        ) == "Ada &lt;3 36ADA &lt;3!<br>"  #285 (line in Coconut source)



@_coconut_tco  #288 (line in Coconut source)
def unaryShout(args: T.Any) -> Run[GVal]:  #288 (line in Coconut source)
    return _coconut_tail_call_of(pure)(toGVal(args[0][1].asText.upper() + "!"))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unaryShout)  #288 (line in Coconut source)


def test_runtime_errors():  #292 (line in Coconut source)
    _coconut_case_match_to_1 = _result("a\n{{ throw('oh', ' no') }}")  #293 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #294 (line in Coconut source)
    if TYPE_CHECKING:  #294 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #294 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #294 (line in Coconut source)
        err = _coconut.unmatched  #294 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #294 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #294 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_2[0]  #294 (line in Coconut source)
            _coconut_case_match_check_1 = True  #294 (line in Coconut source)
    if _coconut_case_match_check_1:  #294 (line in Coconut source)
        err = _coconut_match_set_name_err  #294 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #294 (line in Coconut source)
        assert runtimeErrorWhat(err) == "RuntimeError"  #295 (line in Coconut source)
        assert runtimeErrorMessage(err) == "oh no"  #296 (line in Coconut source)
        assert {at.sourceLine for at in runtimeErrorWhere(err)} == {1, 2}  #297 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #298 (line in Coconut source)
        if TYPE_CHECKING:  #298 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #298 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #298 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #298 (line in Coconut source)
                _coconut_case_match_check_1 = True  #298 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #298 (line in Coconut source)
            assert False  #299 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #293 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #293 (line in Coconut source)
                _coconut.match_already_handled()  #293 (line in Coconut source)
            else:  #293 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #293 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #293 (line in Coconut source)

    messages = [  #300 (line in Coconut source)
        runtimeErrorMessage(_result(source).x) for source in (  #301 (line in Coconut source)
            "{{ 1 % 0 }}",  #302 (line in Coconut source)
            "{{ split() | dictsort(1, 2, 3, 4) }}",  #303 (line in Coconut source)
            "{{ eval('{{') }}",  #304 (line in Coconut source)
            "{{ filter([1], 2) }}")]  #305 (line in Coconut source)
    assert messages[0] == "division by zero", TYPE_CHECKING or _coconut_assert_msg('messages[0] == "division by zero"', 'messages[0]', messages[0])  #308 (line in Coconut source)
    assert messages[1].startswith("invalid arguments to function 'dictsort'")  #309 (line in Coconut source)
    assert messages[2].startswith("parser error in eval()-ed code: ")  #310 (line in Coconut source)
    assert messages[3] == "attempted to call something that is not a function", TYPE_CHECKING or _coconut_assert_msg('messages[3] == "attempted to call something that is not a function"', 'messages[3]', messages[3])  #311 (line in Coconut source)



def test_state_after_errors():  #314 (line in Coconut source)
    """What was changed for a part of a template is undone, also by an error."""  #315 (line in Coconut source)
    assert _render(  #316 (line in Coconut source)
        str,  #317 (line in Coconut source)
        "{% set x = 1 %}{% try %}{% scope %}{% set x = 2 %}{{ throw('') }}"  #318 (line in Coconut source)
        + "{% endscope %}{% catch * %}{{ x }}{% endtry %}"  #319 (line in Coconut source)
        ) == "1"  #320 (line in Coconut source)
    assert _render(  #321 (line in Coconut source)
        str,  #322 (line in Coconut source)
        "{% macro m() %}lost{{ throw('') }}{% endmacro %}"  #323 (line in Coconut source)
        + "{% try %}{{ m() }}{% catch * %}kept{% endtry %}"  #324 (line in Coconut source)
        ) == "kept"  #325 (line in Coconut source)



def test_warnings():  #328 (line in Coconut source)
    assert _warnings("{{ {'a': 1}.b }}{% for x in 3 %}{% endfor %}{{ 3() }}") == [  #329 (line in Coconut source)
        'invalid index "b"',  #330 (line in Coconut source)
        "wrong type, expected list or dictionary, found 3",  #331 (line in Coconut source)
        "attempted to call something that is not a function"]  #332 (line in Coconut source)
    assert _warnings("{{ raw(1, 2) }}{{ {'a': 1}.a }}") == [  #334 (line in Coconut source)
        "invalid arguments: expected exactly one argument (more given)",]  #335 (line in Coconut source)



def test_locales():  #339 (line in Coconut source)
    silly = {  #340 (line in Coconut source)
        "dateTimeFmt": "It be %A, in the year %y, the clock striketh %H",  #341 (line in Coconut source)
        "wDays": [  #342 (line in Coconut source)
            [f"The Day Of {name}", name[:3]] for name in (  #343 (line in Coconut source)
                "Sunshine", "Monning", "Two", "Woden", "Thor", "Freya", "Saturn")]}  #344 (line in Coconut source)
    source = "{{ '2015-06-13 12:05:43'|date('%c', locale=silly) }}"  #348 (line in Coconut source)
    expected = "It be The Day Of Saturn, in the year 15, the clock striketh 12"  #349 (line in Coconut source)
    assert _html(source, {"silly": silly}) == expected  #350 (line in Coconut source)

    # (or from a function of the context, by its name)
    @_coconut_tco  #353 (line in Coconut source)
    def getlocale(args: T.Any) -> Run[GVal]:  #353 (line in Coconut source)
        return _coconut_tail_call_of(pure)(  #353 (line in Coconut source)
            toGVal(silly if args[1][1].asText == "silly" else None))  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(getlocale, None, lambda: {"T": lambda: T, "Run": lambda: Run, "GVal": lambda: GVal})  #353 (line in Coconut source)


    assert _html(  #357 (line in Coconut source)
        source.replace("=silly", "='silly'"), {"getlocale": fromFunction(getlocale)}  #358 (line in Coconut source)
        ) == expected  #359 (line in Coconut source)



def test_filters_that_haskell_has_no_examples_of():  #362 (line in Coconut source)
    cases = [  #363 (line in Coconut source)
        ("{{ 'a b'|urlencode }}", "a%20b"),  #364 (line in Coconut source)
        ("{{ 1500|filesizeformat }} {{ 2048|filesizeformat(true) }}", "1.5 kB 2 kiB"),  #365 (line in Coconut source)
        ("{{ 'a<b'|length }}", "3"),  #366 (line in Coconut source)
        ("{{ [3, 1, 2]|sort(reverse=true) }}", "321"),  #367 (line in Coconut source)
        ("{{ reverse([1, 2]) }}", "21"),  #368 (line in Coconut source)
        ("{{ zip([1, 2], [3, 4])|json(pretty=false) }}", "[[1,3],[2,4]]"),  #369 (line in Coconut source)
        ("{{ zipwith(sum, [1, 2], [3, 4])|json(pretty=false) }}", "[4,6]"),  #370 (line in Coconut source)
        ("{{ apply(sum, [1, 2], 3) }}", "6"),  #371 (line in Coconut source)
        ("{{ partial(sum, 1)(2) }}", "3"),  #372 (line in Coconut source)
        ("{{ [{'a': 1}, {'a': 2}]|map(attribute='a') }}", "12"),  #373 (line in Coconut source)
        ("{{ printf('%03i|%5.1f|%s', 7, 2.25, 'x') }}", "007|  2.2|x"),  #374 (line in Coconut source)
        ("{{ 2 is in [1, 2] }}{{ 'b' is in {'a': 1} }}", "1"),  #375 (line in Coconut source)
        ("{% if 4 is divisibleby 2 %}yes{% endif %}", "yes"),  #376 (line in Coconut source)
        ("{{ 'aXbX'|replace('X', '-') }}", "a-b-"),  #377 (line in Coconut source)
        ("{{ 2.5|round }}{{ -2.5|truncate }}{{ -2.5|floor }}", "2-2-3")]  #378 (line in Coconut source)
    assert [_render(str, source) for source, _ in cases] == [e for _, e in cases]  #380 (line in Coconut source)



def test_eval():  #383 (line in Coconut source)
    assert _html("{{ eval('<b>{{ x }}</b>', {'x': '<'}) }}{{ x }}") == "<b>&lt;</b>"  #384 (line in Coconut source)



def test_gvals():  #387 (line in Coconut source)
    g = dict([((_coconut_op_U7e_U3e)("name", "Ada")), ((_coconut_op_U7e_U3e)("langs", ["en", "fr"])), ((_coconut_op_U7e_U3e)("n", 3))])  #388 (line in Coconut source)
    assert show(g) == '{"name": "Ada", "langs": ["en", "fr"], "n": 3}'  #389 (line in Coconut source)
    assert keys(g) == Just(["name", "langs", "n"])  #390 (line in Coconut source)
    assert ((_coconut_op_U7e_U21)(g, "name")).__bind__(_coconut_partial(fromGVal, str)) == Just("Ada")  #391 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #392 (line in Coconut source)
    assert ((_coconut_op_U7e_U21)(g, "langs")).__bind__(_coconut_partial(fromGVal, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0])) == Just(["en", "fr"])  #392 (line in Coconut source)
    assert lookupIndex(1, toGVal(["a", "b"])).__fmap__(((lambda _coconut_obj: _coconut_obj.asText) if TYPE_CHECKING else _coconut.operator.attrgetter("asText"))) == Just("b")  #393 (line in Coconut source)
    assert [toInt(toGVal(x)) for x in (3, 2.5, "7", "x", None)] == [  #394 (line in Coconut source)
        Just(3), nothing, Just(7), nothing, nothing]  #395 (line in Coconut source)
    assert gappend(toGVal("a"), toGVal(1)).asText == "a1"  #397 (line in Coconut source)
    assert toJSON(gappend(toGVal([1,]), toGVal([2,]))) == toJSON([1, 2])  #398 (line in Coconut source)
    assert show(list_(gcons(1, [toGVal("x"),]))) == '[1, "x"]'  #399 (line in Coconut source)
    assert printfString("%s is %d", toGVal("x"), toGVal(3.0)) == "x is 3"  #400 (line in Coconut source)
    assert show(marshalGVal(toGVal([fromFunction(unaryShout),]))) == '[""]'  #401 (line in Coconut source)
    assert fromGValEither(int, toGVal("x")) == Left("Conversion from GVal failed")  #402 (line in Coconut source)
    class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #403 (line in Coconut source)
        __slots__ = ()  #403 (line in Coconut source)
        _coconut_is_data = True  #403 (line in Coconut source)
        __match_args__ = ('x', 'y')  #403 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
        def __eq__(self, other):  #403 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
        def __hash__(self):  #403 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
        if not TYPE_CHECKING:  #403 (line in Coconut source)
            x: int  #403 (line in Coconut source)
            y: int  #403 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #403 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('x', 'y'))  #403 (line in Coconut source)
    assert fromGVal(Point, toGVal(Point(1, 2))) == Just(Point(1, 2))  #404 (line in Coconut source)



def test_arguments():  #407 (line in Coconut source)
    args = [(nothing, 1), (Just("c"), 3), (Just("z"), 26), (nothing, 2)]  #408 (line in Coconut source)
    assert extractArgs(["a", "b", "c"], args) == (  #409 (line in Coconut source)
        {"a": 1, "c": 3}, [2,], {"z": 26}, ["b",])  #410 (line in Coconut source)
    assert extractArgsDefL([("a", 0), ("b", 0), ("c", 0)], args[:2]) == Right([1, 0, 3])  #412 (line in Coconut source)
    assert extractArgsL(["a",], args) == Left(([2,], {"c": 3, "z": 26}, []))  #413 (line in Coconut source)



def test_hoisting():  #416 (line in Coconut source)
    """A context for text, used by a template for HTML."""  #417 (line in Coconut source)
    output = unIO(newIORef(""))  #418 (line in Coconut source)
    context = easyContext(str, lambda x: modifyIORef(output, (_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))), {"x": "<"})  #419 (line in Coconut source)
    unIO(runGingerT(  #420 (line in Coconut source)
        hoistContext(Html, ((lambda _coconut_obj: _coconut_obj.unHtml) if TYPE_CHECKING else _coconut.operator.attrgetter("unHtml")), context), _template("{{ x }}{% set y = 2 %}{{ y }}")))  #421 (line in Coconut source)
    assert unIO(readIORef(output)) == "<2"  #423 (line in Coconut source)



def test_round_trips():  #426 (line in Coconut source)
    time = TimeOfDay(3, 4, 5)  #427 (line in Coconut source)
    zoned = ZonedTime(  #428 (line in Coconut source)
        LocalTime(fromGregorian(-20, 2, 3), time), TimeZone(-90, True, "X"))  #429 (line in Coconut source)
    def ok(tp: T.Any, x: T.Any) -> bool:  #431 (line in Coconut source)
        return fromGVal(tp, toGVal(x)) == Just(x)  #431 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #431 (line in Coconut source)


    assert ok(LocalTime, zoned.zonedTimeToLocalTime)  #432 (line in Coconut source)
    assert ok(TimeZone, zoned.zonedTimeZone)  #433 (line in Coconut source)
    assert ok(ZonedTime, zoned)  #434 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[str]  #435 (line in Coconut source)
    assert ok(_coconut.Annotated['_coconut.typing.Optional[str]', _coconut_type_expr_1], "x") and ok(type(None), None)  #435 (line in Coconut source)
    assertProperty(forAll(arbitrary(int), _coconut_partial(ok, int)))  #436 (line in Coconut source)
    assertProperty(forAll(arbitrary(bool), _coconut_partial(ok, bool)))  #437 (line in Coconut source)
    assertProperty(forAll(arbitrary(str), _coconut_partial(ok, str)))  #438 (line in Coconut source)
    assertProperty(forAll(arbitrary(bytes), _coconut_partial(ok, bytes)))  #439 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #440 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #440 (line in Coconut source)
    assertProperty(forAll(arbitrary(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_2]), _coconut_partial(ok, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_3])))  #440 (line in Coconut source)
    assertProperty(forAll(  #441 (line in Coconut source)
        arbitrary(Maybe[int]), lambda x: fromGVal(Maybe[int], toGVal(x)) == Just(x)))  #442 (line in Coconut source)



@_coconut_tco  #446 (line in Coconut source)
def _statements(depth: int) -> Gen[Statement[Unit]]:  #446 (line in Coconut source)
    _coconut_where_text_0 = arbitrary(str).__fmap__(lambda s: LiteralS((), html(s)))  #448 (line in Coconut source)
    _coconut_where_simple_0 = oneof([  #449 (line in Coconut source)
        Gen.__pure__(NullS(())),  #450 (line in Coconut source)
        _coconut_where_text_0,  #451 (line in Coconut source)
        *([_statements(depth - 1).__fmap__(_coconut_partial(ScopedS, ())),] if depth else [])])  #452 (line in Coconut source)
    _coconut_where_many__0 = choose((0, 5)).__bind__(  #454 (line in Coconut source)
        lambda n: vectorOf(n, _statements(depth - 1))  #455 (line in Coconut source)
        ).__fmap__(_coconut_partial(MultiS, ())) if depth else _coconut_where_simple_0  #456 (line in Coconut source)


    return _coconut_tail_call_of(oneof)([_coconut_where_simple_0, *([_coconut_where_many__0,] if depth else [])])  #447 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statements)  #446 (line in Coconut source)


def test_optimizing_changes_nothing():  #459 (line in Coconut source)
    context = makeContextText(lambda _: null)  #460 (line in Coconut source)
    assertProperty(forAll(  #461 (line in Coconut source)
        _statements(3).__fmap__(lambda s: Template(s)),  #462 (line in Coconut source)
        lambda t: runGinger(context, t) == runGinger(context, optimize(t))))  #463 (line in Coconut source)



def test_what_the_optimizer_does():  #467 (line in Coconut source)
    def optimized(source: str) -> T.Any:  #468 (line in Coconut source)
        return fmap(const(()), optimize(_template(source))).templateBody  #469 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optimized, None, lambda: {"str": lambda: str, "T": lambda: T})  #468 (line in Coconut source)


    assert (isinstance)(optimized("a{# - #}b{% if 1 + 1 == 2 %}c{% else %}d{% endif %}"), (  #471 (line in Coconut source)
        LiteralS))  #472 (line in Coconut source)
    assert optimized("{{ 2 * 3 }}") == InterpolationS(  #474 (line in Coconut source)
        (), NumberLiteralE((), Scientific(6)))  #475 (line in Coconut source)
    # not if the function could be another one
    assert not (  #478 (line in Coconut source)
        (isinstance)(  #480 (line in Coconut source)
        optimized("{% set product = raw %}{{ 2 * 3 }}").statements[-1].expression,  #479 (line in Coconut source)
        NumberLiteralE))  #480 (line in Coconut source)
    # an error is still there
    assert (isinstance)(_result("{{ 1 // 0 }}"), Left)  #483 (line in Coconut source)
