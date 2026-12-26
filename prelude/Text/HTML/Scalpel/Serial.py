#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3247032

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Text/HTML/Scalpel/Serial.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.Scalpel.Serial (from the scalpel-core package): scraping siblings in the order that
they're in, when what one of them is depends on those around it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Monad.Extra import firstJustM  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #11 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import ScraperT  #12 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import _run  #12 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import _scraped  #12 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Scrape import _scraper  #12 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import TagSpec  #13 (line in Coconut source)


class Siblings(_coconut.NamedTuple("Siblings", [("specs", '_coconut.typing.Sequence[TagSpec]'), ("i", 'int')])):  #16 (line in Coconut source)
    """
    type SpecZipper str = PointedList (Maybe (TagSpec str))
    -- the nodes, and which one a serial scraper is at. That can also be just
    --  before the first or just after the last
    """  #21 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('specs', 'i')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        specs: _coconut.typing.Sequence[TagSpec]  #16 (line in Coconut source)
        i: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (specs, i,) = _coconut.data_field_getters(2)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    @_coconut_tco  #22 (line in Coconut source)
    def at(self, i: int) -> Siblings:  #22 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(i=i)  #22 (line in Coconut source)


    def has(self, i: int) -> bool:  #24 (line in Coconut source)
        return 0 <= i < len(self.specs)  #24 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('specs', 'i'))  #24 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    SerialScraperT = _coconut.TypeAliasType("SerialScraperT", 'ScraperT[Siblings, _coconut_typevar_M_0, _coconut_typevar_A_0]', type_params=(_coconut_typevar_M_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    SerialScraperT = _coconut_type_alias('SerialScraperT', 'ScraperT[Siblings, _coconut_typevar_M_0, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_M_0, _coconut_typevar_A_0,))  #27 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    SerialScraper = _coconut.TypeAliasType("SerialScraper", 'ScraperT[Siblings, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    SerialScraper = _coconut_type_alias('SerialScraper', 'ScraperT[Siblings, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #28 (line in Coconut source)



