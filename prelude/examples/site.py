#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x56a3cfed

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/site.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
A website made from notes: a build program (Development.Shake) that turns each
note in pages/ from Markdown into a page of HTML (Commonmark), with a template
(Text.Mustache), an index of all of them, and a style (Clay). It only makes
again what a change affects: a note's text only its own page, its title the
index too, and the template everything.

    python -m prelude.examples.site -j
    python -m prelude.examples.site --lint --verbose public/index.html
    python -m prelude.examples.site clean

A note's first line is its title, as a heading (# Title). A template has
{{title}} and {{{body}}}.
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude import Clay as C  #19 (line in Coconut source)
from prelude.Commonmark import Html  #20 (line in Coconut source)
from prelude.Commonmark import commonmarkWith  #20 (line in Coconut source)
from prelude.Commonmark import defaultSyntaxSpec  #20 (line in Coconut source)
from prelude.Commonmark import renderHtml  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import gfmExtensions  #21 (line in Coconut source)
from prelude.Commonmark.Extensions import smartPunctuationSpec  #21 (line in Coconut source)
from prelude.Development.Shake import Action  #22 (line in Coconut source)
from prelude.Development.Shake import RuleResult  #22 (line in Coconut source)
from prelude.Development.Shake import Rules  #22 (line in Coconut source)
from prelude.Development.Shake import addOracleCache  #22 (line in Coconut source)
from prelude.Development.Shake import askOracle  #22 (line in Coconut source)
from prelude.Development.Shake import askOracles  #22 (line in Coconut source)
from prelude.Development.Shake import getDirectoryFiles  #22 (line in Coconut source)
from prelude.Development.Shake import need  #22 (line in Coconut source)
from prelude.Development.Shake import newCache  #22 (line in Coconut source)
from prelude.Development.Shake import readFile_  #22 (line in Coconut source)
from prelude.Development.Shake import removeFilesAfter  #22 (line in Coconut source)
from prelude.Development.Shake import shakeArgs  #22 (line in Coconut source)
from prelude.Development.Shake import shakeOptions  #22 (line in Coconut source)
from prelude.Development.Shake import want  #22 (line in Coconut source)
from prelude.Development.Shake import withTargetDocs  #22 (line in Coconut source)
from prelude.Development.Shake import writeFileChanged  #22 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U25_U3e  #22 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U7e_U3e  #22 (line in Coconut source)
from prelude.Development.Shake.FilePath import takeBaseName  #42 (line in Coconut source)
from prelude.Lucid import a_  #43 (line in Coconut source)
from prelude.Lucid import href_  #43 (line in Coconut source)
from prelude.Lucid import li_  #43 (line in Coconut source)
from prelude.Lucid import renderText  #43 (line in Coconut source)
from prelude.Lucid import ul_  #43 (line in Coconut source)
from prelude.Text.Mustache import Template  #44 (line in Coconut source)
from prelude.Text.Mustache import compileTemplate  #44 (line in Coconut source)
from prelude.Text.Mustache import substitute  #44 (line in Coconut source)


# The question of what a note is called, which rules that need the answer
# depend on, rather than on the whole note:
class Title(_coconut.NamedTuple("Title", [("path", 'str')]), RuleResult[str]):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('path',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        path: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def title(question: Title) -> Action[str]:  #52 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda text: text.partition("\n")[0].strip("# "), readFile_(question.path))  #53 (line in Coconut source)


#: Markdown as GitHub has it, with curly quotes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(title)  #52 (line in Coconut source)


SYNTAX = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(smartPunctuationSpec, gfmExtensions), defaultSyntaxSpec)  #57 (line in Coconut source)


#: What the pages look like
STYLE: C.Css = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #61 (line in Coconut source)
    C.body(  #62 (line in Coconut source)
        C.sym2(C.margin, C.em(2), C.auto),  #63 (line in Coconut source)
        C.maxWidth(C.em(40)),  #64 (line in Coconut source)
        C.fontFamily(["Georgia",], [C.serif,]),  #65 (line in Coconut source)
        C.lineHeight(C.unitless(1.5))),  #66 (line in Coconut source)
    C.a(C.textDecoration(C.none), C.hover(C.textDecoration(C.underline)))),  #68 (line in Coconut source)
    C.code(C.backgroundColor(C.whitesmoke), C.sym(C.borderRadius, C.px(3)))))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def body(path: str, text: str) -> str:  #73 (line in Coconut source)
    """The HTML for a note, without its title."""  #74 (line in Coconut source)
    return _coconut_tail_call_of((either))(  #75 (line in Coconut source)
        lambda err: error(str(err)),  #76 (line in Coconut source)
        renderHtml,  #77 (line in Coconut source)
        commonmarkWith(Html, SYNTAX, path, text.partition("\n")[2]))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(body)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def compiled(path: str) -> Action[Template]:  #81 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #82 (line in Coconut source)
        lambda text: (either)(lambda err: error(str(err)), ident, compileTemplate(path, text)),  #83 (line in Coconut source)
        readFile_(path))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compiled)  #81 (line in Coconut source)


