#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4599c7e4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/HTML/Scalpel/Scrape.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.Scalpel.Scrape (from the scalpel-core package): scrapers, which get values out of a
page, or fail to.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #11 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #12 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #12 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #13 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #13 (line in Coconut source)
from prelude.Control.Monad import forM  #14 (line in Coconut source)
from prelude.Control.Monad.Extra import firstJustM  #15 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import Selector  #16 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import TagSpec  #16 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import select  #16 (line in Coconut source)
from prelude.Text.HTML.Scalpel.Select import tagsToSpec  #16 (line in Coconut source)
from prelude.Text.HTML.TagSoup import canonicalizeTags  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import parseTags  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup import renderTags  #17 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #18 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #18 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagText  #18 (line in Coconut source)
from prelude.Text.StringLike import toString  #19 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_ScraperT(_coconut.typing.Tuple['StateT[_coconut_typevar_S_0, T.Any, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('inner',)  #22 (line in Coconut source)
        def __new__(cls, inner: 'StateT[_coconut_typevar_S_0, T.Any, _coconut_typevar_A_0]') -> 'ScraperT[_coconut_typevar_S_0, _coconut.typing.Any, _coconut_typevar_A_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def inner(self) -> 'StateT[_coconut_typevar_S_0, T.Any, _coconut_typevar_A_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_ScraperT(_coconut.NamedTuple("ScraperT", [("inner", 'StateT[_coconut_typevar_S_0, T.Any, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class ScraperT(_coconut_data_fields_ScraperT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    newtype ScraperT str m a = MkScraper (ReaderT (TagSpec str) (MaybeT m) a)
    newtype SerialScraperT str m a = MkSerialScraper (StateT (SpecZipper str) (MaybeT m) a)
    -- something that looks at an S, and gives an A or fails. ScraperT here is
    --  both of Haskell's: its S is a TagSpec for a scraper, and a Siblings
    --  for a serial one.
    """  #29 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('inner',)  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        inner: StateT[_coconut_typevar_S_0, T.Any, _coconut_typevar_A_0]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)

    @staticmethod  #30 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ScraperT[T.Any, T.Any, _coconut_typevar_B_0]:  #31 (line in Coconut source)
        return ScraperT(StateT.__pure__(x))  #31 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ScraperT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #33 (line in Coconut source)
        return ScraperT(  #33 (line in Coconut source)
            self.inner.__fmap__(func))  #34 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ScraperT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ScraperT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #37 (line in Coconut source)
        return ScraperT(self.inner.__bind__(_coconut_base_compose(func, (asScraperT, 0, False), (((lambda _coconut_obj: _coconut_obj.inner) if TYPE_CHECKING else _coconut.operator.attrgetter("inner")), 0, False))))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __fail__(msg: str) -> ScraperT:  #41 (line in Coconut source)
        return _coconut_tail_call_of(_scraper)(lambda _: pure(nothing))  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __empty__() -> ScraperT:  #44 (line in Coconut source)
        return _coconut_tail_call_of(_scraper)(lambda _: pure(nothing))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __alt__(self,  #46 (line in Coconut source)
            other: ScraperT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> ScraperT[_coconut_typevar_S_0, _coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(_scraper)(  #46 (line in Coconut source)
            lambda s: (bind)(_run(self, s),  #47 (line in Coconut source)
                (lambda found: pure(found) if (isinstance)(found, Just) else _run(other, s))))  #48 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __lift__(m: T.Any) -> ScraperT:  #53 (line in Coconut source)
        return _coconut_tail_call_of(_scraper)(lambda s: (fmap)(lambda a: Just((a, s)), m))  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ScraperT:  #56 (line in Coconut source)
        return _coconut_tail_call_of(ScraperT.__lift__)(liftIO(io))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __controlT__(func: T.Any) -> ScraperT:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_scraper)(lambda s: func(_coconut_complex_partial(_run, {1: s}, 2, ())))  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __resultT__(state: Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Maybe[T.Any]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), state)  #62 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return "<ScraperT>"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #64 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    Scraper = _coconut.TypeAliasType("Scraper", 'ScraperT[TagSpec, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    Scraper = _coconut_type_alias('Scraper', 'ScraperT[TagSpec, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #67 (line in Coconut source)



def _scraper(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ScraperT[T.Any, T.Any, T.Any]:  #70 (line in Coconut source)
    """From a function of an s that gives an m (Maybe (a, s))."""  #71 (line in Coconut source)
    return ScraperT(StateT(_coconut_base_compose(func, (MaybeT, 0, False))))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scraper)  #70 (line in Coconut source)


_null: ScraperT = _scraper(lambda s: pure(Just((None, s))))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def asScraperT(m: T.Any) -> ScraperT:  #78 (line in Coconut source)
    """
    asScraperT :: ScraperT str m a -> ScraperT str m a
    -- resolves placeholders like pure(x) and lift(m) to ScraperT
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _null)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asScraperT)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _run(scraper: T.Any, s: T.Any) -> T.Any:  #86 (line in Coconut source)
    return _coconut_tail_call_of(runMaybeT)(  #86 (line in Coconut source)
        runStateT(asScraperT(scraper).inner, s))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #86 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _scraped(scraper: T.Any, s: T.Any) -> T.Any:  #91 (line in Coconut source)
    """Just what's scraped, in the inner monad, if it is."""  #92 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fmap, _coconut.operator.itemgetter((0))), _run(scraper, s))  #93 (line in Coconut source)


# Executing scrapers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scraped)  #91 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def scrapeT(scraper: ScraperT[TagSpec, _coconut_typevar_M_1, _coconut_typevar_A_2], tags: _coconut.typing.Iterable[Tag[str]]) -> T.Any:  #99 (line in Coconut source)
    """
    scrapeT :: StringLike str => ScraperT str m a -> [Tag str] -> m (Maybe a)
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(_scraped)(scraper, tagsToSpec(canonicalizeTags(tags)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrapeT)  #99 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def scrape(scraper: ScraperT[TagSpec, T.Any, _coconut_typevar_A_3], tags: _coconut.typing.Iterable[Tag[str]]) -> Maybe[_coconut_typevar_A_3]:  #106 (line in Coconut source)
    """
    scrape :: StringLike str => Scraper str a -> [Tag str] -> Maybe a
    -- what a scraper gets out of a page, from its tags
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(scrapeT(scraper, tags))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrape)  #106 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def scrapeStringLikeT(  #114 (line in Coconut source)
    html: _coconut.typing.Union[str, bytes],  #115 (line in Coconut source)
    scraper: ScraperT[TagSpec, _coconut_typevar_M_2, _coconut_typevar_A_4]  #116 (line in Coconut source)
    ) -> T.Any:  #117 (line in Coconut source)
    """
    scrapeStringLikeT :: (StringLike str, Monad m) => str -> ScraperT str m a -> m (Maybe a)
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(scrapeT)(scraper, parseTags(toString(html)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrapeStringLikeT)  #114 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def scrapeStringLike(  #124 (line in Coconut source)
    html: _coconut.typing.Union[str, bytes],  #125 (line in Coconut source)
    scraper: ScraperT[TagSpec, T.Any, _coconut_typevar_A_5]  #126 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_A_5]:  #127 (line in Coconut source)
    """
    scrapeStringLike :: StringLike str => str -> Scraper str a -> Maybe a
    -- of a page, which is UTF-8 if it's bytes
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(scrape)(scraper, parseTags(toString(html)))  #132 (line in Coconut source)


# Primitives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrapeStringLike)  #124 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def _selected(  #138 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[TagSpec]], Maybe[_coconut_typevar_A_6]],  #139 (line in Coconut source)
    selector: _coconut.typing.Union[Selector, str]  #140 (line in Coconut source)
    ) -> ScraperT[TagSpec, T.Any, _coconut_typevar_A_6]:  #141 (line in Coconut source)
    return _coconut_tail_call_of(_scraper)(lambda spec: pure(fmap(lambda a: (a, spec), func(select(selector, spec)))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selected)  #138 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def _first(  #145 (line in Coconut source)
    func: _coconut.typing.Callable[[TagSpec], _coconut_typevar_A_7],  #146 (line in Coconut source)
    selector: _coconut.typing.Union[Selector, str]  #147 (line in Coconut source)
    ) -> ScraperT[TagSpec, T.Any, _coconut_typevar_A_7]:  #148 (line in Coconut source)
    return _coconut_tail_call_of(_selected)(lambda specs: Just(func(specs[0])) if specs else Nothing(), selector)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #145 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def _every(  #152 (line in Coconut source)
    func: _coconut.typing.Callable[[TagSpec], _coconut_typevar_A_8],  #153 (line in Coconut source)
    selector: _coconut.typing.Union[Selector, str]  #154 (line in Coconut source)
    ) -> ScraperT[TagSpec, T.Any, T.List[_coconut_typevar_A_8]]:  #155 (line in Coconut source)
    return _coconut_tail_call_of(_selected)(lambda specs: Just(list(map(func, specs))), selector)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every)  #152 (line in Coconut source)