_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def inSerial(scraper: ScraperT[Siblings, _coconut_typevar_M_1, _coconut_typevar_A_2]) -> ScraperT[TagSpec, _coconut_typevar_M_1, _coconut_typevar_A_2]:  #31 (line in Coconut source)
    """
    inSerial :: (StringLike str, Monad m) => SerialScraperT str m a -> ScraperT str m a
    -- runs a serial scraper on what's directly inside of the tag that chroot
    --  chose, or on the outermost nodes of a page, starting before the first
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(_scraper)(  #37 (line in Coconut source)
        lambda spec: (fmap)(_coconut_lambda_partial(fmap,  #38 (line in Coconut source)
            lambda a: (a,  #39 (line in Coconut source)
        spec)), _scraped(scraper, _siblings(  #38 (line in Coconut source)
            spec))  #39 (line in Coconut source)
        ) if spec.forest else pure(nothing))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inSerial)  #31 (line in Coconut source)


def _siblings(spec: TagSpec) -> Siblings:  #44 (line in Coconut source)
    _coconut_where_nodes_0 = spec.forest[0].inside if spec.inChroot else spec.forest  #46 (line in Coconut source)


    return Siblings([spec._replace(forest=(node,)) for node in _coconut_where_nodes_0], -1)  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_siblings)  #44 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def _step(by: int, scraper: ScraperT[TagSpec, _coconut_typevar_M_2, _coconut_typevar_A_3]) -> ScraperT[Siblings, _coconut_typevar_M_2, _coconut_typevar_A_3]:  #49 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_lambda_0 = (lambda here: (_at(here.at(here.i + by), scraper)))  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        def _coconut_lambda_0(here):  #50 (line in Coconut source)
            return _coconut_tail_call_of(_at)(here.at(here.i + by), scraper)  #50 (line in Coconut source)

    return _coconut_tail_call_of(_scraper)(((lambda here: (_at(here.at(here.i + by), scraper))) if TYPE_CHECKING else _coconut_lambda_0))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #49 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _at(here: Siblings, scraper: T.Any) -> T.Any:  #53 (line in Coconut source)
    """Runs a scraper at one of the siblings, if there is one."""  #54 (line in Coconut source)
    if here.has(here.i):  #57 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(fmap, lambda a: (a, here)), _scraped(scraper, here.specs[here.i]))  #56 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #53 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def stepNext(scraper: ScraperT[TagSpec, _coconut_typevar_M_3, _coconut_typevar_A_4]) -> ScraperT[Siblings, _coconut_typevar_M_3, _coconut_typevar_A_4]:  #62 (line in Coconut source)
    """
    stepNext :: (StringLike str, Monad m) => ScraperT str m a -> SerialScraperT str m a
    -- goes to the next node, and runs a scraper there
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(_step)(1, scraper)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepNext)  #62 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def stepBack(scraper: ScraperT[TagSpec, _coconut_typevar_M_4, _coconut_typevar_A_5]) -> ScraperT[Siblings, _coconut_typevar_M_4, _coconut_typevar_A_5]:  #70 (line in Coconut source)
    """
    stepBack :: (StringLike str, Monad m) => ScraperT str m a -> SerialScraperT str m a
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(_step)(-1, scraper)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepBack)  #70 (line in Coconut source)


_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def _seek(by: int, scraper: ScraperT[TagSpec, _coconut_typevar_M_5, _coconut_typevar_A_6]) -> ScraperT[Siblings, _coconut_typevar_M_5, _coconut_typevar_A_6]:  #77 (line in Coconut source)
    return _coconut_tail_call_of(_scraper)(_coconut_complex_partial(_sought, {0: by, 2: scraper}, 3, ()))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seek)  #77 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _sought(by: int, here: Siblings, scraper: T.Any) -> T.Any:  #81 (line in Coconut source)
    """Runs a scraper at each of the siblings on one side of here until it doesn't fail."""  #82 (line in Coconut source)
    _coconut_where_others_0 = (  #84 (line in Coconut source)
        range(here.i + 1, len(here.specs)) if by > 0 else range(here.i - 1, -1, -1))  #85 (line in Coconut source)


    return _coconut_tail_call_of(firstJustM)(lambda i: _at(here.at(i), scraper), _coconut_where_others_0)  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sought)  #81 (line in Coconut source)


_coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def seekNext(scraper: ScraperT[TagSpec, _coconut_typevar_M_6, _coconut_typevar_A_7]) -> ScraperT[Siblings, _coconut_typevar_M_6, _coconut_typevar_A_7]:  #89 (line in Coconut source)
    """
    seekNext :: (StringLike str, Monad m) => ScraperT str m a -> SerialScraperT str m a
    -- goes forward to the next node that a scraper doesn't fail for
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_seek)(1, scraper)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seekNext)  #89 (line in Coconut source)


_coconut_typevar_M_7 = _coconut.typing.TypeVar("_coconut_typevar_M_7", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def seekBack(scraper: ScraperT[TagSpec, _coconut_typevar_M_7, _coconut_typevar_A_8]) -> ScraperT[Siblings, _coconut_typevar_M_7, _coconut_typevar_A_8]:  #97 (line in Coconut source)
    """
    seekBack :: (StringLike str, Monad m) => ScraperT str m a -> SerialScraperT str m a
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_seek)(-1, scraper)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seekBack)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _until(by: int, stop: T.Any, scraper: T.Any) -> ScraperT[Siblings, T.Any, T.Any]:  #104 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        _coconut_lambda_1 = (lambda here: ((bind)(_sought(by, here, stop),  #106 (line in Coconut source)
                (lambda found: _between(by, here, found, scraper)))))  #107 (line in Coconut source)
    else:  #105 (line in Coconut source)
        @_coconut_tco  #105 (line in Coconut source)
        def _coconut_lambda_1(here):  #106 (line in Coconut source)
            return _coconut_tail_call_of((bind))(_sought(by, here, stop),  #106 (line in Coconut source)
                    (lambda found: _between(by, here, found, scraper)))  #107 (line in Coconut source)

    return _coconut_tail_call_of(_scraper)(  #105 (line in Coconut source)
        ((lambda here: ((bind)(_sought(by, here, stop),  #106 (line in Coconut source)
            (lambda found: _between(by, here, found, scraper))))) if TYPE_CHECKING else _coconut_lambda_1))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _between(by: int, here: Siblings, found: T.Any, scraper: T.Any) -> T.Any:  #112 (line in Coconut source)
    """Runs a scraper on the siblings between here and the one that was found, and goes to the last of those."""  #113 (line in Coconut source)
    _coconut_where_end_0 = (  #115 (line in Coconut source)
        found.x[1].i  #116 (line in Coconut source)
        if (isinstance)(found, Just)  #117 (line in Coconut source)
        else len(here.specs)  #118 (line in Coconut source)
        if by > 0  #119 (line in Coconut source)
        else -1)  #120 (line in Coconut source)
    _coconut_where_inner_0 = Siblings(here.specs[here.i + 1:_coconut_where_end_0], -1) if by > 0 else (  #122 (line in Coconut source)
        Siblings(here.specs[_coconut_where_end_0 + 1:here.i], here.i - _coconut_where_end_0 - 1))  #123 (line in Coconut source)


    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((a, here.at(_coconut_where_end_0 - by))) for [a, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
    else:  #114 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #114 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #114 (line in Coconut source)
                a = _coconut_sentinel  #114 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, _))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #114 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, _))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #114 (line in Coconut source)
            if _coconut_match_kwargs:  #114 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, _))', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)
            a = _coconut_match_set_name_a  #114 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #114 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)
            return (a, here.at(_coconut_where_end_0 - by))  #114 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(fmap, ((lambda _coconut_lambda_arg_0: ([((a, here.at(_coconut_where_end_0 - by))) for [a, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), _run(scraper, _coconut_where_inner_0))  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #112 (line in Coconut source)


_coconut_typevar_M_8 = _coconut.typing.TypeVar("_coconut_typevar_M_8", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def untilNext(  #127 (line in Coconut source)
    stop: ScraperT[TagSpec, _coconut_typevar_M_8, T.Any],  #128 (line in Coconut source)
    scraper: ScraperT[Siblings, _coconut_typevar_M_8, _coconut_typevar_A_9]  #129 (line in Coconut source)
    ) -> ScraperT[Siblings, _coconut_typevar_M_8, _coconut_typevar_A_9]:  #130 (line in Coconut source)
    """
    untilNext :: (StringLike str, Monad m) => ScraperT str m a -> SerialScraperT str m b -> SerialScraperT str m b
    -- runs a serial scraper on only the nodes up to the next one that stop
    --  doesn't fail for, or all of the rest if there's none
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_until)(1, stop, scraper)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilNext)  #127 (line in Coconut source)


_coconut_typevar_M_9 = _coconut.typing.TypeVar("_coconut_typevar_M_9", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def untilBack(  #139 (line in Coconut source)
    stop: ScraperT[TagSpec, _coconut_typevar_M_9, T.Any],  #140 (line in Coconut source)
    scraper: ScraperT[Siblings, _coconut_typevar_M_9, _coconut_typevar_A_10]  #141 (line in Coconut source)
    ) -> ScraperT[Siblings, _coconut_typevar_M_9, _coconut_typevar_A_10]:  #142 (line in Coconut source)
    """
    untilBack :: (StringLike str, Monad m) => ScraperT str m a -> SerialScraperT str m b -> SerialScraperT str m b
    -- which starts after the last of those nodes, to go backwards
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(_until)(-1, stop, scraper)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilBack)  #139 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "Siblings",  #151 (line in Coconut source)
    "inSerial",  #152 (line in Coconut source)
    "stepNext",  #153 (line in Coconut source)
    "stepBack",  #154 (line in Coconut source)
    "seekNext",  #155 (line in Coconut source)
    "seekBack",  #156 (line in Coconut source)
    "untilNext",  #157 (line in Coconut source)
    "untilBack",  #158 (line in Coconut source)
    "SerialScraperT",  #159 (line in Coconut source)
    "SerialScraper"]  #160 (line in Coconut source)