@do  #87 (line in Coconut source)
@_coconut_lazy_annotated  #88 (line in Coconut source)
async def rules() -> Rules[Unit]:  #88 (line in Coconut source)
    await want(["public/index.html", "public/style.css"])  #89 (line in Coconut source)
    await addOracleCache(Title, title)  #90 (line in Coconut source)
    # (which is read and compiled once in each build, however many pages use it)
    template = await newCache(compiled)  #92 (line in Coconut source)

    @do  #94 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "Action": lambda: not TYPE_CHECKING and Action, "Unit": lambda: not TYPE_CHECKING and Unit})  #95 (line in Coconut source)
    async def page(out: str) -> Action[Unit]:  #95 (line in Coconut source)
        note = f"pages/{takeBaseName(out)}.md"  #96 (line in Coconut source)
        name = await askOracle(Title(note))  #97 (line in Coconut source)
        layout = await template("template.html")  #98 (line in Coconut source)
        text = await readFile_(note)  #99 (line in Coconut source)
        return writeFileChanged(  #100 (line in Coconut source)
            out, substitute(layout, {"title": name, "body": body(note, text)}))  #101 (line in Coconut source)


    @do  #104 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "Action": lambda: not TYPE_CHECKING and Action, "Unit": lambda: not TYPE_CHECKING and Unit})  #105 (line in Coconut source)
    async def index(out: str) -> Action[Unit]:  #105 (line in Coconut source)
        notes = await getDirectoryFiles("pages", ["*.md",])  #106 (line in Coconut source)
        pages = [takeBaseName(note) + ".html" for note in notes]  #107 (line in Coconut source)
        await need(["public/" + page_ for page_ in pages])  #108 (line in Coconut source)
        titles = await askOracles([Title("pages/" + note) for note in notes])  #109 (line in Coconut source)
        layout = await template("template.html")  #110 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(li_(a_([href_(path),], name))) for [path, name] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #113 (line in Coconut source)
        else:  #111 (line in Coconut source)
            @_coconut_tco  #111 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #111 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut.unmatched  #111 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut.unmatched  #111 (line in Coconut source)
                    path = _coconut.unmatched  #113 (line in Coconut source)
                    name = _coconut.unmatched  #113 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #111 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((path, name))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #111 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #111 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((path, name))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_temp_0[0]  #111 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_0[1]  #111 (line in Coconut source)
                if _coconut_match_kwargs:  #111 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((path, name))', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)
                path = _coconut_match_set_name_path  #111 (line in Coconut source)
                name = _coconut_match_set_name_name  #111 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #111 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((path, name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
                return _coconut_tail_call_of(li_)(a_([href_(path),], name))  #113 (line in Coconut source)

        links = ul_(  #111 (line in Coconut source)
            foldMap(  #112 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(li_(a_([href_(path),], name))) for [path, name] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #113 (line in Coconut source)
                list(zip(pages, titles))))  #114 (line in Coconut source)
        return writeFileChanged(  #117 (line in Coconut source)
            out, substitute(layout, {"title": "Notes", "body": renderText(links)}))  #118 (line in Coconut source)

    # (a file's own rule goes before a pattern's)

    await ((_coconut_op_U25_U3e)("public/index.html", index))  #122 (line in Coconut source)
    await ((_coconut_op_U25_U3e)("public/*.html", page))  #123 (line in Coconut source)
    await ((_coconut_op_U25_U3e)(  #124 (line in Coconut source)
        "public/style.css", _coconut_complex_partial(writeFileChanged, {1: C.renderWith(C.compact, [], STYLE)}, 2, ())))  #125 (line in Coconut source)
    return withTargetDocs(  #127 (line in Coconut source)
        "Removes the website", (_coconut_op_U7e_U3e)("clean", removeFilesAfter("public", ["//*",])))  #128 (line in Coconut source)



main: IO[Unit] = shakeArgs(shakeOptions, rules())  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


if __name__ == "__main__":  #135 (line in Coconut source)
    unIO(main)  #136 (line in Coconut source)