def _tags_of(spec: TagSpec) -> _coconut.typing.Sequence[Tag[str]]:  #159 (line in Coconut source)
    return spec.tags[  #159 (line in Coconut source)
        spec.forest[0].start:spec.forest[0].end + 1]  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tags_of)  #159 (line in Coconut source)


def _text_of(spec: TagSpec) -> str:  #164 (line in Coconut source)
    return "".join(  #164 (line in Coconut source)
        [tag.text for tag in _tags_of(spec) if (isinstance)(tag, TagText)])  #165 (line in Coconut source)


# (each on its own, so that <br></br> isn't shortened, as in Haskell)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #164 (line in Coconut source)


def _html_of(tags: _coconut.typing.Sequence[Tag[str]]) -> str:  #170 (line in Coconut source)
    return "".join([renderTags([tag,]) for tag in tags])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_of)  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def text(selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, str]:  #173 (line in Coconut source)
    """
    text :: (StringLike str, Monad m) => Selector -> ScraperT str m str
    -- the text of the first match, without its tags
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_first)(_text_of, selector)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def texts(selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, T.List[str]]:  #181 (line in Coconut source)
    """
    texts :: (StringLike str, Monad m) => Selector -> ScraperT str m [str]
    -- of every match, including those that are inside of each other
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_every)(_text_of, selector)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(texts)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def html(selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, str]:  #189 (line in Coconut source)
    """
    html :: (StringLike str, Monad m) => Selector -> ScraperT str m str
    -- the first match, as HTML
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_first)(_coconut_base_compose(_tags_of, (_html_of, 0, False)), selector)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(html)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def htmls(selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, T.List[str]]:  #197 (line in Coconut source)
    """
    htmls :: (StringLike str, Monad m) => Selector -> ScraperT str m [str]
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_every)(_coconut_base_compose(_tags_of, (_html_of, 0, False)), selector)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmls)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def innerHTML(selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, str]:  #204 (line in Coconut source)
    """
    innerHTML :: (StringLike str, Monad m) => Selector -> ScraperT str m str
    -- without the tags of the match itself
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_first)(_coconut_base_compose(_tags_of, (_coconut.operator.itemgetter((_coconut.slice(1, -1))), 0, False), (_html_of, 0, False)), selector)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerHTML)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def innerHTMLs(selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, T.List[str]]:  #212 (line in Coconut source)
    """
    innerHTMLs :: (StringLike str, Monad m) => Selector -> ScraperT str m [str]
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_every)(_coconut_base_compose(_tags_of, (_coconut.operator.itemgetter((_coconut.slice(1, -1))), 0, False), (_html_of, 0, False)), selector)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerHTMLs)  #212 (line in Coconut source)


