#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2274a4af

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hakyll/Web/Paginate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Paginate (the hakyll package): lists of items on several pages.

    pages = await buildPaginateWith(
        paginateEvery$(10) ..> pure, "posts/*", page => f"blog/{page}.html"
    )
    await paginateRules(pages, (page, pattern) => allOf(...))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Monad import mapM  #16 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import getRoute  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import makeItem  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import noResult  #17 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #18 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #18 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import contentDependency  #19 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import Dependency  #19 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import PatternDependency  #19 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #24 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #24 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import AnyPattern  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import asPattern  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import fromList  #25 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import Pattern  #25 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #31 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import getMatches  #32 (line in Coconut source)
from prelude.Hakyll.Core.Rules import allOf  #33 (line in Coconut source)
from prelude.Hakyll.Core.Rules import create  #33 (line in Coconut source)
from prelude.Hakyll.Core.Rules import Rules  #33 (line in Coconut source)
from prelude.Hakyll.Core.Rules import rulesExtraDependencies  #33 (line in Coconut source)
from prelude.Hakyll.Web.Html import toUrl  #34 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import boolField  #35 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import constField  #35 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import Context  #35 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import ContextField  #35 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import field  #35 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import ListField  #35 (line in Coconut source)

#: type PageNumber = Int
#: -- from 1
if TYPE_CHECKING:  #46 (line in Coconut source)
    PageNumber = _coconut.TypeAliasType("PageNumber", 'int')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    PageNumber = _coconut_type_alias('PageNumber', 'int', _coconut.globals())  #46 (line in Coconut source)


#: A page, and its item
if TYPE_CHECKING:  #49 (line in Coconut source)
    _Page = _coconut.TypeAliasType("_Page", '(_coconut.typing.Tuple[int, Identifier])')  # type: _coconut.typing.TypeAlias  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _Page = _coconut_type_alias('_Page', '(_coconut.typing.Tuple[int, Identifier])', _coconut.globals())  #49 (line in Coconut source)



class Paginate(_coconut.NamedTuple("Paginate", [("paginateMap", 'T.Mapping[PageNumber, _coconut.typing.Sequence[Identifier]]'), ("paginateMakeId", '_coconut.typing.Callable[[PageNumber], Identifier]'), ("paginateDependency", 'Dependency')])):  #52 (line in Coconut source)
    """
    data Paginate = Paginate {
        paginateMap :: Map PageNumber [Identifier],
        paginateMakeId :: PageNumber -> Identifier,
        paginateDependency :: Dependency
    }
    """  #63 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('paginateMap', 'paginateMakeId', 'paginateDependency')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        paginateMap: T.Mapping[PageNumber, _coconut.typing.Sequence[Identifier]]  #52 (line in Coconut source)
        paginateMakeId: _coconut.typing.Callable[[PageNumber], Identifier]  #52 (line in Coconut source)
        paginateDependency: Dependency  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paginateMap, paginateMakeId, paginateDependency,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paginateMap', 'paginateMakeId', 'paginateDependency'))  #52 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #66 (line in Coconut source)

def paginateEvery(size: int, xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> T.List[_coconut.typing.Sequence[_coconut_typevar_A_0]]:  #66 (line in Coconut source)
    """
    paginateEvery :: Int -> [a] -> [[a]]
    -- so many on each
    """  #70 (line in Coconut source)
    return [xs[i:i + size] for i in range(0, len(xs), size)]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paginateEvery)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def buildPaginateWith(  #74 (line in Coconut source)
    grouper: _coconut.typing.Callable[[_coconut.typing.Sequence[Identifier]], T.Any],  #75 (line in Coconut source)
    pattern: AnyPattern,  #76 (line in Coconut source)
    page: _coconut.typing.Callable[[PageNumber], _coconut.typing.Union[Identifier, str]]  #77 (line in Coconut source)
    ) -> T.Any:  #78 (line in Coconut source)
    """
    buildPaginateWith :: MonadMetadata m => ([Identifier] -> m [[Identifier]]) -> Pattern -> (PageNumber -> Identifier) -> m Paginate
    -- where sortRecentFirst can be the first part of the function that says
    --  what goes on each page
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(getMatches(pattern).__bind__)(lambda names: fmap(  #84 (line in Coconut source)
        lambda groups: Paginate(  #85 (line in Coconut source)
            frozendict(enumerate(groups, 1)),  #86 (line in Coconut source)
            _coconut_base_compose(page, (asIdentifier, 0, False)),  #87 (line in Coconut source)
            contentDependency(PatternDependency(asPattern(pattern), frozenset(names)))),  #88 (line in Coconut source)
        grouper(names)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildPaginateWith)  #74 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def paginateRules(  #94 (line in Coconut source)
    pages: Paginate,  #95 (line in Coconut source)
    rules: _coconut.typing.Callable[[PageNumber, Pattern], Rules[T.Any]]  #96 (line in Coconut source)
    ) -> Rules[Unit]:  #97 (line in Coconut source)
    """
    paginateRules :: Paginate -> (PageNumber -> Pattern -> Rules ()) -> Rules ()
    -- the rules for each page, given a pattern for its items
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(allOf)(*(  #102 (line in Coconut source)
        rulesExtraDependencies(  #103 (line in Coconut source)
            [pages.paginateDependency,],  #104 (line in Coconut source)
            create(pages.paginateMakeId(page), rules(page, fromList(names))))  #105 (line in Coconut source)
        for page, names in sorted(pages.paginateMap.items())))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paginateRules)  #94 (line in Coconut source)


