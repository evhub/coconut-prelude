#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x61bb1c26

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_layout.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the layout of the package itself."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import ast  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import re  #5 (line in Coconut source)
import subprocess  #6 (line in Coconut source)
import sys  #7 (line in Coconut source)
from importlib import import_module  #8 (line in Coconut source)
from inspect import ismodule  #9 (line in Coconut source)
from pathlib import Path  #10 (line in Coconut source)
from pkgutil import walk_packages  #11 (line in Coconut source)
from textwrap import dedent  #12 (line in Coconut source)

import pytest  #14 (line in Coconut source)

import prelude  #16 (line in Coconut source)


def test_no_stale_modules() -> None:  #19 (line in Coconut source)
    # turning X.coco into X/__init__.coco leaves the X.py that was generated from it behind
    root = Path(prelude.__file__).parent  #21 (line in Coconut source)
    assert (  #22 (line in Coconut source)
        [str(path) for path in root.rglob("*.py") if path.with_suffix("").is_dir()] == [])  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_stale_modules)  #19 (line in Coconut source)


def test_one_header() -> None:  #27 (line in Coconut source)
    # every folder needs an __init__.coco: Coconut writes another copy of its __coconut__.py in each package below one
    #  that doesn't have one, which are slow to type-check
    assert len(list(Path(prelude.__file__).parent.rglob("__coconut__.py"))) == 1  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_one_header)  #27 (line in Coconut source)


def test_all_names_exist() -> None:  #33 (line in Coconut source)
    names = [  #34 (line in Coconut source)
        info.name  #35 (line in Coconut source)
        for info in walk_packages(prelude.__path__, "prelude.")  #36 (line in Coconut source)
        if ".tests" not in info.name]  #37 (line in Coconut source)
    modules = [import_module(name) for name in names if name != "prelude.__coconut__"]  #39 (line in Coconut source)
    missing = [  #40 (line in Coconut source)
        (m.__name__, x)  #41 (line in Coconut source)
        for m in modules  #42 (line in Coconut source)
        for x in getattr(m, "__all__", ())  #43 (line in Coconut source)
        if not hasattr(m, x)]  #44 (line in Coconut source)
    assert missing == [] and len(modules) > 500  #46 (line in Coconut source)
    # importing X.Y sets the attribute Y of X, so X can't have something else with that name (apart
    #  from Hedgehog's modules, unless it imports X.Y before that)
    hidden = [  #49 (line in Coconut source)
        f"{m.__name__}.{x}"  #50 (line in Coconut source)
        for m in modules  #51 (line in Coconut source)
        for x in getattr(m, "__all__", ())  #52 (line in Coconut source)
        if ismodule(getattr(m, x))]  #53 (line in Coconut source)
    assert hidden == ["prelude.Hedgehog.Gen", "prelude.Hedgehog.Range"]  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_all_names_exist)  #33 (line in Coconut source)


def test_submodules_hide_nothing() -> None:  #58 (line in Coconut source)
    # nor can X import something from elsewhere with that name, unless it's after X.Y is imported
    #  (or only for a base class or an annotation, as in these two)
    root = Path(prelude.__file__).parent  #61 (line in Coconut source)
    imported = [(  #62 (line in Coconut source)
            import_module(".".join(path.relative_to(root.parent).parent.parts)),  #64 (line in Coconut source)
            module,  #65 (line in Coconut source)
            alias)  #66 (line in Coconut source)
        for path in root.rglob("*/__init__.py")  #68 (line in Coconut source)
        for node in ast.parse(path.read_text("utf-8")).body  #69 (line in Coconut source)
        if (isinstance)(node, ast.ImportFrom)  #70 (line in Coconut source)
        for module in [node.module or "",]  #71 (line in Coconut source)
        if module.startswith("prelude.")  #72 (line in Coconut source)
        for alias in node.names]  #73 (line in Coconut source)
    hidden = {  #75 (line in Coconut source)
        f"{package.__name__}.{name}"  #76 (line in Coconut source)
        for package, module, alias in imported  #77 (line in Coconut source)
        for name in [alias.asname or alias.name,]  #78 (line in Coconut source)
        if ismodule(getattr(package, name, None))  #79 (line in Coconut source)
        and not ismodule(getattr(import_module(module), alias.name))}  #80 (line in Coconut source)
    assert hidden == {  #82 (line in Coconut source)
        "prelude.Control.Monad.Logger.CallStack", "prelude.Test.QuickCheck.Monadic"  #83 (line in Coconut source)
        } and len(imported) > 1000  #84 (line in Coconut source)