def _values(name: str, specs: _coconut.typing.Sequence[TagSpec]) -> T.List[str]:  #219 (line in Coconut source)
    _coconut_where_tags_0 = [spec.tags[spec.forest[0].start] for spec in specs]  #225 (line in Coconut source)


    return [  #220 (line in Coconut source)
        dict(reversed(tag.attributes)).get(name, "")  #221 (line in Coconut source)
        for tag in _coconut_where_tags_0 if  #222 (line in Coconut source)
        (isinstance)(tag, TagOpen)]  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #219 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def attr(name: str, selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, str]:  #228 (line in Coconut source)
    """
    attr :: (Show str, StringLike str, Monad m) => String -> Selector -> ScraperT str m str
    -- an attribute of the first match, or "" if it doesn't have that one
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_selected)(_coconut_base_compose(_coconut_partial(_values, name), (listToMaybe, 0, False)), selector)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attr)  #228 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def attrs(name: str, selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, T.List[str]]:  #236 (line in Coconut source)
    """
    attrs :: (Show str, StringLike str, Monad m) => String -> Selector -> ScraperT str m [str]
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_selected)(lambda specs: Just(_values(name, specs)), selector)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrs)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def matches(selector: _coconut.typing.Union[Selector, str]) -> ScraperT[TagSpec, T.Any, (_coconut.typing.Tuple[()])]:  #243 (line in Coconut source)
    """
    matches :: (StringLike str, Monad m) => Selector -> ScraperT str m ()
    -- fails if there isn't a match
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_first)(lambda _: (), selector)  #248 (line in Coconut source)


#: position :: (StringLike str, Monad m) => ScraperT str m Int
#: -- inside of chroots, which of the matches this is, from 0
if not TYPE_CHECKING: _coconut_lazy_annotate_def(matches)  #243 (line in Coconut source)


position: ScraperT[TagSpec, T.Any, int] = _scraper(  #253 (line in Coconut source)
    lambda spec: pure(Just((spec.place, spec))))  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def chroots(  #258 (line in Coconut source)
    selector: _coconut.typing.Union[Selector, str],  #259 (line in Coconut source)
    inner: ScraperT[TagSpec, _coconut_typevar_M_3, _coconut_typevar_A_9]  #260 (line in Coconut source)
    ) -> ScraperT[TagSpec, _coconut_typevar_M_3, T.List[_coconut_typevar_A_9]]:  #261 (line in Coconut source)
    """
    chroots :: (StringLike str, Monad m) => Selector -> ScraperT str m a -> ScraperT str m [a]
    -- what a scraper gets out of each match on its own, except for those
    --  that it fails for
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_scraper)(  #267 (line in Coconut source)
        lambda spec: (fmap)(  #268 (line in Coconut source)
            lambda found: Just((list(catMaybes(found)), spec)),  #269 (line in Coconut source)
        forM(select(selector, spec), _coconut_partial(_scraped, inner))))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chroots)  #258 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def chroot(  #274 (line in Coconut source)
    selector: _coconut.typing.Union[Selector, str],  #275 (line in Coconut source)
    inner: ScraperT[TagSpec, _coconut_typevar_M_4, _coconut_typevar_A_10]  #276 (line in Coconut source)
    ) -> ScraperT[TagSpec, _coconut_typevar_M_4, _coconut_typevar_A_10]:  #277 (line in Coconut source)
    """
    chroot :: (StringLike str, Monad m) => Selector -> ScraperT str m a -> ScraperT str m a
    -- of the first match that it doesn't fail for (after which it doesn't
    --  go on, where Haskell's would for effects)
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(_scraper)(  #283 (line in Coconut source)
        lambda spec: (fmap)(_coconut_lambda_partial(fmap,  #284 (line in Coconut source)
            lambda a: (a  #285 (line in Coconut source)
        , spec)), firstJustM(_coconut_partial(_scraped, inner), select(selector  #284 (line in Coconut source)
            , spec))))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chroot)  #274 (line in Coconut source)


__all__ = [  #290 (line in Coconut source)
    "ScraperT",  #291 (line in Coconut source)
    "asScraperT",  #292 (line in Coconut source)
    "scrapeT",  #293 (line in Coconut source)
    "scrape",  #294 (line in Coconut source)
    "scrapeStringLikeT",  #295 (line in Coconut source)
    "scrapeStringLike",  #296 (line in Coconut source)
    "text",  #297 (line in Coconut source)
    "texts",  #298 (line in Coconut source)
    "html",  #299 (line in Coconut source)
    "htmls",  #300 (line in Coconut source)
    "innerHTML",  #301 (line in Coconut source)
    "innerHTMLs",  #302 (line in Coconut source)
    "attr",  #303 (line in Coconut source)
    "attrs",  #304 (line in Coconut source)
    "matches",  #305 (line in Coconut source)
    "position",  #306 (line in Coconut source)
    "chroots",  #307 (line in Coconut source)
    "chroot",  #308 (line in Coconut source)
    "Scraper"]  #309 (line in Coconut source)