def paginateContext(pages: Paginate, current: PageNumber) -> Context[T.Any]:  #111 (line in Coconut source)
    """
    paginateContext :: Paginate -> PageNumber -> Context a
    -- firstPageNum, firstPageUrl, previousPageNum, previousPageUrl,
    --  nextPageNum, nextPageUrl, lastPageNum, lastPageUrl, currentPageNum,
    --  currentPageUrl, numPages, and allPages, a list with isCurrent, num, and
    --  url in it. There's no first page on the first one, and so on
    """  #118 (line in Coconut source)
    _coconut_where_last_0 = len(pages.paginateMap)  #131 (line in Coconut source)


    return reduce(lambda x, y: x.__mappend__(y), [  #119 (line in Coconut source)
        *_page_fields("firstPage", lambda _: _other(pages, current, 1)),  #120 (line in Coconut source)
        *_page_fields("previousPage", lambda _: _other(pages, current, current - 1)),  #121 (line in Coconut source)
        *_page_fields("nextPage", lambda _: _other(pages, current, current + 1)),  #122 (line in Coconut source)
        *_page_fields("lastPage", lambda _: _other(pages, current, _coconut_where_last_0)),  #123 (line in Coconut source)
        *_page_fields("currentPage", _coconut_partial(_this, current)),  #124 (line in Coconut source)
        constField("numPages", str(_coconut_where_last_0)),  #125 (line in Coconut source)
        Context(lambda key, _, item: (  #126 (line in Coconut source)
            _all_pages(pages, current, item) if key == "allPages"  #127 (line in Coconut source)
            else noResult("Tried field allPages")))])  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(paginateContext)  #111 (line in Coconut source)


def _page_fields(name: str, page: _coconut.typing.Callable[[Item[T.Any]], Compiler[_Page]]) -> _coconut.typing.Sequence[Context[T.Any]]:  #134 (line in Coconut source)
    return [field(name + "Num", lambda item: page(item).__fmap__(_coconut_base_compose((_coconut.operator.itemgetter((0))), (str, 0, False)))),  #135 (line in Coconut source)
        field(name + "Url", lambda item: page(item).__bind__(_url))]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_page_fields)  #134 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _this(current: PageNumber, item: Item[T.Any]) -> Compiler[_Page]:  #140 (line in Coconut source)
    return _coconut_tail_call_of(Compiler.__pure__)((current, item.itemIdentifier))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_this)  #140 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _other(pages: Paginate, current: PageNumber, page: PageNumber) -> Compiler[_Page]:  #144 (line in Coconut source)
    if page == current:  #145 (line in Coconut source)
        return _coconut_tail_call_of(Compiler.__fail__)(f"This is the current page: {page}")  #145 (line in Coconut source)
    if 1 <= page <= len(pages.paginateMap):  #147 (line in Coconut source)
        return _coconut_tail_call_of(Compiler.__pure__)((page, pages.paginateMakeId(page)))  #146 (line in Coconut source)
    return _coconut_tail_call_of(Compiler.__fail__)(f"No such page: {page}")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_other)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _url(page: _Page) -> Compiler[str]:  #152 (line in Coconut source)
    return _coconut_tail_call_of(getRoute(page[1]).__bind__)(_coconut_partial(maybe,  #152 (line in Coconut source)
        Compiler.__fail__(f"No URL for page: {show(page[0])}"), _coconut_base_compose(toUrl, (Compiler.__pure__, 0, False))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_url)  #152 (line in Coconut source)


@do  #157 (line in Coconut source)
async def _all_pages(  #158 (line in Coconut source)
    pages: Paginate,  #159 (line in Coconut source)
    current: PageNumber,  #160 (line in Coconut source)
    item: Item[T.Any]  #161 (line in Coconut source)
    ) -> Compiler[ContextField]:  #162 (line in Coconut source)
    every = await asCompiler(mapM(  #163 (line in Coconut source)
        lambda page: _this(current, item) if page == current else _other(  #164 (line in Coconut source)
            pages, current, page),  #165 (line in Coconut source)
        range(1, len(pages.paginateMap) + 1)))  #167 (line in Coconut source)
    items = await asCompiler(mapM(makeItem, every))  #169 (line in Coconut source)
    page_of: _coconut.typing.Callable[[Item[_Page]], _Page] = ((lambda _coconut_obj: _coconut_obj.itemBody) if TYPE_CHECKING else _coconut.operator.attrgetter("itemBody"))  #170 (line in Coconut source)
    return pure(ListField(  #171 (line in Coconut source)
        boolField("isCurrent", _coconut_base_compose(page_of, ((lambda page: page[0] == current), 0, False)))  #172 (line in Coconut source)
        .__mappend__(field("num", _coconut_base_compose(page_of, ((lambda page: Compiler.__pure__(str(page[0]))), 0, False))))  #173 (line in Coconut source)
        .__mappend__(field("url", _coconut_base_compose(page_of, (_url, 0, False)))),  #174 (line in Coconut source)
        items))  #175 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_pages)  #157 (line in Coconut source)


__all__ = [  #179 (line in Coconut source)
    "PageNumber",  #180 (line in Coconut source)
    "Paginate",  #181 (line in Coconut source)
    "paginateEvery",  #182 (line in Coconut source)
    "buildPaginateWith",  #183 (line in Coconut source)
    "paginateRules",  #184 (line in Coconut source)
    "paginateContext"]  #185 (line in Coconut source)