# (a string, with its line breaks, or a comment)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_submodules_hide_nothing)  #58 (line in Coconut source)


LITERAL = re.compile(  #88 (line in Coconut source)
    r'''"""(?:\\.|[^\\])*?"""|\'{3}(?:\\.|[^\\])*?\'{3}|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|\#[^\n]*''',  #89 (line in Coconut source)
    re.DOTALL)  #90 (line in Coconut source)
# .name, a backtick call, or a custom operator
CONTINUES = re.compile(r"\s*(\.[A-Za-z_]|`|[-+*/<>=&|^%!$~.]{2,}(\s|$))")  #93 (line in Coconut source)


def _without_text(literal: re.Match[str]) -> str:  #96 (line in Coconut source)
    _coconut_where_text_0 = literal[0]  #97 (line in Coconut source)
    _coconut_where_kind_0 = "" if _coconut_where_text_0[0] == "#" else "DOC" if _coconut_where_text_0[:3] in ('"""', "'''") else "TEXT"  #98 (line in Coconut source)


    return "\n" * _coconut_where_text_0.count("\n") + _coconut_where_kind_0  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_text)  #96 (line in Coconut source)


def unparenthesized(code: str) -> _coconut.typing.Sequence[int]:  #101 (line in Coconut source)
    """
    The numbers of the lines that look like they continue the line before them, but
    are statements of their own, since they aren't inside brackets. (After a
    docstring, there's nothing that they could continue.)
    """  #106 (line in Coconut source)
    _coconut_where_lines_0 = LITERAL.sub(_without_text, code).split("\n")  #112 (line in Coconut source)
    _coconut_where_depths_0 = scan(  #113 (line in Coconut source)
        lambda depth, line: depth + sum(((c in "([{") - (c in ")]}") for c in line)), _coconut_where_lines_0, 0)  #114 (line in Coconut source)
    _coconut_where_previous_0 = scan(lambda before, line: line.strip() or before, _coconut_where_lines_0, "")  #118 (line in Coconut source)


    return [  #107 (line in Coconut source)
        i  #108 (line in Coconut source)
        for i, (line, depth, before) in enumerate(zip(_coconut_where_lines_0, _coconut_where_depths_0, _coconut_where_previous_0), 1)  #109 (line in Coconut source)
        if depth == 0 and CONTINUES.match(line) and before != "DOC"]  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unparenthesized)  #101 (line in Coconut source)


def test_continued_lines_are_in_parentheses() -> None:  #121 (line in Coconut source)
    # most of these compile without a warning, and throw away the line before them
    assert unparenthesized("def f(x) =\n    g(x)\n    .upper()\n") == [3,]  #123 (line in Coconut source)
    assert unparenthesized("y = g(x)  # (\n`max` 2\n") == [2,]  #124 (line in Coconut source)
    assert unparenthesized("y = xs\n<> ys\n") == [2,]  #125 (line in Coconut source)
    assert unparenthesized("y = (\n    g(x)\n    .upper()\n    `max` 2\n)\n") == []  #126 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        unparenthesized('def f(x) =\n    """Its\n    name."""\n\n    .name ..> x\n')  #128 (line in Coconut source)
        == [])  #129 (line in Coconut source)
    assert unparenthesized('x = """\n    a b\n""".split()\n') == []  #131 (line in Coconut source)
    source = Path(prelude.__file__).parent.parent / "prelude-source"  #132 (line in Coconut source)
    found = [  #133 (line in Coconut source)
        f"{path.relative_to(source)}:{i}"  #134 (line in Coconut source)
        for path in source.rglob("*.coco")  #135 (line in Coconut source)
        for i in unparenthesized(path.read_text("utf-8"))]  #136 (line in Coconut source)
    assert found == []  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_continued_lines_are_in_parentheses)  #121 (line in Coconut source)


def examples(doc: str) -> _coconut.typing.Sequence[str]:  #141 (line in Coconut source)
    """The indented blocks of a module's docstring, but without ..., comments, and tables' symbols."""  #142 (line in Coconut source)
    return [  #143 (line in Coconut source)
        re.sub(  #144 (line in Coconut source)
            r"^\s*(\.\.\.|--|\*\*/|\$\$).*", "", dedent(block), flags=re.MULTILINE  #145 (line in Coconut source)
        ).strip("\n")  #146 (line in Coconut source)
        for block in re.findall(r"(?:^(?: {4}.*)?\n)+", doc + "\n", re.MULTILINE)  #147 (line in Coconut source)
        # (what starts like that is what check prints, in Test.LeanCheck)
        if block.strip() and not block.strip().startswith("*** ")]  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(examples)  #141 (line in Coconut source)


