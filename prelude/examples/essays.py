#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2cec0b4a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/examples/essays.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A site of essays, made with Hakyll from a folder that has only Markdown in it:
a page for each essay and each tag, a front page, a feed, and a stylesheet.
The templates are ordinary ones of Hakyll's, but they're in the program, as is
the stylesheet, which is made with Clay.

    python -m prelude.examples.essays FOLDER build
    python -m prelude.examples.essays FOLDER watch

An essay is a file such as FOLDER/2024-05-01-on-tea.md, that starts with

    ---
    title: On tea
    tags: drinks, habits
    ---

The site is made in FOLDER/_site, where only what has changed is made again. If
an essay has a line with just "<!--more-->", the feed has what's before it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import os.path  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #24 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #24 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #25 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #25 (line in Coconut source)
from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #27 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Hakyll")  # NOQA (everything that a site needs)  #28 (line in Coconut source)
from prelude.Hakyll import *  # NOQA (everything that a site needs)  #28 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (everything that a site needs)  #28 (line in Coconut source)
from prelude.System.Environment import getArgs  #29 (line in Coconut source)
from prelude.System.Environment import withArgs  #29 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #30 (line in Coconut source)
from prelude.System.IO import stderr  #30 (line in Coconut source)
import prelude.Clay as C  #31 (line in Coconut source)

# What pages look like:

PAGE = readTemplate("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>$title$</title>
<link rel="stylesheet" href="/style.css">
<link rel="alternate" type="application/atom+xml" href="/feed.xml">
</head>
<body>
<nav><a href="/index.html">Essays</a></nav>
<h1>$title$</h1>
$body$
</body>
</html>
""")  #49 (line in Coconut source)

ESSAY = readTemplate("""<p class="about">$date$$if(tags)$, about $topics$$endif$</p>
$body$
""")  #53 (line in Coconut source)

LIST = readTemplate("""<ul>
$for(essays)$<li><a href="$url$">$title$</a> <span class="about">$date$</span></li>
$endfor$</ul>
$if(topics)$<p>Topics: $topics$</p>
$endif$""")  #59 (line in Coconut source)


STYLE: C.Css = ((_coconut_op_U3c_U3e)(  #62 (line in Coconut source)
    C.body(  #63 (line in Coconut source)
        C.sym2(C.margin, C.em(2), C.auto),  #64 (line in Coconut source)
        C.maxWidth(C.em(38)),  #65 (line in Coconut source)
        C.fontFamily(["Georgia",], [C.serif,]),  #66 (line in Coconut source)
        C.lineHeight(C.unitless(1.5))),  #67 (line in Coconut source)
    (C.star & ".about")(C.color("#666"), C.fontSize(C.em(0.9)))))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


# What they're made from:

ESSAYS = fromGlob("*.md")  #75 (line in Coconut source)

FEED = FeedConfiguration(  #77 (line in Coconut source)
    feedTitle="Essays",  #78 (line in Coconut source)
    feedDescription="New essays",  #79 (line in Coconut source)
    feedAuthorName="The author",  #80 (line in Coconut source)
    feedAuthorEmail="",  #81 (line in Coconut source)
    feedRoot="https://example.org")  #82 (line in Coconut source)

essay: Context[str] = (_coconut_op_U3c_U3e)(dateField("date", "%B %-e, %Y"), defaultContext)  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def page(context: Context[str], item: Item[str]) -> Compiler[Item[str]]:  #88 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(applyTemplate(PAGE, context, item), relativizeUrls)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(page)  #88 (line in Coconut source)


@do  #93 (line in Coconut source)
async def listed(  #94 (line in Coconut source)
    title: str,  #95 (line in Coconut source)
    pattern: Pattern,  #96 (line in Coconut source)
    more: Context[str]  #97 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #98 (line in Coconut source)
    """A page with a list of essays, the newest first."""  #99 (line in Coconut source)
    essays = await ((_coconut_op_U3e_U3e_U3e_U3d)(loadAllSnapshots(pattern, "essay", str), recentFirst))  #100 (line in Coconut source)
    context = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #101 (line in Coconut source)
        constField("title", title), more), listField("essays", essay, pure(essays))))  #102 (line in Coconut source)
    item = await ((_coconut_op_U3e_U3e_U3e_U3d)(makeItem(""), _coconut_partial(applyTemplate, LIST, context)))  #104 (line in Coconut source)
    return page((_coconut_op_U3c_U3e)(context, defaultContext), item)  #105 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(listed)  #93 (line in Coconut source)


@do  #108 (line in Coconut source)
async def feed() -> Compiler[Item[str]]:  #109 (line in Coconut source)
    essays = await ((_coconut_op_U3e_U3e_U3e_U3d)(loadAllSnapshots(ESSAYS, "essay", str), recentFirst))  #110 (line in Coconut source)
    # (all of an essay, if it has no part that ends with <!--more-->)
    description = (_coconut_op_U3c_U3e)(teaserField("description", "essay"), bodyField("description"))  #112 (line in Coconut source)
    return renderAtom(FEED, (_coconut_op_U3c_U3e)(description, essay), essays[:10])  #113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed)  #108 (line in Coconut source)


@do  #116 (line in Coconut source)
async def site() -> Rules[Unit]:  #117 (line in Coconut source)
    tags = await buildTags(ESSAYS, lambda tag: f"topics/{toUrlName(tag)}.html")  #118 (line in Coconut source)
    tagged = (_coconut_op_U3c_U3e)(tagsField("topics", tags), essay)  #119 (line in Coconut source)
    await match_(ESSAYS, route(setExtension("html")), compile_((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e_U3d)((_coconut_op_U3e_U3e_U3e_U3d)(  #120 (line in Coconut source)
        markdownCompiler,  #121 (line in Coconut source)
        _coconut_partial(saveSnapshot, "essay")),  #122 (line in Coconut source)
        _coconut_partial(applyTemplate, ESSAY, tagged)),  #123 (line in Coconut source)
        _coconut_partial(page, tagged))))  #124 (line in Coconut source)
    await tagsRules(tags, lambda tag, pattern: allOf(  #126 (line in Coconut source)
        route(idRoute), compile_(listed(f"Essays about {tag}", pattern, mempty))))  #127 (line in Coconut source)
    await create("index.html", route(idRoute), compile_(  #129 (line in Coconut source)
        listed("Essays", ESSAYS, field("topics", lambda _: renderTagList(tags)))))  #130 (line in Coconut source)
    await create("feed.xml", route(idRoute), compile_(feed()))  #132 (line in Coconut source)
    return create("style.css", route(idRoute), compile_(makeItem(C.render(STYLE))))  #133 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(site)  #116 (line in Coconut source)


def toUrlName(tag: str) -> str:  #136 (line in Coconut source)
    return "-".join(tag.lower().split())  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUrlName)  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def configuration(folder: str) -> Configuration:  #139 (line in Coconut source)
    return _coconut_tail_call_of(defaultConfiguration._replace)(  #139 (line in Coconut source)
        providerDirectory=folder,  #140 (line in Coconut source)
        destinationDirectory=os.path.join(folder, "_site"),  #141 (line in Coconut source)
        storeDirectory=os.path.join(folder, "_cache"),  #142 (line in Coconut source)
        tmpDirectory=os.path.join(folder, "_cache", "tmp"))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(configuration)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _coconut_lambda_0(args):  #149 (line in Coconut source)
    if args and os.path.isdir(args[0]):  #149 (line in Coconut source)
        return _coconut_tail_call_of(withArgs)(args[1:], hakyllWith(configuration(args[0]), site()))  #148 (line in Coconut source)
    return _coconut_tail_call_of(hPutStrLn)(stderr, "usage: essays FOLDER (build|watch|check|clean|...)")  #150 (line in Coconut source)

main: IO[T.Any] = (_coconut_op_U3e_U3e_U3e_U3d)(getArgs, _coconut_lambda_0)  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)

if __name__ == "__main__":  #153 (line in Coconut source)
    unsafePerformIO(main)  #154 (line in Coconut source)
