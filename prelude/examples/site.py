#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeadbfcec

# Compiled with Coconut version 3.4.0-post_dev27
# This file was compiled from ../../prelude-source/examples/site.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
A website made from notes: a build program (Development.Shake) that turns each
note in pages/ into a page of HTML, with a template (Text.Mustache) and an
index of all of them. It only makes again what a change affects: a note's text
only its own page, its title the index too, and the template everything.

    python -m prelude.examples.site -j
    python -m prelude.examples.site --lint --verbose public/index.html
    python -m prelude.examples.site clean

A note's first line is its title, and blank lines separate its paragraphs. A
template has {{title}} and {{{body}}}.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev27', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



from prelude import *  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.Development.Shake import Action  #17 (line in Coconut source)
from prelude.Development.Shake import RuleResult  #17 (line in Coconut source)
from prelude.Development.Shake import Rules  #17 (line in Coconut source)
from prelude.Development.Shake import addOracleCache  #17 (line in Coconut source)
from prelude.Development.Shake import askOracle  #17 (line in Coconut source)
from prelude.Development.Shake import askOracles  #17 (line in Coconut source)
from prelude.Development.Shake import copyFileChanged  #17 (line in Coconut source)
from prelude.Development.Shake import getDirectoryFiles  #17 (line in Coconut source)
from prelude.Development.Shake import need  #17 (line in Coconut source)
from prelude.Development.Shake import newCache  #17 (line in Coconut source)
from prelude.Development.Shake import readFile_  #17 (line in Coconut source)
from prelude.Development.Shake import removeFilesAfter  #17 (line in Coconut source)
from prelude.Development.Shake import shakeArgs  #17 (line in Coconut source)
from prelude.Development.Shake import shakeOptions  #17 (line in Coconut source)
from prelude.Development.Shake import want  #17 (line in Coconut source)
from prelude.Development.Shake import withTargetDocs  #17 (line in Coconut source)
from prelude.Development.Shake import writeFileChanged  #17 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U25_U3e  #17 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U7e_U3e  #17 (line in Coconut source)
from prelude.Development.Shake.FilePath import takeBaseName  #38 (line in Coconut source)
from prelude.Lucid import a_  #39 (line in Coconut source)
from prelude.Lucid import href_  #39 (line in Coconut source)
from prelude.Lucid import li_  #39 (line in Coconut source)
from prelude.Lucid import p_  #39 (line in Coconut source)
from prelude.Lucid import renderText  #39 (line in Coconut source)
from prelude.Lucid import ul_  #39 (line in Coconut source)
from prelude.Text.Mustache import Template  #40 (line in Coconut source)
from prelude.Text.Mustache import compileTemplate  #40 (line in Coconut source)
from prelude.Text.Mustache import substitute  #40 (line in Coconut source)


# The question of what a note is called, which rules that need the answer
# depend on, rather than on the whole note:
class Title(_coconut.typing.NamedTuple("Title", [("path", 'str')]), RuleResult[str]):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('path',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        path: str  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def title(question: Title) -> Action[str]:  #48 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda text: text.partition("\n")[0].strip(), readFile_(question.path))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(title)  #48 (line in Coconut source)


def paragraphs(text: str) -> str:  #52 (line in Coconut source)
    """The HTML for a note, without its title."""  #53 (line in Coconut source)
    return "".join((renderText(p_(block.strip())) for block in text.partition("\n")[2].split("\n\n") if block.strip()))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paragraphs)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def compiled(path: str) -> Action[Template]:  #57 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda text: (either)(lambda err: error(str(err)), ident, compileTemplate(path, text)), readFile_(path))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compiled)  #57 (line in Coconut source)


@do  #61 (line in Coconut source)
async def rules() -> Rules[Unit]:  #62 (line in Coconut source)
    await want(["public/index.html", "public/style.css"])  #63 (line in Coconut source)
    await addOracleCache(Title, title)  #64 (line in Coconut source)
# (which is read and compiled once in each build, however many pages use it)
    template = await newCache(compiled)  #66 (line in Coconut source)

    @do  #68 (line in Coconut source)
    async def page(out: str) -> Action[Unit]:  #69 (line in Coconut source)
        note = f"pages/{takeBaseName(out)}.txt"  #70 (line in Coconut source)
        name = await askOracle(Title(note))  #71 (line in Coconut source)
        layout = await template("template.html")  #72 (line in Coconut source)
        text = await readFile_(note)  #73 (line in Coconut source)
        return writeFileChanged(out, substitute(layout, {"title": name, "body": paragraphs(text)}))  #74 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(page, None, lambda: {"str": lambda: str, "Action": lambda: Action, "Unit": lambda: Unit})  #68 (line in Coconut source)


    @do  #76 (line in Coconut source)
    async def index(out: str) -> Action[Unit]:  #77 (line in Coconut source)
        notes = await getDirectoryFiles("pages", ["*.txt",])  #78 (line in Coconut source)
        pages = [takeBaseName(note) + ".html" for note in notes]  #79 (line in Coconut source)
        await need(["public/" + page_ for page_ in pages])  #80 (line in Coconut source)
        titles = await askOracles([Title("pages/" + note) for note in notes])  #81 (line in Coconut source)
        layout = await template("template.html")  #82 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(li_(a_([href_(path),], name))) for [path, name] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
        else:  #83 (line in Coconut source)
            @_coconut_tco  #83 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #83 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
                _coconut_match_check_0 = False  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #83 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #83 (line in Coconut source)
                    path = _coconut_sentinel  #83 (line in Coconut source)
                    name = _coconut_sentinel  #83 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
                if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #83 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_0[0]  #83 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_0[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    path = _coconut_match_set_name_path  #83 (line in Coconut source)
                    name = _coconut_match_set_name_name  #83 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #83 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'links = ul_(foldMap((def ((path, name)) => li_(a_([href_(path)], name))), list(zip(pages, titles))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
                if _coconut_match_check_0 is False:  #83 (line in Coconut source)
                    raise _coconut_FunctionMatchError('links = ul_(foldMap((def ((path, name)) => li_(a_([href_(path)], name))), list(zip(pages, titles))))', _coconut_match_args)  #83 (line in Coconut source)
                return _coconut_tail_call_of(li_)(a_([href_(path),], name))  #83 (line in Coconut source)

        links = ul_(foldMap((((lambda _coconut_lambda_arg_0: ([(li_(a_([href_(path),], name))) for [path, name] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(zip(pages, titles))))  #83 (line in Coconut source)
        return writeFileChanged(out, substitute(layout, {"title": "Notes", "body": renderText(links)}))  #84 (line in Coconut source)

# (a file's own rule goes before a pattern's)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(index, None, lambda: {"str": lambda: str, "Action": lambda: Action, "Unit": lambda: Unit})  #76 (line in Coconut source)


    await ((_coconut_op_U25_U3e)("public/index.html", index))  #87 (line in Coconut source)
    await ((_coconut_op_U25_U3e)("public/*.html", page))  #88 (line in Coconut source)
    await ((_coconut_op_U25_U3e)("public/style.css", _coconut_partial(copyFileChanged, "style.css")))  #89 (line in Coconut source)
    return withTargetDocs("Removes the website", (_coconut_op_U7e_U3e)("clean", removeFilesAfter("public", ["//*",])))  #90 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules)  #61 (line in Coconut source)


main: IO[Unit] = shakeArgs(shakeOptions, rules())  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


if __name__ == "__main__":  #96 (line in Coconut source)
    unIO(main)  #97 (line in Coconut source)