def test_finding_examples() -> None:  #153 (line in Coconut source)
    assert examples("Some\n\n    x = 1\n\n    f(\n        x\n    )\n\ntext") == [  #154 (line in Coconut source)
        "x = 1\n\nf(\n    x\n)",]  #155 (line in Coconut source)
    assert examples("It prints\n\n    *** Failed!\n    [0]\n\n") == []  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_finding_examples)  #153 (line in Coconut source)


@pytest.mark.parametrize("part", range(8))  #160 (line in Coconut source)
@_coconut_lazy_annotated  #161 (line in Coconut source)
def test_docstrings(part: int) -> None:  #161 (line in Coconut source)
    # (in parts, since all of them together take minutes on a slow machine)
    root = Path(prelude.__file__).parent  #163 (line in Coconut source)
    modules = [  #164 (line in Coconut source)
        (path.relative_to(root), ast.parse(path.read_text("utf-8")))  #165 (line in Coconut source)
        for path in sorted(root.rglob("*.py"))[part::8]]  #166 (line in Coconut source)
    docs = [  #168 (line in Coconut source)
        (path, ("" if (__coconut_none_coalesce_0__ := ast.get_docstring(node)) is None else __coconut_none_coalesce_0__))  #169 (line in Coconut source)
        for path, module in modules  #170 (line in Coconut source)
        for node in ast.walk(module)  #171 (line in Coconut source)
        if (isinstance)(node, (  #172 (line in Coconut source)
            ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))]  #173 (line in Coconut source)
    # (a \n or \x00 has to be written with two backslashes, or it's the character itself)
    assert [path for path, doc in docs if re.search(r"[\x00-\x09\x0b-\x1f]", doc)] == []  #177 (line in Coconut source)
    continued = [  #178 (line in Coconut source)
        f"{path}: {example}"  #179 (line in Coconut source)
        for path, module in modules  #180 (line in Coconut source)
        for example in examples(((("" if _coconut_x is None else _coconut_x) for _coconut_x in (ast.get_docstring(module),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ("" if _coconut_x is None else _coconut_x))(ast.get_docstring(module))))  #181 (line in Coconut source)
        if unparenthesized(example)]  #182 (line in Coconut source)
    assert continued == [] and len(docs) > 1000  #184 (line in Coconut source)


# imports each module in a process of its own, with only the Prelude already loaded

IMPORT_EACH = """
import os, sys
from importlib import import_module
import prelude
for name in sys.argv[1:]:
    pid = os.fork()
    if pid == 0:
        try:
            import_module(name)
        except BaseException as err:
            print(name, repr(err), flush=True)
        os._exit(0)
    os.waitpid(pid, 0)
"""  #201 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def import_each(cwd: Path, names: _coconut.typing.Sequence[str]) -> str:  #204 (line in Coconut source)
    return _coconut_tail_call_of(((lambda result: result.stdout + result.stderr)))(subprocess.run([sys.executable, "-c", IMPORT_EACH, *names], capture_output=True, text=True, cwd=cwd))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(import_each)  #204 (line in Coconut source)


@pytest.mark.skipif(not hasattr(os, "fork"), reason="needs fork")  #210 (line in Coconut source)
@pytest.mark.parametrize("part", range(8))  #211 (line in Coconut source)
@_coconut_lazy_annotated  #212 (line in Coconut source)
def test_any_module_can_be_imported_first(part: int) -> None:  #212 (line in Coconut source)
    # (modules that import each other might only work if one of them comes first;
    #  in parts, since all of them together take minutes on a slow machine)
    root = Path(prelude.__file__).parent  #215 (line in Coconut source)
    paths = [  #216 (line in Coconut source)
        path.relative_to(root.parent).with_suffix("").parts  #217 (line in Coconut source)
        for path in root.rglob("*.py")]  #218 (line in Coconut source)
    names = [  #220 (line in Coconut source)
        ".".join(parts[:-1] if parts[-1] == "__init__" else parts)  #221 (line in Coconut source)
        for parts in paths if "tests" not in parts and parts[-1] not in (  #222 (line in Coconut source)
            "__main__", "__coconut__")]  #223 (line in Coconut source)
    results = (  #226 (line in Coconut source)
        (list)(  #230 (line in Coconut source)
        thread_map(  #227 (line in Coconut source)
            _coconut_partial(import_each, root.parent), [names[part + 8 * i::32] for i in range(4)])))  #228 (line in Coconut source)
    assert results == ["",] * 4 and len(names) > 500  #232 (line in Coconut source)
