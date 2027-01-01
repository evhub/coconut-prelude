#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd5fd26fa

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Katip/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Katip.Core (from the katip package): what's logged, and where it goes. Most
programs only need Katip.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import os as _os  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)
import threading as _threading  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import ByType  #11 (line in Coconut source)
from prelude.base.classes import Deferred  #11 (line in Coconut source)
from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import Generalizable  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import mconcat  #11 (line in Coconut source)
from prelude.base.classes import noInstance  #11 (line in Coconut source)
from prelude.base.classes import Polymorphic  #11 (line in Coconut source)
from prelude.base.classes import Pure  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.deriving import Bounded  #25 (line in Coconut source)
from prelude.base.deriving import deriving  #25 (line in Coconut source)
from prelude.base.deriving import Enum  #25 (line in Coconut source)
from prelude.base.deriving import Ord  #25 (line in Coconut source)
from prelude.base.deriving import Read  #25 (line in Coconut source)
from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.base.enum import enumFromTo  #27 (line in Coconut source)
from prelude.base.foldable import mapM_  #28 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.newtype import Wrapper  #31 (line in Coconut source)
from prelude.base.show import show  #32 (line in Coconut source)
from prelude.base.show import showParen  #32 (line in Coconut source)
from prelude.base.show import shows  #32 (line in Coconut source)
from prelude.base.show import showString  #32 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import maybe  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import Unit  #33 (line in Coconut source)
from prelude.Control.AutoUpdate import defaultUpdateSettings  #34 (line in Coconut source)
from prelude.Control.AutoUpdate import mkAutoUpdate  #34 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #35 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #35 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import isFullTBQueue  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import newTBQueueIO  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import readTBQueue  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import TBQueue  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBQueue import writeTBQueue  #37 (line in Coconut source)
from prelude.Control.Exception.Safe import catchAny  #40 (line in Coconut source)
from prelude.Control.Exception.Safe import finally_  #40 (line in Coconut source)
from prelude.Control.Exception.Safe import throwM  #40 (line in Coconut source)
from prelude.Control.Exception.Safe import tryAny  #40 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #41 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #42 (line in Coconut source)
from prelude.Control.Monad import void  #43 (line in Coconut source)
from prelude.Control.Monad import when  #43 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #44 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #45 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_op  #46 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import asks  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import local  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #47 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #47 (line in Coconut source)
from prelude.Data.Aeson import defaultOptions  #48 (line in Coconut source)
from prelude.Data.Aeson import genericParseJSON  #48 (line in Coconut source)
from prelude.Data.Aeson import genericToJSON  #48 (line in Coconut source)
from prelude.Data.Aeson import Number  #48 (line in Coconut source)
from prelude.Data.Aeson import Object  #48 (line in Coconut source)
from prelude.Data.Aeson import String  #48 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #48 (line in Coconut source)
from prelude.Data.Aeson import Value  #48 (line in Coconut source)
from prelude.Data.Aeson import withObject  #48 (line in Coconut source)
from prelude.Data.Aeson import withText  #48 (line in Coconut source)
from prelude.Data.List import intersperse  #60 (line in Coconut source)
from prelude.Data.Time import getCurrentTime  #61 (line in Coconut source)
from prelude.Data.Time import UTCTime  #61 (line in Coconut source)
from prelude.GHC.Conc import labelThread  #62 (line in Coconut source)
from prelude.GHC.Stack import _called_from  #63 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #63 (line in Coconut source)
from prelude.Network.Socket.Info import getHostName  #64 (line in Coconut source)


# What a log says about itself:


@deriving(Ord, Read)  #70 (line in Coconut source)
class Namespace(_coconut.NamedTuple("Namespace", [("unNamespace", '_coconut.typing.Sequence[str]')]), Wrapper):  #71 (line in Coconut source)
    """
    newtype Namespace = Namespace { unNamespace :: [Text] }
    -- the part of a program that a message is from. Where a function takes one,
    --  it can be given as a str (for one part), or a list of them
    """  #76 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('unNamespace',)  #71 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        unNamespace: _coconut.typing.Sequence[str]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unNamespace,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #71 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #71 (line in Coconut source)
        __iter_getitem__ = None  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        def __new__(cls, unNamespace: _coconut.typing.Sequence[str]=()):  #71 (line in Coconut source)
            return _coconut.tuple.__new__(cls, (unNamespace,))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #71 (line in Coconut source)
        _field_defaults = {"unNamespace": __new__.__defaults__[0]}  #71 (line in Coconut source)

    def __new__(cls, unNamespace: _coconut.typing.Iterable[str]=()):  #78 (line in Coconut source)
        return makedata(cls, tuple(unNamespace))  #78 (line in Coconut source)

    # (as the list that it is in Haskell)

    @_coconut_tco  #81 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #81 (line in Coconut source)
            d > 10,  #82 (line in Coconut source)
            _coconut_base_compose(showString("}"),  #85 (line in Coconut source)
            (shows(  #83 (line in Coconut source)
                list(self.unNamespace)), 0, False),  #84 (line in Coconut source)
            (showString("Namespace {unNamespace = "), 0, False)))  #83 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __mempty__() -> Namespace:  #89 (line in Coconut source)
        return _coconut_tail_call_of(Namespace)()  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __mappend__(self, other: Namespace) -> Namespace:  #91 (line in Coconut source)
        return _coconut_tail_call_of(Namespace)(  #91 (line in Coconut source)
            [*self.unNamespace, *other.unNamespace])  #92 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __toJSON__(self) -> Value:  #95 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(list(self.unNamespace))  #95 (line in Coconut source)


    @staticmethod  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Namespace]:  #98 (line in Coconut source)
        from prelude.Data.Aeson import parseJSON  #99 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Namespace, parseJSON(T.List[str], v))  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unNamespace',))  #100 (line in Coconut source)

if TYPE_CHECKING:  #103 (line in Coconut source)
    Namespaced = _coconut.TypeAliasType("Namespaced", '_coconut.typing.Union[Namespace, str, _coconut.typing.Sequence[str]]')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    Namespaced = _coconut_type_alias('Namespaced', '_coconut.typing.Union[Namespace, str, _coconut.typing.Sequence[str]]', _coconut.globals())  #103 (line in Coconut source)



if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def namespace(ns: Namespaced) -> Namespace:  #106 (line in Coconut source)
        """
    fromString :: String -> Namespace
    -- a namespace from any of the ways to write one
    """  #106 (line in Coconut source)

        if _coconut.isinstance(ns, Namespace):  #112 (line in Coconut source)
            _coconut_case_ns_0 = ns  #112 (line in Coconut source)
            return _coconut_case_ns_0  #112 (line in Coconut source)
        if _coconut.isinstance(ns, str):  #113 (line in Coconut source)
            _coconut_case_ns_1 = ns  #113 (line in Coconut source)
            return Namespace([_coconut_case_ns_1,])  #113 (line in Coconut source)
        return Namespace(ns)  #114 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 ns', {"ns": 'Namespaced', "return": 'Namespace'})  #106 (line in Coconut source)
    def namespace(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """
    fromString :: String -> Namespace
    -- a namespace from any of the ways to write one
    """  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ns" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ns")  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Namespace):  #112 (line in Coconut source)
                    _coconut_match_set_name_ns = _coconut_match_temp_0  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #112 (line in Coconut source)

                return ns  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ns" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ns")  #113 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #113 (line in Coconut source)
                    _coconut_match_set_name_ns = _coconut_match_temp_1  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #113 (line in Coconut source)

                return _coconut_tail_call_of(Namespace)([ns,])  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ns" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ns")  #114 (line in Coconut source)
                _coconut_match_set_name_ns = _coconut_match_temp_2  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #114 (line in Coconut source)

                return _coconut_tail_call_of(Namespace)(ns)  #114 (line in Coconut source)



        if _coconut_match_check_0 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def namespace', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




def intercalateNs(ns: Namespace) -> _coconut.typing.Sequence[str]:  #117 (line in Coconut source)
    """
    intercalateNs :: Namespace -> [Text]
    -- its parts, with dots in between
    """  #121 (line in Coconut source)
    return [*intersperse(".", ns.unNamespace),]  #122 (line in Coconut source)


#: newtype Environment = Environment { getEnvironment :: Text }
#: -- where a program runs, such as "production"
if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalateNs)  #117 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    Environment = _coconut.TypeAliasType("Environment", 'str')  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    Environment = _coconut_type_alias('Environment', 'str', _coconut.globals())  #127 (line in Coconut source)


#: newtype ThreadIdText = ThreadIdText { getThreadIdText :: Text }
if TYPE_CHECKING:  #130 (line in Coconut source)
    ThreadIdText = _coconut.TypeAliasType("ThreadIdText", 'str')  # type: _coconut.typing.TypeAlias  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    ThreadIdText = _coconut_type_alias('ThreadIdText', 'str', _coconut.globals())  #130 (line in Coconut source)


#: newtype LogStr = LogStr { unLogStr :: Builder }
if TYPE_CHECKING:  #133 (line in Coconut source)
    LogStr = _coconut.TypeAliasType("LogStr", 'str')  # type: _coconut.typing.TypeAlias  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    LogStr = _coconut_type_alias('LogStr', 'str', _coconut.globals())  #133 (line in Coconut source)



@_coconut_tco  #136 (line in Coconut source)
def _json_text(  #136 (line in Coconut source)
    name: str,  #137 (line in Coconut source)
    meanings: T.Mapping[str, T.Any],  #138 (line in Coconut source)
    v: Value  #139 (line in Coconut source)
    ) -> Either[str, T.Any]:  #140 (line in Coconut source)
    return _coconut_tail_call_of(withText)(  #141 (line in Coconut source)
        name,  #142 (line in Coconut source)
        lambda s: Right(meanings[s.lower()]) if s.lower() in meanings else Left(  #143 (line in Coconut source)
            f"Invalid {name} {s}"),  #144 (line in Coconut source)
        v)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json_text)  #136 (line in Coconut source)


@deriving(Ord, Read, Enum, Bounded)  #150 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Severity'))  #151 (line in Coconut source)
class _coconut_union_Severity(_coconut.union_base):  #151 (line in Coconut source)
    """
    data Severity = DebugS | InfoS | NoticeS | WarningS | ErrorS | CriticalS | AlertS | EmergencyS
    """  #154 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    if TYPE_CHECKING:  #151 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DebugS], _coconut.typing.Type[InfoS], _coconut.typing.Type[NoticeS], _coconut.typing.Type[WarningS], _coconut.typing.Type[ErrorS], _coconut.typing.Type[CriticalS], _coconut.typing.Type[AlertS], _coconut.typing.Type[EmergencyS]], ...]]'  #151 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Severity]]'  #151 (line in Coconut source)
    else:  #151 (line in Coconut source)
        _coconut_union_variants = ('DebugS', 'InfoS', 'NoticeS', 'WarningS', 'ErrorS', 'CriticalS', 'AlertS', 'EmergencyS')  #151 (line in Coconut source)

    @_coconut_tco  #165 (line in Coconut source)
    def __toJSON__(self: Severity) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #165 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(renderSeverity(self))  #165 (line in Coconut source)


    @staticmethod  #167 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Severity]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(_json_text)(  #168 (line in Coconut source)
            "Severity", _SEVERITIES, v)  #169 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #151 (line in Coconut source)
class DebugS(_coconut_union_Severity, _coconut.collections.namedtuple("DebugS", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)

class InfoS(_coconut_union_Severity, _coconut.collections.namedtuple("InfoS", ()), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ()  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)

class NoticeS(_coconut_union_Severity, _coconut.collections.namedtuple("NoticeS", ()), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ()  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)

class WarningS(_coconut_union_Severity, _coconut.collections.namedtuple("WarningS", ()), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ()  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)

class ErrorS(_coconut_union_Severity, _coconut.collections.namedtuple("ErrorS", ()), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ()  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)

class CriticalS(_coconut_union_Severity, _coconut.collections.namedtuple("CriticalS", ()), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ()  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)

class AlertS(_coconut_union_Severity, _coconut.collections.namedtuple("AlertS", ()), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ()  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)

class EmergencyS(_coconut_union_Severity, _coconut.collections.namedtuple("EmergencyS", ()), _coconut.union_variant):  #162 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ()  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    Severity: _coconut.typing.TypeAlias = DebugS | InfoS | NoticeS | WarningS | ErrorS | CriticalS | AlertS | EmergencyS  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    _coconut_union_Severity.__union_variants__ = (DebugS, InfoS, NoticeS, WarningS, ErrorS, CriticalS, AlertS, EmergencyS)  #151 (line in Coconut source)
    _coconut_union_Severity.__union__ = _coconut_union_Severity  #151 (line in Coconut source)
    Severity = _coconut_union_Severity  #151 (line in Coconut source)

@deriving(Ord, Read, Enum, Bounded)  #173 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Verbosity'))  #174 (line in Coconut source)
class _coconut_union_Verbosity(_coconut.union_base):  #174 (line in Coconut source)
    """
    data Verbosity = V0 | V1 | V2 | V3
    -- how much of what comes with a message is logged
    """  #178 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    if TYPE_CHECKING:  #174 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[V0], _coconut.typing.Type[V1], _coconut.typing.Type[V2], _coconut.typing.Type[V3]], ...]]'  #174 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Verbosity]]'  #174 (line in Coconut source)
    else:  #174 (line in Coconut source)
        _coconut_union_variants = ('V0', 'V1', 'V2', 'V3')  #174 (line in Coconut source)

    @_coconut_tco  #185 (line in Coconut source)
    def __toJSON__(self: Verbosity) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #185 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(type(self).__name__)  #185 (line in Coconut source)


    @staticmethod  #187 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Verbosity]:  #188 (line in Coconut source)
        return _coconut_tail_call_of(_json_text)(  #188 (line in Coconut source)
            "Verbosity", {"v0": V0(), "v1": V1(), "v2": V2(), "v3": V3()}, v)  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #174 (line in Coconut source)
class V0(_coconut_union_Verbosity, _coconut.collections.namedtuple("V0", ()), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ()  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)

class V1(_coconut_union_Verbosity, _coconut.collections.namedtuple("V1", ()), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

class V2(_coconut_union_Verbosity, _coconut.collections.namedtuple("V2", ()), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ()  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

class V3(_coconut_union_Verbosity, _coconut.collections.namedtuple("V3", ()), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    Verbosity: _coconut.typing.TypeAlias = V0 | V1 | V2 | V3  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    _coconut_union_Verbosity.__union_variants__ = (V0, V1, V2, V3)  #174 (line in Coconut source)
    _coconut_union_Verbosity.__union__ = _coconut_union_Verbosity  #174 (line in Coconut source)
    Verbosity = _coconut_union_Verbosity  #174 (line in Coconut source)

def renderSeverity(severity: Severity) -> str:  #193 (line in Coconut source)
    """
    renderSeverity :: Severity -> Text
    -- such as "Info"
    """  #197 (line in Coconut source)
    return type(severity).__name__[:-1]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSeverity)  #193 (line in Coconut source)


_SEVERITIES: T.Mapping[str, Severity] = {  #201 (line in Coconut source)
    renderSeverity(severity).lower(): severity  #202 (line in Coconut source)
    for severity in enumFromTo(DebugS(), EmergencyS())}  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def textToSeverity(name: str) -> Maybe[Severity]:  #207 (line in Coconut source)
    """
    textToSeverity :: Text -> Maybe Severity
    """  #210 (line in Coconut source)
    if name.lower() in _SEVERITIES:  #211 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_SEVERITIES[name.lower()])  #211 (line in Coconut source)
    return nothing  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textToSeverity)  #207 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def ls(msg: _coconut.typing.Union[str, bytes]) -> LogStr:  #214 (line in Coconut source)
        """
    ls :: StringConv a Text => a -> LogStr
    -- a message, from a str, or bytes in UTF-8
    """  #214 (line in Coconut source)

        if _coconut.isinstance(msg, str):  #220 (line in Coconut source)
            _coconut_case_msg_0 = msg  #220 (line in Coconut source)
            return _coconut_case_msg_0  #220 (line in Coconut source)
        return msg.decode(errors="replace")  #221 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 msg', {"msg": '_coconut.typing.Union[str, bytes]', "return": 'LogStr'})  #214 (line in Coconut source)
    def ls(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """
    ls :: StringConv a Text => a -> LogStr
    -- a message, from a str, or bytes in UTF-8
    """  #214 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #220 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, str):  #220 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_3  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #220 (line in Coconut source)

                return msg  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #221 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_4  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #221 (line in Coconut source)

                return _coconut_tail_call_of(msg.decode)(errors="replace")  #221 (line in Coconut source)



        if _coconut_match_check_1 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ls', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




logStr = ls  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def showLS(x: T.Any) -> LogStr:  #227 (line in Coconut source)
    """
    showLS :: Show a => a -> LogStr
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLS)  #227 (line in Coconut source)


@deriving(Ord)  #234 (line in Coconut source)
class Loc(_coconut.NamedTuple("Loc", [("loc_filename", 'str'), ("loc_package", 'str'), ("loc_module", 'str'), ("loc_start", '(_coconut.typing.Tuple[int, int])'), ("loc_end", '(_coconut.typing.Tuple[int, int])')])):  #235 (line in Coconut source)
    """
    data Loc
    -- where in a program something was logged: lines and columns. (Python doesn't say which column;
    --  in locations from the prelude, it's always the first.)
    """  #246 (line in Coconut source)

    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('loc_filename', 'loc_package', 'loc_module', 'loc_start', 'loc_end')  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        loc_filename: str  #235 (line in Coconut source)
        loc_package: str  #235 (line in Coconut source)
        loc_module: str  #235 (line in Coconut source)
        loc_start: (_coconut.typing.Tuple[int, int])  #235 (line in Coconut source)
        loc_end: (_coconut.typing.Tuple[int, int])  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (loc_filename, loc_package, loc_module, loc_start, loc_end,) = _coconut.data_field_getters(5)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)

    @_coconut_tco  #248 (line in Coconut source)
    def __toJSON__(self) -> Value:  #248 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)({  #248 (line in Coconut source)
            "loc_fn": self.loc_filename,  #249 (line in Coconut source)
            "loc_pkg": self.loc_package,  #250 (line in Coconut source)
            "loc_mod": self.loc_module,  #251 (line in Coconut source)
            "loc_ln": self.loc_start[0],  #252 (line in Coconut source)
            "loc_col": self.loc_start[1]})  #253 (line in Coconut source)


    @staticmethod  #256 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Loc]:  #257 (line in Coconut source)
        from prelude.Data.Aeson import field as at  #258 (line in Coconut source)

        @do  #260 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "str": lambda: not TYPE_CHECKING and str, "Value": lambda: not TYPE_CHECKING and Value, "Either": lambda: not TYPE_CHECKING and Either, "Loc": lambda: not TYPE_CHECKING and Loc})  #261 (line in Coconut source)
        async def parse(o: T.Mapping[str, Value]) -> Either[str, Loc]:  #261 (line in Coconut source)
            line = await at(o, "loc_ln", int)  #262 (line in Coconut source)
            column = await at(o, "loc_col", int)  #263 (line in Coconut source)
            filename = await at(o, "loc_fn", str)  #264 (line in Coconut source)
            package = await at(o, "loc_pkg", str)  #265 (line in Coconut source)
            module = await at(o, "loc_mod", str)  #266 (line in Coconut source)
            return pure(Loc(filename, package, module, (line, column), (line, column)))  #267 (line in Coconut source)


        return _coconut_tail_call_of(withObject)("Loc", parse, v)  #269 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('loc_filename', 'loc_package', 'loc_module', 'loc_start', 'loc_end'))  #269 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def _loc_of(place: SrcLoc) -> Loc:  #272 (line in Coconut source)
    _coconut_where_start_0 = (place.srcLocStartLine, 1)  #275 (line in Coconut source)


    return _coconut_tail_call_of(Loc)(  #272 (line in Coconut source)
        place.srcLocFile, "main", place.srcLocModule, _coconut_where_start_0, _coconut_where_start_0)  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loc_of)  #272 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def getLoc() -> Maybe[Loc]:  #278 (line in Coconut source)
    """
    getLoc :: HasCallStack => Maybe Loc
    -- where the prelude was called from
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_loc_of, _called_from("prelude.Katip"))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getLoc)  #278 (line in Coconut source)


def locationToString(loc: Loc) -> str:  #286 (line in Coconut source)
    """
    locationToString :: Loc -> String
    -- "package:module file:line:column"
    """  #290 (line in Coconut source)
    line, column = loc.loc_start  #291 (line in Coconut source)
    return f"{loc.loc_package}:{loc.loc_module} {loc.loc_filename}:{line}:{column}"  #292 (line in Coconut source)


# Items:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locationToString)  #286 (line in Coconut source)


_ITEM_KEYS = {  #298 (line in Coconut source)
    "itemApp": "app",  #299 (line in Coconut source)
    "itemEnv": "env",  #300 (line in Coconut source)
    "itemSeverity": "sev",  #301 (line in Coconut source)
    "itemThread": "thread",  #302 (line in Coconut source)
    "itemHost": "host",  #303 (line in Coconut source)
    "itemProcess": "pid",  #304 (line in Coconut source)
    "itemPayload": "data",  #305 (line in Coconut source)
    "itemMessage": "msg",  #306 (line in Coconut source)
    "itemTime": "at",  #307 (line in Coconut source)
    "itemNamespace": "ns",  #308 (line in Coconut source)
    "itemLoc": "loc"}  #309 (line in Coconut source)

_item_options = defaultOptions._replace(fieldLabelModifier=_ITEM_KEYS.__getitem__)  #312 (line in Coconut source)


def processIDToText(pid: int) -> str:  #315 (line in Coconut source)
    """
    processIDToText :: ProcessID -> Text
    """  #318 (line in Coconut source)
    return str(pid)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processIDToText)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def textToProcessID(s: str) -> Maybe[int]:  #322 (line in Coconut source)
    """
    textToProcessID :: Text -> Maybe ProcessID
    """  #325 (line in Coconut source)
    if _re.fullmatch(r"\s*-?\d+\s*", s):  #326 (line in Coconut source)
        return _coconut_tail_call_of(Just)(int(s))  #326 (line in Coconut source)
    return nothing  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textToProcessID)  #322 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #329 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #347 (line in Coconut source)
if TYPE_CHECKING:  #329 (line in Coconut source)
    class _coconut_data_fields_Item(_coconut.typing.Tuple['Namespace', 'Environment', 'Severity', 'ThreadIdText', 'str', 'int', '_coconut_typevar_A_0', 'LogStr', 'UTCTime', 'Namespace', 'Maybe[Loc]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #329 (line in Coconut source)
        __match_args__ = ('itemApp', 'itemEnv', 'itemSeverity', 'itemThread', 'itemHost', 'itemProcess', 'itemPayload', 'itemMessage', 'itemTime', 'itemNamespace', 'itemLoc')  #329 (line in Coconut source)
        def __new__(cls,  #329 (line in Coconut source)
            itemApp: 'Namespace',  #330 (line in Coconut source)
            itemEnv: 'Environment',  #331 (line in Coconut source)
            itemSeverity: 'Severity',  #332 (line in Coconut source)
            itemThread: 'ThreadIdText',  #333 (line in Coconut source)
            itemHost: 'str',  #334 (line in Coconut source)
            itemProcess: 'int',  #335 (line in Coconut source)
            itemPayload: '_coconut_typevar_A_0',  #336 (line in Coconut source)
            itemMessage: 'LogStr',  #337 (line in Coconut source)
            itemTime: 'UTCTime',  #338 (line in Coconut source)
            itemNamespace: 'Namespace',  #339 (line in Coconut source)
            itemLoc: 'Maybe[Loc]'):  #340 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemApp(self) -> 'Namespace':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemEnv(self) -> 'Environment':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemSeverity(self) -> 'Severity':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemThread(self) -> 'ThreadIdText':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemHost(self) -> 'str':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemProcess(self) -> 'int':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemPayload(self) -> '_coconut_typevar_A_0':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemMessage(self) -> 'LogStr':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemTime(self) -> 'UTCTime':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemNamespace(self) -> 'Namespace':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
        @_coconut.property  #329 (line in Coconut source)
        def itemLoc(self) -> 'Maybe[Loc]':  #329 (line in Coconut source)
            raise _coconut.NotImplementedError()  #329 (line in Coconut source)
else:  #329 (line in Coconut source)
    class _coconut_data_fields_Item(_coconut.NamedTuple("Item", [("itemApp", 'Namespace'), ("itemEnv", 'Environment'), ("itemSeverity", 'Severity'), ("itemThread", 'ThreadIdText'), ("itemHost", 'str'), ("itemProcess", 'int'), ("itemPayload", '_coconut_typevar_A_0'), ("itemMessage", 'LogStr'), ("itemTime", 'UTCTime'), ("itemNamespace", 'Namespace'), ("itemLoc", 'Maybe[Loc]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #329 (line in Coconut source)
        __slots__ = ()  #329 (line in Coconut source)
class Item(_coconut_data_fields_Item[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #329 (line in Coconut source)
    """
    data Item a = Item { _itemApp :: Namespace, _itemEnv :: Environment, … }
    -- what's logged: a message, and where it's from. Its lenses have the same names as its fields
    """  #345 (line in Coconut source)

    __slots__ = ()  #329 (line in Coconut source)
    _coconut_is_data = True  #329 (line in Coconut source)
    __match_args__ = ('itemApp', 'itemEnv', 'itemSeverity', 'itemThread', 'itemHost', 'itemProcess', 'itemPayload', 'itemMessage', 'itemTime', 'itemNamespace', 'itemLoc')  #329 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #329 (line in Coconut source)
    def __eq__(self, other):  #329 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #329 (line in Coconut source)
    def __hash__(self):  #329 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        itemApp: Namespace  #329 (line in Coconut source)
        itemEnv: Environment  #329 (line in Coconut source)
        itemSeverity: Severity  #329 (line in Coconut source)
        itemThread: ThreadIdText  #329 (line in Coconut source)
        itemHost: str  #329 (line in Coconut source)
        itemProcess: int  #329 (line in Coconut source)
        itemPayload: _coconut_typevar_A_0  #329 (line in Coconut source)
        itemMessage: LogStr  #329 (line in Coconut source)
        itemTime: UTCTime  #329 (line in Coconut source)
        itemNamespace: Namespace  #329 (line in Coconut source)
        itemLoc: Maybe[Loc]  #329 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #329 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #329 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #329 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #329 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #329 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemApp, itemEnv, itemSeverity, itemThread, itemHost, itemProcess, itemPayload, itemMessage, itemTime, itemNamespace, itemLoc,) = _coconut.data_field_getters(11)  #329 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #329 (line in Coconut source)
    def __new__(cls,  #329 (line in Coconut source)
        itemApp: Namespace,  #330 (line in Coconut source)
        itemEnv: Environment,  #331 (line in Coconut source)
        itemSeverity: Severity,  #332 (line in Coconut source)
        itemThread: ThreadIdText,  #333 (line in Coconut source)
        itemHost: str,  #334 (line in Coconut source)
        itemProcess: int,  #335 (line in Coconut source)
        itemPayload: _coconut_typevar_A_0,  #336 (line in Coconut source)
        itemMessage: LogStr,  #337 (line in Coconut source)
        itemTime: UTCTime,  #338 (line in Coconut source)
        itemNamespace: Namespace,  #339 (line in Coconut source)
        itemLoc: Maybe[Loc]=nothing):  #340 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (itemApp, itemEnv, itemSeverity, itemThread, itemHost, itemProcess, itemPayload, itemMessage, itemTime, itemNamespace, itemLoc))  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        _coconut_data_defaults = {10: __new__.__defaults__[0]}  #329 (line in Coconut source)
        _field_defaults = {"itemLoc": __new__.__defaults__[0]}  #329 (line in Coconut source)

    def __fmap__(  #347 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Item[_coconut_typevar_B_0]:  #348 (line in Coconut source)
        return T.cast(  #347 (line in Coconut source)
            Item[_coconut_typevar_B_0], self._replace(itemPayload=T.cast(T.Any, func(self.itemPayload))))  #348 (line in Coconut source)


    @_coconut_tco  #351 (line in Coconut source)
    def __toJSON__(self) -> Value:  #351 (line in Coconut source)
        _coconut_case_match_to_0 = genericToJSON(_item_options, self)  #351 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #352 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #352 (line in Coconut source)
            items = _coconut_sentinel  #352 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #352 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Object, 'Object', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #352 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5[0]  #352 (line in Coconut source)
                _coconut_case_match_check_0 = True  #352 (line in Coconut source)
        if _coconut_case_match_check_0:  #352 (line in Coconut source)
            items = _coconut_match_set_name_items  #352 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #352 (line in Coconut source)
            return _coconut_tail_call_of(Object)(  #352 (line in Coconut source)
                frozendict({**items, "pid": String(processIDToText(self.itemProcess))}))  #353 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            v = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Object, 1)[0] or Object)  #355 (line in Coconut source)
        v = _coconut_case_match_to_0  #355 (line in Coconut source)
        return v  #355 (line in Coconut source)


    @staticmethod  #357 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def __parseJSON__(v: Value, payload: T.Any=T.Any) -> Either[str, Item[T.Any]]:  #358 (line in Coconut source)
        return _coconut_tail_call_of(withObject)(  #359 (line in Coconut source)
            "Item",  #360 (line in Coconut source)
            lambda items: (bind)(_with_pid(items),  #361 (line in Coconut source)
                (lambda known: genericParseJSON(  #362 (line in Coconut source)
                    _item_options, T.cast(T.Any, Item)[payload], known))),  #363 (line in Coconut source)
            v)  #366 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemApp', 'itemEnv', 'itemSeverity', 'itemThread', 'itemHost', 'itemProcess', 'itemPayload', 'itemMessage', 'itemTime', 'itemNamespace', 'itemLoc'))  #359 (line in Coconut source)

if TYPE_CHECKING:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    def _pid_of(v: _coconut.typing.Optional[Value]) -> Maybe[int]:  #370 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
        if _coconut.isinstance(v, String):  #372 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(String)(v))[0]  #372 (line in Coconut source)
            return textToProcessID(s)  #372 (line in Coconut source)
        return nothing  #373 (line in Coconut source)


else:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": '_coconut.typing.Optional[Value]', "return": 'Maybe[int]'})  #370 (line in Coconut source)
    def _pid_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
        if not _coconut_match_check_2:  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #372 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, String, 'String', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[0]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_2 = True  #372 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #372 (line in Coconut source)
                        _coconut_match_check_2 = None  #372 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, String, 'String', 1, ())  #372 (line in Coconut source)
            if _coconut_match_check_2:  #372 (line in Coconut source)
                s = _coconut_match_set_name_s  #372 (line in Coconut source)

                return _coconut_tail_call_of(textToProcessID)(s)  #372 (line in Coconut source)

        if not _coconut_match_check_2:  #373 (line in Coconut source)
            if _coconut_match_args_len == 1:  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_2 = True  #373 (line in Coconut source)
            if _coconut_match_check_2:  #373 (line in Coconut source)

                return nothing  #373 (line in Coconut source)



        if not _coconut_match_check_2:  #370 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pid_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #370 (line in Coconut source)




@_coconut_tco  #376 (line in Coconut source)
def _with_pid(items: T.Mapping[str, Value]) -> Either[str, Value]:  #376 (line in Coconut source)
    _coconut_case_match_to_1 = _pid_of(items.get("pid"))  #377 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #378 (line in Coconut source)
    if TYPE_CHECKING:  #378 (line in Coconut source)
        _coconut_match_set_name_pid = _coconut_sentinel  #378 (line in Coconut source)
        pid = _coconut_sentinel  #378 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #378 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #378 (line in Coconut source)
            _coconut_match_set_name_pid = _coconut_match_temp_8[0]  #378 (line in Coconut source)
            _coconut_case_match_check_1 = True  #378 (line in Coconut source)
    if _coconut_case_match_check_1:  #378 (line in Coconut source)
        pid = _coconut_match_set_name_pid  #378 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #378 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Object(frozendict({**items, "pid": Number(pid)})))  #378 (line in Coconut source)
    return _coconut_tail_call_of(Left)("Invalid ProcessID")  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_pid)  #376 (line in Coconut source)


itemApp: Lens = field("itemApp")  #382 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #382 (line in Coconut source)
itemEnv: Lens = field("itemEnv")  #383 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #383 (line in Coconut source)
itemSeverity: Lens = field("itemSeverity")  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #384 (line in Coconut source)
itemThread: Lens = field("itemThread")  #385 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #385 (line in Coconut source)
itemHost: Lens = field("itemHost")  #386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #386 (line in Coconut source)
itemProcess: Lens = field("itemProcess")  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)
itemPayload: Lens = field("itemPayload")  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)
itemMessage: Lens = field("itemMessage")  #389 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #389 (line in Coconut source)
itemTime: Lens = field("itemTime")  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)
itemNamespace: Lens = field("itemNamespace")  #391 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #391 (line in Coconut source)
itemLoc: Lens = field("itemLoc")  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)


# What comes with a message:


class _coconut_union_PayloadSelection(_coconut.union_base):  #398 (line in Coconut source)
    """
    data PayloadSelection = AllKeys | SomeKeys [Text]
    -- which parts of a payload are logged
    """  #402 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    if TYPE_CHECKING:  #398 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AllKeys], _coconut.typing.Type[SomeKeys]], ...]]'  #398 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PayloadSelection]]'  #398 (line in Coconut source)
    else:  #398 (line in Coconut source)
        _coconut_union_variants = ('AllKeys', 'SomeKeys')  #398 (line in Coconut source)

    @staticmethod  #407 (line in Coconut source)
    def __mempty__() -> PayloadSelection:  #408 (line in Coconut source)
        return SomeKeys(())  #408 (line in Coconut source)


    if TYPE_CHECKING:  #410 (line in Coconut source)
        def __mappend__(self: PayloadSelection, other: PayloadSelection) -> PayloadSelection:  # pyright: ignore[reportGeneralTypeIssues]  #410 (line in Coconut source)

            if _coconut.isinstance(self, SomeKeys) and _coconut.isinstance(other, SomeKeys):  #412 (line in Coconut source)
                xs = self.keys  #412 (line in Coconut source)
                ys = other.keys  #412 (line in Coconut source)
                return SomeKeys((*xs, *ys))  #412 (line in Coconut source)
            return AllKeys()  #413 (line in Coconut source)


    else:  #410 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'PayloadSelection', "return": 'PayloadSelection'}, classdict=_coconut.locals())  #410 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #410 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #410 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #410 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
            if not _coconut_match_check_3:  #412 (line in Coconut source)
                if _coconut_match_args_len == 2:  #412 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #412 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #412 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_9, SomeKeys)) and (_coconut.isinstance(_coconut_match_temp_10, SomeKeys)):  #412 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is SomeKeys and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, SomeKeys, 'SomeKeys', 1)  #412 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is SomeKeys and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, SomeKeys, 'SomeKeys', 1)  #412 (line in Coconut source)
                        if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #412 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_11[0]  #412 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_12[0]  #412 (line in Coconut source)
                            if not _coconut_match_kwargs:  #412 (line in Coconut source)
                                _coconut_match_check_3 = True  #412 (line in Coconut source)
                if _coconut_match_check_3:  #412 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #412 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #412 (line in Coconut source)

                    return SomeKeys((*xs, *ys))  #412 (line in Coconut source)

            if not _coconut_match_check_3:  #413 (line in Coconut source)
                if _coconut_match_args_len == 2:  #413 (line in Coconut source)
                    if not _coconut_match_kwargs:  #413 (line in Coconut source)
                        _coconut_match_check_3 = True  #413 (line in Coconut source)
                if _coconut_match_check_3:  #413 (line in Coconut source)

                    return AllKeys()  #413 (line in Coconut source)



            if _coconut_match_check_3 is False:  #410 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #410 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #398 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PayloadSelection = _coconut.class_named(_coconut_py_str('PayloadSelection'))(_coconut_union_PayloadSelection)  #398 (line in Coconut source)
class AllKeys(_coconut_union_PayloadSelection, _coconut.collections.namedtuple("AllKeys", ()), _coconut.union_variant):  #403 (line in Coconut source)
    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ()  #403 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)

class SomeKeys(_coconut_union_PayloadSelection, _coconut.NamedTuple("SomeKeys", [("keys", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #404 (line in Coconut source)
    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ('keys',)  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        keys: _coconut.typing.Sequence[str]  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #404 (line in Coconut source)

if TYPE_CHECKING:  #398 (line in Coconut source)
    PayloadSelection: _coconut.typing.TypeAlias = AllKeys | SomeKeys  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    _coconut_union_PayloadSelection.__union_variants__ = (AllKeys, SomeKeys)  #398 (line in Coconut source)
    _coconut_union_PayloadSelection.__union__ = _coconut_union_PayloadSelection  #398 (line in Coconut source)
    PayloadSelection = _coconut_union_PayloadSelection  #398 (line in Coconut source)

if TYPE_CHECKING:  #416 (line in Coconut source)
    def equivalentPayloadSelection(x: PayloadSelection, y: PayloadSelection) -> bool:  #416 (line in Coconut source)
        """
    equivalentPayloadSelection :: PayloadSelection -> PayloadSelection -> Bool
    -- whether they're the same, whatever order the keys are in
    """  #416 (line in Coconut source)

        if _coconut.isinstance(x, SomeKeys) and _coconut.isinstance(y, SomeKeys):  #422 (line in Coconut source)
            xs = x.keys  #422 (line in Coconut source)
            ys = y.keys  #422 (line in Coconut source)
            return set(xs) == set(ys)  #422 (line in Coconut source)
        return x == y  #423 (line in Coconut source)


else:  #416 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'PayloadSelection', "y": 'PayloadSelection', "return": 'bool'})  #416 (line in Coconut source)
    def equivalentPayloadSelection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)
        """
    equivalentPayloadSelection :: PayloadSelection -> PayloadSelection -> Bool
    -- whether they're the same, whatever order the keys are in
    """  #416 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        if not _coconut_match_check_4:  #422 (line in Coconut source)
            if _coconut_match_args_len == 2:  #422 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #422 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #422 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, SomeKeys)) and (_coconut.isinstance(_coconut_match_temp_14, SomeKeys)):  #422 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is SomeKeys and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, SomeKeys, 'SomeKeys', 1)  #422 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is SomeKeys and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, SomeKeys, 'SomeKeys', 1)  #422 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #422 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15[0]  #422 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_16[0]  #422 (line in Coconut source)
                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                            _coconut_match_check_4 = True  #422 (line in Coconut source)
            if _coconut_match_check_4:  #422 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #422 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #422 (line in Coconut source)

                return set(xs) == set(ys)  #422 (line in Coconut source)

        if not _coconut_match_check_4:  #423 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #423 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #423 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #423 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_18  #423 (line in Coconut source)
                if not _coconut_match_kwargs:  #423 (line in Coconut source)
                    _coconut_match_check_4 = True  #423 (line in Coconut source)
            if _coconut_match_check_4:  #423 (line in Coconut source)
                x = _coconut_match_set_name_x  #423 (line in Coconut source)
                y = _coconut_match_set_name_y  #423 (line in Coconut source)

                return x == y  #423 (line in Coconut source)



        if _coconut_match_check_4 is False:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def equivalentPayloadSelection', _coconut_match_args, _coconut_match_kwargs)  #416 (line in Coconut source)




if TYPE_CHECKING:  #426 (line in Coconut source)
    def _object_of(v: Value) -> T.Mapping[str, Value]:  #426 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #428 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(v))[0]  #428 (line in Coconut source)
            return items  #428 (line in Coconut source)
        return _coconut_frozendict()  #429 (line in Coconut source)


else:  #426 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": 'Value', "return": 'T.Mapping[str, Value]'})  #426 (line in Coconut source)
    def _object_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #426 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #426 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #426 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #426 (line in Coconut source)
        if not _coconut_match_check_5:  #428 (line in Coconut source)
            if _coconut_match_args_len == 1:  #428 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #428 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Object, 'Object', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_20[0]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_5 = True  #428 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #428 (line in Coconut source)
                        _coconut_match_check_5 = None  #428 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, Object, 'Object', 1, ())  #428 (line in Coconut source)
            if _coconut_match_check_5:  #428 (line in Coconut source)
                items = _coconut_match_set_name_items  #428 (line in Coconut source)

                return items  #428 (line in Coconut source)

        if not _coconut_match_check_5:  #429 (line in Coconut source)
            if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                    _coconut_match_check_5 = True  #429 (line in Coconut source)
            if _coconut_match_check_5:  #429 (line in Coconut source)

                return _coconut_frozendict()  #429 (line in Coconut source)



        if not _coconut_match_check_5:  #426 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _object_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_1)  #426 (line in Coconut source)




@_coconut_tco  #432 (line in Coconut source)
def toObject(x: T.Any) -> T.Mapping[str, Value]:  #432 (line in Coconut source)
    """
    toObject :: ToObject a => a -> Object
    -- the __toObject__ method, or else x's JSON (or nothing, if that isn't an object)
    """  #436 (line in Coconut source)
    if (defines)(x, "__toObject__"):  #437 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toObject__"))()  #437 (line in Coconut source)
    return _coconut_tail_call_of(_object_of)(toJSON(x))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toObject)  #432 (line in Coconut source)


if TYPE_CHECKING:  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    def payloadKeys(verb: Verbosity, x: T.Any) -> PayloadSelection:  #440 (line in Coconut source)
        """
    payloadKeys :: LogItem a => Verbosity -> a -> PayloadSelection
    -- which parts of x are logged at a verbosity (and at the higher ones), which is the
    --  __payloadKeys__ method. Mappings have all of their keys logged, except at V0
    """  #440 (line in Coconut source)

        _coconut_case_x_0 = x  #447 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__payloadKeys__"):  #447 (line in Coconut source)
            return method(_coconut_case_x_0, "__payloadKeys__")(verb)  #447 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #448 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 0:  #448 (line in Coconut source)
            return SomeKeys(())  #448 (line in Coconut source)
        _coconut_case_item_0 = x  #449 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #449 (line in Coconut source)
        if _coconut.isinstance(verb, V0) and _coconut.bool():  #449 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #449 (line in Coconut source)
            return SomeKeys(())  #449 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #450 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #450 (line in Coconut source)
            return AllKeys()  #450 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #451 (line in Coconut source)
        return noInstance("LogItem", _coconut_case_x_1)  #451 (line in Coconut source)


else:  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    @_coconut_match_params('0 verb, x', {"verb": 'Verbosity', "x": 'T.Any', "return": 'PayloadSelection'})  #440 (line in Coconut source)
    def payloadKeys(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #440 (line in Coconut source)
        """
    payloadKeys :: LogItem a => Verbosity -> a -> PayloadSelection
    -- which parts of x are logged at a verbosity (and at the higher ones), which is the
    --  __payloadKeys__ method. Mappings have all of their keys logged, except at V0
    """  #440 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #440 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #440 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #440 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #440 (line in Coconut source)
        if not _coconut_match_check_6:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("verb" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("verb")  #447 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #447 (line in Coconut source)
                _coconut_match_set_name_verb = _coconut_match_temp_21  #447 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22  #447 (line in Coconut source)
                if not _coconut_match_kwargs:  #447 (line in Coconut source)
                    _coconut_match_check_6 = True  #447 (line in Coconut source)
            if _coconut_match_check_6:  #447 (line in Coconut source)
                verb = _coconut_match_set_name_verb  #447 (line in Coconut source)
                x = _coconut_match_set_name_x  #447 (line in Coconut source)
                if (defines)(x, "__payloadKeys__"):  #447 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__payloadKeys__"))(verb)  #447 (line in Coconut source)
                else:  #447 (line in Coconut source)
                    _coconut_match_check_6 = False  #447 (line in Coconut source)

        if not _coconut_match_check_6:  #448 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #448 (line in Coconut source)
            if _coconut_match_args_len == 2:  #448 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #448 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 0):  #448 (line in Coconut source)
                    if not _coconut_match_kwargs:  #448 (line in Coconut source)
                        _coconut_match_check_6 = True  #448 (line in Coconut source)
            if _coconut_match_check_6:  #448 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #448 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #448 (line in Coconut source)

                return SomeKeys(())  #448 (line in Coconut source)

        if not _coconut_match_check_6:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 2:  #449 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #449 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, V0):  #449 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, V0, 'V0', 0)  #449 (line in Coconut source)
                    if (_coconut_match_temp_25 is not None) and ((isinstance)(_coconut_match_args[1], T.Mapping)):  #449 (line in Coconut source)
                        if not _coconut_match_kwargs:  #449 (line in Coconut source)
                            _coconut_match_check_6 = True  #449 (line in Coconut source)
            if _coconut_match_check_6:  #449 (line in Coconut source)

                return SomeKeys(())  #449 (line in Coconut source)

        if not _coconut_match_check_6:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 2:  #450 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], T.Mapping):  #450 (line in Coconut source)
                    if not _coconut_match_kwargs:  #450 (line in Coconut source)
                        _coconut_match_check_6 = True  #450 (line in Coconut source)
            if _coconut_match_check_6:  #450 (line in Coconut source)

                return AllKeys()  #450 (line in Coconut source)

        if not _coconut_match_check_6:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #451 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #451 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #451 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #451 (line in Coconut source)
                if not _coconut_match_kwargs:  #451 (line in Coconut source)
                    _coconut_match_check_6 = True  #451 (line in Coconut source)
            if _coconut_match_check_6:  #451 (line in Coconut source)
                x = _coconut_match_set_name_x  #451 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("LogItem", x)  #451 (line in Coconut source)



        if _coconut_match_check_6 is False:  #440 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def payloadKeys', _coconut_match_args, _coconut_match_kwargs)  #440 (line in Coconut source)




class SimpleLogPayload(_coconut.NamedTuple("SimpleLogPayload", [("unSimpleLogPayload", 'T.Mapping[str, T.Any]')]), Wrapper):  #454 (line in Coconut source)
    """
    newtype SimpleLogPayload = SimpleLogPayload { unSimpleLogPayload :: [(Text, AnyLogPayload)] }
    -- made by sl
    """  #458 (line in Coconut source)

    __slots__ = ()  #454 (line in Coconut source)
    _coconut_is_data = True  #454 (line in Coconut source)
    __match_args__ = ('unSimpleLogPayload',)  #454 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #454 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #454 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #454 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #454 (line in Coconut source)
    def __eq__(self, other):  #454 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #454 (line in Coconut source)
    def __hash__(self):  #454 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #454 (line in Coconut source)
    if not TYPE_CHECKING:  #454 (line in Coconut source)
        unSimpleLogPayload: T.Mapping[str, T.Any]  #454 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #454 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #454 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #454 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #454 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #454 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSimpleLogPayload,) = _coconut.data_field_getters(1)  #454 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #454 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #454 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #454 (line in Coconut source)
        __iter_getitem__ = None  #454 (line in Coconut source)
    def __new__(cls, unSimpleLogPayload: T.Mapping[str, T.Any]=_coconut_frozendict()):  #454 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unSimpleLogPayload,))  #454 (line in Coconut source)
    if not TYPE_CHECKING:  #454 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #454 (line in Coconut source)
        _field_defaults = {"unSimpleLogPayload": __new__.__defaults__[0]}  #454 (line in Coconut source)

    @_coconut_tco  #460 (line in Coconut source)
    def __toJSON__(self) -> Value:  #460 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self.unSimpleLogPayload)  #460 (line in Coconut source)


    def __payloadKeys__(self, verb: Verbosity) -> PayloadSelection:  #462 (line in Coconut source)
        return SomeKeys(()) if verb == V0() else AllKeys()  #463 (line in Coconut source)


    @staticmethod  #465 (line in Coconut source)
    def __mempty__() -> SimpleLogPayload:  #466 (line in Coconut source)
        return SimpleLogPayload()  #466 (line in Coconut source)


    def __mappend__(  #468 (line in Coconut source)
        self,  #469 (line in Coconut source)
        other: SimpleLogPayload) -> SimpleLogPayload:  #470 (line in Coconut source)
        return SimpleLogPayload(  #471 (line in Coconut source)
            _coconut_frozendict({**self.unSimpleLogPayload, **other.unSimpleLogPayload}))  #472 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSimpleLogPayload',))  #468 (line in Coconut source)

def sl(key: str, value: T.Any) -> SimpleLogPayload:  #476 (line in Coconut source)
    """
    sl :: ToJSON a => Text -> a -> SimpleLogPayload
    -- something to log beside a message. sl(k1, v1) <> sl(k2, v2) is both, as the mapping
    --  {k1: v1, k2: v2} is
    """  #481 (line in Coconut source)
    return SimpleLogPayload(_coconut_frozendict({key: value}))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sl)  #476 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def payloadObject(verb: Verbosity, x: T.Any) -> T.Mapping[str, Value]:  #485 (line in Coconut source)
    """
    payloadObject :: LogItem a => Verbosity -> a -> Object
    -- the parts of x that are logged at a verbosity
    """  #489 (line in Coconut source)
    _coconut_case_match_to_2 = mconcat([payloadKeys(v, x) for v in enumFromTo(V0(), verb)])  #490 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #491 (line in Coconut source)
    if TYPE_CHECKING:  #491 (line in Coconut source)
        _coconut_match_set_name_keys = _coconut_sentinel  #491 (line in Coconut source)
        keys = _coconut_sentinel  #491 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, SomeKeys):  #491 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is SomeKeys and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, SomeKeys, 'SomeKeys', 1)  #491 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #491 (line in Coconut source)
            _coconut_match_set_name_keys = _coconut_match_temp_27[0]  #491 (line in Coconut source)
            _coconut_case_match_check_2 = True  #491 (line in Coconut source)
    if _coconut_case_match_check_2:  #491 (line in Coconut source)
        keys = _coconut_match_set_name_keys  #491 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #491 (line in Coconut source)
        return _coconut_frozendict({k: v for k, v in toObject(x).items() if k in keys})  #491 (line in Coconut source)
    return _coconut_tail_call_of(toObject)(x)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(payloadObject)  #485 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def itemJson(verb: Verbosity, item: Item[T.Any]) -> Value:  #495 (line in Coconut source)
    """
    itemJson :: LogItem a => Verbosity -> Item a -> Value
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(toJSON)(fmap(_coconut_partial(payloadObject, verb), item))  #499 (line in Coconut source)


# Scribes:


#: type PermitFunc = forall a. Item a -> IO Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(itemJson)  #495 (line in Coconut source)


if TYPE_CHECKING:  #506 (line in Coconut source)
    PermitFunc = _coconut.TypeAliasType("PermitFunc", '_coconut.typing.Callable[[Item[T.Any]], IO[bool]]')  # type: _coconut.typing.TypeAlias  #506 (line in Coconut source)
else:  #506 (line in Coconut source)
    PermitFunc = _coconut_type_alias('PermitFunc', '_coconut.typing.Callable[[Item[T.Any]], IO[bool]]', _coconut.globals())  #506 (line in Coconut source)



@_coconut_tco  #509 (line in Coconut source)
def permitItem(severity: Severity, item: Item[T.Any]) -> IO[bool]:  #509 (line in Coconut source)
    """
    permitItem :: Monad m => Severity -> Item a -> m Bool
    -- permitItem$(InfoS()) is for a scribe that only gets what's at least that severe
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(item.itemSeverity >= severity)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permitItem)  #509 (line in Coconut source)


def permitAND(f: PermitFunc, g: PermitFunc) -> PermitFunc:  #517 (line in Coconut source)
    """
    permitAND :: PermitFunc -> PermitFunc -> PermitFunc
    """  #520 (line in Coconut source)
    return lambda item: (bind)(f(item), (lambda yes: g(item) if yes else IO.__pure__(False)))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permitAND)  #517 (line in Coconut source)


def permitOR(f: PermitFunc, g: PermitFunc) -> PermitFunc:  #524 (line in Coconut source)
    """
    permitOR :: PermitFunc -> PermitFunc -> PermitFunc
    """  #527 (line in Coconut source)
    return lambda item: (bind)(f(item), (lambda yes: IO.__pure__(True) if yes else g(item)))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permitOR)  #524 (line in Coconut source)


class Scribe(_coconut.NamedTuple("Scribe", [("liPush", '_coconut.typing.Callable[[Item[T.Any]], IO[T.Any]]'), ("scribeFinalizer", 'IO[T.Any]'), ("scribePermitItem", 'PermitFunc')])):  #531 (line in Coconut source)
    """
    data Scribe = Scribe { liPush :: forall a. LogItem a => Item a -> IO ()
                         , scribeFinalizer :: IO ()
                         , scribePermitItem :: PermitFunc }
    -- somewhere to log to. One scribe <> another logs to both
    """  #541 (line in Coconut source)

    __slots__ = ()  #531 (line in Coconut source)
    _coconut_is_data = True  #531 (line in Coconut source)
    __match_args__ = ('liPush', 'scribeFinalizer', 'scribePermitItem')  #531 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #531 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #531 (line in Coconut source)
    def __eq__(self, other):  #531 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #531 (line in Coconut source)
    def __hash__(self):  #531 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #531 (line in Coconut source)
    if not TYPE_CHECKING:  #531 (line in Coconut source)
        liPush: _coconut.typing.Callable[[Item[T.Any]], IO[T.Any]]  #531 (line in Coconut source)
        scribeFinalizer: IO[T.Any]  #531 (line in Coconut source)
        scribePermitItem: PermitFunc  #531 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #531 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #531 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #531 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #531 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #531 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (liPush, scribeFinalizer, scribePermitItem,) = _coconut.data_field_getters(3)  #531 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #531 (line in Coconut source)
    def __new__(cls,  #531 (line in Coconut source)
        liPush: _coconut.typing.Callable[[Item[T.Any]], IO[T.Any]],  #532 (line in Coconut source)
        scribeFinalizer: IO[T.Any],  #533 (line in Coconut source)
        scribePermitItem: PermitFunc=_coconut_partial(permitItem, DebugS())):  #534 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (liPush, scribeFinalizer, scribePermitItem))  #531 (line in Coconut source)
    if not TYPE_CHECKING:  #531 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #531 (line in Coconut source)
        _field_defaults = {"scribePermitItem": __new__.__defaults__[0]}  #531 (line in Coconut source)

    @staticmethod  #543 (line in Coconut source)
    def __mempty__() -> Scribe:  #544 (line in Coconut source)
        return Scribe(const(IO.__pure__(())), IO.__pure__(()))  #544 (line in Coconut source)


    def __mappend__(self, other: Scribe) -> Scribe:  #546 (line in Coconut source)
        return Scribe(  #546 (line in Coconut source)
            lambda item: (seqM)(_push_if_permitted(self, item), _push_if_permitted(other, item)),  #547 (line in Coconut source)
            (finally_)(self.scribeFinalizer, other.scribeFinalizer),  #548 (line in Coconut source)
            permitOR(self.scribePermitItem, other.scribePermitItem))  #549 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('liPush', 'scribeFinalizer', 'scribePermitItem'))  #546 (line in Coconut source)

@_coconut_tco  #553 (line in Coconut source)
def _push_if_permitted(scribe: Scribe, item: Item[T.Any]) -> IO[Unit]:  #553 (line in Coconut source)
    return _coconut_tail_call_of((bind))(scribe.scribePermitItem(item), (lambda yes: when(yes, scribe.liPush(item))))  #554 (line in Coconut source)


#: -- an item to log, or Nothing at the end
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push_if_permitted)  #553 (line in Coconut source)


class ScribeHandle(_coconut.NamedTuple("ScribeHandle", [("shScribe", 'Scribe'), ("shChan", 'TBQueue[Maybe[Item[T.Any]]]')])):  #558 (line in Coconut source)
    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ('shScribe', 'shChan')  #558 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        shScribe: Scribe  #558 (line in Coconut source)
        shChan: TBQueue[Maybe[Item[T.Any]]]  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shScribe, shChan,) = _coconut.data_field_getters(2)  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shScribe', 'shChan'))  #558 (line in Coconut source)


class ScribeSettings(_coconut.NamedTuple("ScribeSettings", [("scribeBufferSize", 'int')])):  #561 (line in Coconut source)
    """
    data ScribeSettings = ScribeSettings { _scribeBufferSize :: Int }
    -- how many items can wait for a scribe to be ready for them, past which more are thrown away
    """  #565 (line in Coconut source)


    #: defaultScribeSettings :: ScribeSettings
    __slots__ = ()  #561 (line in Coconut source)
    _coconut_is_data = True  #561 (line in Coconut source)
    __match_args__ = ('scribeBufferSize',)  #561 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #561 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #561 (line in Coconut source)
    def __eq__(self, other):  #561 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #561 (line in Coconut source)
    def __hash__(self):  #561 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #561 (line in Coconut source)
    if not TYPE_CHECKING:  #561 (line in Coconut source)
        scribeBufferSize: int  #561 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #561 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #561 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #561 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #561 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #561 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scribeBufferSize,) = _coconut.data_field_getters(1)  #561 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #561 (line in Coconut source)
    def __new__(cls, scribeBufferSize: int=4096):  #561 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (scribeBufferSize,))  #561 (line in Coconut source)
    if not TYPE_CHECKING:  #561 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #561 (line in Coconut source)
        _field_defaults = {"scribeBufferSize": __new__.__defaults__[0]}  #561 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scribeBufferSize',))  #561 (line in Coconut source)

defaultScribeSettings = ScribeSettings()  #569 (line in Coconut source)

scribeBufferSize: Lens = field("scribeBufferSize")  #571 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #571 (line in Coconut source)


class LogEnv(_coconut.NamedTuple("LogEnv", [("logEnvHost", 'str'), ("logEnvPid", 'int'), ("logEnvApp", 'Namespace'), ("logEnvEnv", 'Environment'), ("logEnvTimer", 'IO[UTCTime]'), ("logEnvScribes", 'T.Mapping[str, ScribeHandle]')])):  #574 (line in Coconut source)
    """
    data LogEnv = LogEnv { _logEnvHost :: HostName, _logEnvPid :: ProcessID, … }
    -- a program's scribes, and what's the same in everything that it logs. Its lenses have the same
    --  names as its fields
    """  #586 (line in Coconut source)


    __slots__ = ()  #574 (line in Coconut source)
    _coconut_is_data = True  #574 (line in Coconut source)
    __match_args__ = ('logEnvHost', 'logEnvPid', 'logEnvApp', 'logEnvEnv', 'logEnvTimer', 'logEnvScribes')  #574 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #574 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #574 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #574 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #574 (line in Coconut source)
    def __eq__(self, other):  #574 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #574 (line in Coconut source)
    def __hash__(self):  #574 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #574 (line in Coconut source)
    if not TYPE_CHECKING:  #574 (line in Coconut source)
        logEnvHost: str  #574 (line in Coconut source)
        logEnvPid: int  #574 (line in Coconut source)
        logEnvApp: Namespace  #574 (line in Coconut source)
        logEnvEnv: Environment  #574 (line in Coconut source)
        logEnvTimer: IO[UTCTime]  #574 (line in Coconut source)
        logEnvScribes: T.Mapping[str, ScribeHandle]  #574 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #574 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #574 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #574 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #574 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #574 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logEnvHost, logEnvPid, logEnvApp, logEnvEnv, logEnvTimer, logEnvScribes,) = _coconut.data_field_getters(6)  #574 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #574 (line in Coconut source)
    def __new__(cls,  #574 (line in Coconut source)
        logEnvHost: str,  #575 (line in Coconut source)
        logEnvPid: int,  #576 (line in Coconut source)
        logEnvApp: Namespace,  #577 (line in Coconut source)
        logEnvEnv: Environment,  #578 (line in Coconut source)
        logEnvTimer: IO[UTCTime],  #579 (line in Coconut source)
        logEnvScribes: T.Mapping[str, ScribeHandle]=_coconut_frozendict()):  #580 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (logEnvHost, logEnvPid, logEnvApp, logEnvEnv, logEnvTimer, logEnvScribes))  #574 (line in Coconut source)
    if not TYPE_CHECKING:  #574 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #574 (line in Coconut source)
        _field_defaults = {"logEnvScribes": __new__.__defaults__[0]}  #574 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logEnvHost', 'logEnvPid', 'logEnvApp', 'logEnvEnv', 'logEnvTimer', 'logEnvScribes'))  #574 (line in Coconut source)

logEnvHost: Lens = field("logEnvHost")  #589 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #589 (line in Coconut source)
logEnvPid: Lens = field("logEnvPid")  #590 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #590 (line in Coconut source)
logEnvApp: Lens = field("logEnvApp")  #591 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #591 (line in Coconut source)
logEnvEnv: Lens = field("logEnvEnv")  #592 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #592 (line in Coconut source)
logEnvTimer: Lens = field("logEnvTimer")  #593 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #593 (line in Coconut source)
logEnvScribes: Lens = field("logEnvScribes")  #594 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #594 (line in Coconut source)


@do  #597 (line in Coconut source)
@_coconut_lazy_annotated  #598 (line in Coconut source)
async def initLogEnv(app: Namespaced, env: Environment) -> IO[LogEnv]:  #598 (line in Coconut source)
    """
    initLogEnv :: Namespace -> Environment -> IO LogEnv
    -- for a program with this name, with no scribes yet
    """  #602 (line in Coconut source)
    host = await getHostName  #603 (line in Coconut source)
    timer = await mkAutoUpdate(  #604 (line in Coconut source)
        defaultUpdateSettings._replace(updateAction=getCurrentTime, updateFreq=1000))  #605 (line in Coconut source)
    return pure(  #607 (line in Coconut source)
        LogEnv(host, _os.getpid(), namespace(app), env, T.cast(IO[UTCTime], timer)))  #608 (line in Coconut source)



@do  #612 (line in Coconut source)
@_coconut_lazy_annotated  #613 (line in Coconut source)
async def registerScribe(  #613 (line in Coconut source)
    name: str,  #614 (line in Coconut source)
    scribe: Scribe,  #615 (line in Coconut source)
    settings: ScribeSettings,  #616 (line in Coconut source)
    env: LogEnv  #617 (line in Coconut source)
    ) -> IO[LogEnv]:  #618 (line in Coconut source)
    """
    registerScribe :: Text -> Scribe -> ScribeSettings -> LogEnv -> IO LogEnv
    -- starts a thread that gives a scribe what's logged (closeScribes ends it)
    """  #622 (line in Coconut source)
    queue = await newTBQueueIO(settings.scribeBufferSize)  #623 (line in Coconut source)
    worker = await async_((  #624 (line in Coconut source)
        seqM)(  #626 (line in Coconut source)
        ((bind)(myThreadId, _coconut_complex_partial(labelThread, {1: "Scribe worker (katip)"}, 2, ()))),  #625 (line in Coconut source)
        _work(scribe, queue)))  #626 (line in Coconut source)
    finish = (  #628 (line in Coconut source)
        (seqM)(  #631 (line in Coconut source)
        (seqM)(  #630 (line in Coconut source)
        atomically(writeTBQueue(queue, nothing)),  #629 (line in Coconut source)
        void(waitCatch(worker))),  #630 (line in Coconut source)
        scribe.scribeFinalizer))  #631 (line in Coconut source)
    handle = ScribeHandle(scribe._replace(scribeFinalizer=finish), queue)  #633 (line in Coconut source)
    return pure(env._replace(logEnvScribes=_coconut_frozendict({**env.logEnvScribes, name: handle})))  #634 (line in Coconut source)



@_coconut_tco  #637 (line in Coconut source)
def _work(scribe: Scribe, queue: TBQueue[Maybe[Item[T.Any]]]) -> IO[Unit]:  #637 (line in Coconut source)
    """Logs what's in a queue until it's Nothing."""  #638 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(readTBQueue(queue)), _coconut_lambda_partial(maybe,  #639 (line in Coconut source)
        IO.__pure__(()), lambda item: (seqM)(tryAny(scribe.liPush(item)), _work(scribe, queue))))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work)  #637 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def unregisterScribe(name: str, env: LogEnv) -> LogEnv:  #644 (line in Coconut source)
    """
    unregisterScribe :: Text -> LogEnv -> LogEnv
    -- without a scribe, which isn't closed
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(env._replace)(  #649 (line in Coconut source)
        logEnvScribes=_coconut_frozendict({k: v for k, v in env.logEnvScribes.items() if k != name}))  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unregisterScribe)  #644 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def clearScribes(env: LogEnv) -> LogEnv:  #654 (line in Coconut source)
    """
    clearScribes :: LogEnv -> LogEnv
    -- without any scribes, which aren't closed
    """  #658 (line in Coconut source)
    return _coconut_tail_call_of(env._replace)(logEnvScribes=_coconut_frozendict())  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearScribes)  #654 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def closeScribe(name: str, env: LogEnv) -> IO[LogEnv]:  #662 (line in Coconut source)
    """
    closeScribe :: Text -> LogEnv -> IO LogEnv
    -- waits for a scribe to log everything that it has, and then finishes with it
    """  #666 (line in Coconut source)
    return _coconut_tail_call_of((  #667 (line in Coconut source)
        _finalizer(env.logEnvScribes[name]) if name in env.logEnvScribes  #668 (line in Coconut source)
        else IO.__pure__(())  #669 (line in Coconut source)
        ).__fmap__)(lambda _: unregisterScribe(name, env))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeScribe)  #662 (line in Coconut source)


def _finalizer(handle: ScribeHandle) -> IO[T.Any]:  #673 (line in Coconut source)
    return handle.shScribe.scribeFinalizer  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finalizer)  #673 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def closeScribes(env: LogEnv) -> IO[LogEnv]:  #676 (line in Coconut source)
    """
    closeScribes :: LogEnv -> IO LogEnv
    -- closeScribe for each of them, even if one throws an exception (the first one of which is
    --  thrown again after that)
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(reduce(  #682 (line in Coconut source)
        lambda rest, name: (finally_)(_finalizer(env.logEnvScribes[name]), rest),  #683 (line in Coconut source)
        sorted(env.logEnvScribes, reverse=True),  #684 (line in Coconut source)
        IO.__pure__(())  #685 (line in Coconut source)
        ).__fmap__)(lambda _: clearScribes(env))  #686 (line in Coconut source)


# Monads that can log:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeScribes)  #676 (line in Coconut source)


class Katip(T.Protocol):  #692 (line in Coconut source)
    """
    class MonadIO m => Katip m where
        getLogEnv :: m LogEnv
        localLogEnv :: (LogEnv -> LogEnv) -> m a -> m a
    -- a transformer without the methods uses its inner monad's
    """  #698 (line in Coconut source)
    @staticmethod  #699 (line in Coconut source)
    def __getLogEnv__() -> T.Any:  #700 (line in Coconut source)
        ...  #700 (line in Coconut source)


    def __localLogEnv__(self, func: _coconut.typing.Callable[[LogEnv], LogEnv], /) -> T.Any:  #702 (line in Coconut source)
        ...  #702 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #702 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #702 (line in Coconut source)

if TYPE_CHECKING:  #705 (line in Coconut source)
    @_coconut_tco  #705 (line in Coconut source)
    def _get_at(cls_name: str, name: str, example: T.Any) -> T.Any:  #705 (line in Coconut source)
        """A class's action with this name, in the monad that example is in."""  #705 (line in Coconut source)

        _coconut_case_example_0 = example  #708 (line in Coconut source)
        if (defines)(_coconut_case_example_0, f"__{name}__"):  #708 (line in Coconut source)
            return method(  #708 (line in Coconut source)
                _coconut_case_example_0, f"__{name}__"  #709 (line in Coconut source)
                )()  #710 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #711 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #711 (line in Coconut source)
            return method(  #711 (line in Coconut source)
                _coconut_case_example_1, "__lift__"  #712 (line in Coconut source)
                )(_getting(cls_name, name))  #713 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #714 (line in Coconut source)
        return noInstance(cls_name, _coconut_case_example_2)  #714 (line in Coconut source)


else:  #705 (line in Coconut source)
    @_coconut_tco  #705 (line in Coconut source)
    @_coconut_match_params('0 cls_name, name, example', {"cls_name": 'str', "name": 'str', "example": 'T.Any', "return": 'T.Any'})  #705 (line in Coconut source)
    def _get_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #705 (line in Coconut source)
        """A class's action with this name, in the monad that example is in."""  #705 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #705 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #705 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #705 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #705 (line in Coconut source)
        if not _coconut_match_check_7:  #708 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #708 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #708 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #708 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #708 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_28  #708 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_29  #708 (line in Coconut source)
                if not _coconut_match_kwargs:  #708 (line in Coconut source)
                    _coconut_match_check_7 = True  #708 (line in Coconut source)
            if _coconut_match_check_7:  #708 (line in Coconut source)
                name = _coconut_match_set_name_name  #708 (line in Coconut source)
                example = _coconut_match_set_name_example  #708 (line in Coconut source)
                if (defines)(example, f"__{name}__"):  #708 (line in Coconut source)

                    return _coconut_tail_call_of(method(  #708 (line in Coconut source)
                        example, f"__{name}__"))()  #709 (line in Coconut source)
                else:  #708 (line in Coconut source)
                    _coconut_match_check_7 = False  #708 (line in Coconut source)

        if not _coconut_match_check_7:  #711 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #711 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cls_name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #711 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cls_name")  #711 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #711 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #711 (line in Coconut source)
                _coconut_match_set_name_cls_name = _coconut_match_temp_30  #711 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_31  #711 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_32  #711 (line in Coconut source)
                if not _coconut_match_kwargs:  #711 (line in Coconut source)
                    _coconut_match_check_7 = True  #711 (line in Coconut source)
            if _coconut_match_check_7:  #711 (line in Coconut source)
                cls_name = _coconut_match_set_name_cls_name  #711 (line in Coconut source)
                name = _coconut_match_set_name_name  #711 (line in Coconut source)
                example = _coconut_match_set_name_example  #711 (line in Coconut source)
                if (defines)(example, "__lift__"):  #711 (line in Coconut source)

                    return _coconut_tail_call_of(method(  #711 (line in Coconut source)
                        example, "__lift__")  #712 (line in Coconut source)
                        )(_getting(cls_name, name))  #713 (line in Coconut source)
                else:  #711 (line in Coconut source)
                    _coconut_match_check_7 = False  #711 (line in Coconut source)

        if not _coconut_match_check_7:  #714 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #714 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("cls_name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #714 (line in Coconut source)
                _coconut_match_set_name_cls_name = _coconut_match_args[0]  #714 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #714 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_33  #714 (line in Coconut source)
                if not _coconut_match_kwargs:  #714 (line in Coconut source)
                    _coconut_match_check_7 = True  #714 (line in Coconut source)
            if _coconut_match_check_7:  #714 (line in Coconut source)
                cls_name = _coconut_match_set_name_cls_name  #714 (line in Coconut source)
                example = _coconut_match_set_name_example  #714 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)(cls_name, example)  #714 (line in Coconut source)



        if _coconut_match_check_7 is False:  #705 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get_at', _coconut_match_args, _coconut_match_kwargs)  #705 (line in Coconut source)




@_coconut_tco  #717 (line in Coconut source)
def _getting(cls_name: str, name: str) -> T.Any:  #717 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(name, _coconut_partial(_get_at, cls_name, name))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_getting)  #717 (line in Coconut source)


if TYPE_CHECKING:  #720 (line in Coconut source)
    @_coconut_tco  #720 (line in Coconut source)
    def _locally(cls_name: str, name: str, func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #720 (line in Coconut source)
        """What a class's method with this name does to an action."""  #720 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(Pure, _coconut.typing.cast(Pure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #723 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #723 (line in Coconut source)
            _coconut_case_m_0 = m  #723 (line in Coconut source)
            return _coconut_case_m_0  #723 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_3):  #724 (line in Coconut source)
            _coconut_case_m_1 = m  #724 (line in Coconut source)
            return Deferred(  #724 (line in Coconut source)
                _coconut_case_m_1, _coconut_partial(_locally, cls_name, name, func))  #725 (line in Coconut source)
        _coconut_case_m_2 = m  #727 (line in Coconut source)
        if (defines)(_coconut_case_m_2, f"__{name}__"):  #727 (line in Coconut source)
            return method(_coconut_case_m_2, f"__{name}__")(func)  #727 (line in Coconut source)
        _coconut_case_m_3 = _coconut_sentinel  #728 (line in Coconut source)
        if (defines)(_coconut_case_m_3, "__controlT__"):  #728 (line in Coconut source)
            return _lift_op(  #728 (line in Coconut source)
                _coconut_case_m_3, _coconut_partial(_locally, cls_name, name, func), _coconut_case_m_3)  #729 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_4):  #731 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #731 (line in Coconut source)
            return _locally(  #731 (line in Coconut source)
                cls_name, name, func, _coconut_case_m_4.generalize())  #732 (line in Coconut source)
        _coconut_case_m_5 = _coconut_sentinel  #734 (line in Coconut source)
        return noInstance(cls_name, _coconut_case_m_5)  #734 (line in Coconut source)


#: getLogEnv :: Katip m => m LogEnv
else:  #720 (line in Coconut source)
    @_coconut_tco  #720 (line in Coconut source)
    @_coconut_match_params('0 cls_name, name, func, m', {"cls_name": 'str', "name": 'str', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "m": 'T.Any', "return": 'T.Any'})  #720 (line in Coconut source)
    def _locally(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #720 (line in Coconut source)
        """What a class's method with this name does to an action."""  #720 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #720 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #720 (line in Coconut source)
        while True:  #720 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #720 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #720 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #720 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #720 (line in Coconut source)
            if not _coconut_match_check_8:  #723 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #723 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("m" in _coconut_match_kwargs)):  #723 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m")  #723 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, Pure):  #723 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_34  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_8 = True  #723 (line in Coconut source)
                if _coconut_match_check_8:  #723 (line in Coconut source)
                    m = _coconut_match_set_name_m  #723 (line in Coconut source)

                    return m  #723 (line in Coconut source)

            if not _coconut_match_check_8:  #724 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #724 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("cls_name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("m" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cls_name")  #724 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #724 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #724 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m")  #724 (line in Coconut source)
                    _coconut_match_set_name_cls_name = _coconut_match_temp_35  #724 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_36  #724 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_37  #724 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_38, Polymorphic):  #724 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_38  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_8 = True  #724 (line in Coconut source)
                if _coconut_match_check_8:  #724 (line in Coconut source)
                    cls_name = _coconut_match_set_name_cls_name  #724 (line in Coconut source)
                    name = _coconut_match_set_name_name  #724 (line in Coconut source)
                    func = _coconut_match_set_name_func  #724 (line in Coconut source)
                    m = _coconut_match_set_name_m  #724 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(  #724 (line in Coconut source)
                        m, _coconut_partial(_locally, cls_name, name, func))  #725 (line in Coconut source)

            if not _coconut_match_check_8:  #727 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #727 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("m" in _coconut_match_kwargs)):  #727 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #727 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #727 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m")  #727 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_39  #727 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #727 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_41  #727 (line in Coconut source)
                    if not _coconut_match_kwargs:  #727 (line in Coconut source)
                        _coconut_match_check_8 = True  #727 (line in Coconut source)
                if _coconut_match_check_8:  #727 (line in Coconut source)
                    name = _coconut_match_set_name_name  #727 (line in Coconut source)
                    func = _coconut_match_set_name_func  #727 (line in Coconut source)
                    m = _coconut_match_set_name_m  #727 (line in Coconut source)
                    if (defines)(m, f"__{name}__"):  #727 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, f"__{name}__"))(func)  #727 (line in Coconut source)
                    else:  #727 (line in Coconut source)
                        _coconut_match_check_8 = False  #727 (line in Coconut source)

            if not _coconut_match_check_8:  #728 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #728 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("cls_name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("m" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cls_name")  #728 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #728 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #728 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m")  #728 (line in Coconut source)
                    _coconut_match_set_name_cls_name = _coconut_match_temp_42  #728 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_43  #728 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_44  #728 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_45  #728 (line in Coconut source)
                    if not _coconut_match_kwargs:  #728 (line in Coconut source)
                        _coconut_match_check_8 = True  #728 (line in Coconut source)
                if _coconut_match_check_8:  #728 (line in Coconut source)
                    cls_name = _coconut_match_set_name_cls_name  #728 (line in Coconut source)
                    name = _coconut_match_set_name_name  #728 (line in Coconut source)
                    func = _coconut_match_set_name_func  #728 (line in Coconut source)
                    m = _coconut_match_set_name_m  #728 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #728 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_op)(  #728 (line in Coconut source)
                            m, _coconut_partial(_locally, cls_name, name, func), m)  #729 (line in Coconut source)
                    else:  #728 (line in Coconut source)
                        _coconut_match_check_8 = False  #728 (line in Coconut source)

            if not _coconut_match_check_8:  #731 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #731 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("cls_name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("m" in _coconut_match_kwargs)):  #731 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cls_name")  #731 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #731 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("func")  #731 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m")  #731 (line in Coconut source)
                    _coconut_match_set_name_cls_name = _coconut_match_temp_46  #731 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_47  #731 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_48  #731 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_49, Generalizable):  #731 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_49  #731 (line in Coconut source)
                        if not _coconut_match_kwargs:  #731 (line in Coconut source)
                            _coconut_match_check_8 = True  #731 (line in Coconut source)
                if _coconut_match_check_8:  #731 (line in Coconut source)
                    cls_name = _coconut_match_set_name_cls_name  #731 (line in Coconut source)
                    name = _coconut_match_set_name_name  #731 (line in Coconut source)
                    func = _coconut_match_set_name_func  #731 (line in Coconut source)
                    m = _coconut_match_set_name_m  #731 (line in Coconut source)

                    try:  #731 (line in Coconut source)
                        _coconut_tre_check_0 = _locally is _coconut_recursive_func_0  #731 (line in Coconut source)
                    except _coconut.NameError:  #731 (line in Coconut source)
                        _coconut_tre_check_0 = False  #731 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #731 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #731 (line in Coconut source)
                            cls_name, name, func, m.generalize())  #732 (line in Coconut source)
                        continue  #731 (line in Coconut source)
                    else:  #731 (line in Coconut source)
                        return _coconut_tail_call_of(_locally)(  #731 (line in Coconut source)
                            cls_name, name, func, m.generalize())  #732 (line in Coconut source)


            if not _coconut_match_check_8:  #734 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #734 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("cls_name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("m" in _coconut_match_kwargs)):  #734 (line in Coconut source)
                    _coconut_match_set_name_cls_name = _coconut_match_args[0]  #734 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m")  #734 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_50  #734 (line in Coconut source)
                    if not _coconut_match_kwargs:  #734 (line in Coconut source)
                        _coconut_match_check_8 = True  #734 (line in Coconut source)
                if _coconut_match_check_8:  #734 (line in Coconut source)
                    cls_name = _coconut_match_set_name_cls_name  #734 (line in Coconut source)
                    m = _coconut_match_set_name_m  #734 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)(cls_name, m)  #734 (line in Coconut source)




            if _coconut_match_check_8 is False:  #720 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _locally', _coconut_match_args, _coconut_match_kwargs)  #720 (line in Coconut source)
            return None  #720 (line in Coconut source)

    _coconut_recursive_func_0 = _locally  #720 (line in Coconut source)



getLogEnv: T.Any = _getting("Katip", "getLogEnv")  #738 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #738 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def localLogEnv(func: _coconut.typing.Callable[[LogEnv], LogEnv], m: T.Any) -> T.Any:  #741 (line in Coconut source)
    """
    localLogEnv :: Katip m => (LogEnv -> LogEnv) -> m a -> m a
    """  #744 (line in Coconut source)
    return _coconut_tail_call_of(_locally)("Katip", "localLogEnv", func, m)  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localLogEnv)  #741 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def katipNoLogging(m: T.Any) -> T.Any:  #748 (line in Coconut source)
    """
    katipNoLogging :: Katip m => m a -> m a
    -- m, with nothing that it logs going anywhere
    """  #752 (line in Coconut source)
    return _coconut_tail_call_of(localLogEnv)(clearScribes, m)  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(katipNoLogging)  #748 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #756 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #756 (line in Coconut source)
if TYPE_CHECKING:  #756 (line in Coconut source)
    class _coconut_data_fields_KatipT(_coconut.typing.Tuple['ReaderT[LogEnv, _coconut_typevar_M_0, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #756 (line in Coconut source)
        __match_args__ = ('unKatipT',)  #756 (line in Coconut source)
        def __new__(cls, unKatipT: 'ReaderT[LogEnv, _coconut_typevar_M_0, _coconut_typevar_A_1]'):  #756 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #756 (line in Coconut source)
        @_coconut.property  #756 (line in Coconut source)
        def unKatipT(self) -> 'ReaderT[LogEnv, _coconut_typevar_M_0, _coconut_typevar_A_1]':  #756 (line in Coconut source)
            raise _coconut.NotImplementedError()  #756 (line in Coconut source)
else:  #756 (line in Coconut source)
    class _coconut_data_fields_KatipT(_coconut.NamedTuple("KatipT", [("unKatipT", 'ReaderT[LogEnv, _coconut_typevar_M_0, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #756 (line in Coconut source)
        __slots__ = ()  #756 (line in Coconut source)
class KatipT(_coconut_data_fields_KatipT[_coconut_typevar_M_0, _coconut_typevar_A_1], TransNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_1]):  #756 (line in Coconut source)
    """
    newtype KatipT m a = KatipT { unKatipT :: ReaderT LogEnv m a }
    -- a monad that can log, with nothing beside a message but what each function is given
    """  #760 (line in Coconut source)

    __slots__ = ()  #756 (line in Coconut source)
    _coconut_is_data = True  #756 (line in Coconut source)
    __match_args__ = ('unKatipT',)  #756 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #756 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #756 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #756 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #756 (line in Coconut source)
    def __eq__(self, other):  #756 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #756 (line in Coconut source)
    def __hash__(self):  #756 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #756 (line in Coconut source)
    if not TYPE_CHECKING:  #756 (line in Coconut source)
        unKatipT: ReaderT[LogEnv, _coconut_typevar_M_0, _coconut_typevar_A_1]  #756 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #756 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #756 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #756 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #756 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #756 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unKatipT,) = _coconut.data_field_getters(1)  #756 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #756 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #756 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #756 (line in Coconut source)
        __iter_getitem__ = None  #756 (line in Coconut source)

    @staticmethod  #762 (line in Coconut source)
    def __getLogEnv__() -> KatipT:  #763 (line in Coconut source)
        return KatipT(asks(ident))  #763 (line in Coconut source)


    def __localLogEnv__(self, func: _coconut.typing.Callable[[LogEnv], LogEnv]) -> KatipT[_coconut_typevar_M_0, _coconut_typevar_A_1]:  #765 (line in Coconut source)
        return KatipT(  #765 (line in Coconut source)
            local(func, self.unKatipT))  #766 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unKatipT',))  #765 (line in Coconut source)

@_coconut_tco  #770 (line in Coconut source)
def runKatipT(env: LogEnv, m: T.Any) -> T.Any:  #770 (line in Coconut source)
    """
    runKatipT :: LogEnv -> KatipT m a -> m a
    """  #773 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(KatipT.resolve(m).unKatipT, env)  #774 (line in Coconut source)


# Logging:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runKatipT)  #770 (line in Coconut source)


@_coconut_tco  #780 (line in Coconut source)
def logItem(  #780 (line in Coconut source)
    payload: T.Any,  #781 (line in Coconut source)
    ns: Namespaced,  #782 (line in Coconut source)
    loc: Maybe[Loc],  #783 (line in Coconut source)
    severity: Severity,  #784 (line in Coconut source)
    msg: LogStr  #785 (line in Coconut source)
    ) -> T.Any:  #786 (line in Coconut source)
    """
    logItem :: (Applicative m, LogItem a, Katip m) => a -> Namespace -> Maybe Loc -> Severity -> LogStr -> m ()
    """  #789 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLogEnv, (lambda env: liftIO((bind)(env.logEnvTimer, (lambda time: _send(env, Item(  #790 (line in Coconut source)
        env.logEnvApp,  #791 (line in Coconut source)
        env.logEnvEnv,  #792 (line in Coconut source)
        severity,  #793 (line in Coconut source)
        str(_threading.get_native_id()),  #794 (line in Coconut source)
        env.logEnvHost,  #795 (line in Coconut source)
        env.logEnvPid,  #796 (line in Coconut source)
        payload,  #797 (line in Coconut source)
        msg,  #798 (line in Coconut source)
        time,  #799 (line in Coconut source)
        env.logEnvApp.__mappend__(namespace(ns)),  #800 (line in Coconut source)
        loc)))))))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logItem)  #780 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def logKatipItem(item: Item[T.Any]) -> T.Any:  #805 (line in Coconut source)
    """
    logKatipItem :: (Applicative m, LogItem a, Katip m) => Item a -> m ()
    -- logs an item just as it is
    """  #809 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLogEnv, (lambda env: liftIO(_send(env, item))))  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logKatipItem)  #805 (line in Coconut source)


@_coconut_tco  #813 (line in Coconut source)
def _send(env: LogEnv, item: Item[T.Any]) -> IO[Unit]:  #813 (line in Coconut source)
    """Gives an item to each scribe that permits it, unless it's too far behind."""  #814 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(mapM_(  #815 (line in Coconut source)
        lambda handle: (bind)(handle.shScribe.scribePermitItem(item),  #816 (line in Coconut source)
            (lambda yes: when(yes, atomically(_offer(handle.shChan, item))))),  #817 (line in Coconut source)
        [*env.logEnvScribes.values(),]),  #819 (line in Coconut source)
        IO.__pure__(()))  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #813 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def _offer(queue: TBQueue[T.Any], item: T.Any) -> STM[Unit]:  #823 (line in Coconut source)
    return _coconut_tail_call_of((bind))(isFullTBQueue(queue), (lambda full: when(not full, writeTBQueue(queue, Just(item)))))  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offer)  #823 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def logF(payload: T.Any, ns: Namespaced, severity: Severity, msg: LogStr) -> T.Any:  #827 (line in Coconut source)
    """
    logF :: (Applicative m, LogItem a, Katip m) => a -> Namespace -> Severity -> LogStr -> m ()
    -- logs a message with something else, such as sl("user", 3)
    """  #831 (line in Coconut source)
    return _coconut_tail_call_of(logItem)(payload, ns, nothing, severity, msg)  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logF)  #827 (line in Coconut source)


@_coconut_tco  #835 (line in Coconut source)
def logMsg(ns: Namespaced, severity: Severity, msg: LogStr) -> T.Any:  #835 (line in Coconut source)
    """
    logMsg :: (Applicative m, Katip m) => Namespace -> Severity -> LogStr -> m ()
    """  #838 (line in Coconut source)
    return _coconut_tail_call_of(logF)((), ns, severity, msg)  #839 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logMsg)  #835 (line in Coconut source)


@_coconut_tco  #842 (line in Coconut source)
def logLoc(payload: T.Any, ns: Namespaced, severity: Severity, msg: LogStr) -> T.Any:  #842 (line in Coconut source)
    """
    logLoc :: (Applicative m, LogItem a, Katip m, HasCallStack) => a -> Namespace -> Severity -> LogStr -> m ()
    -- logF, with where it was called (as Haskell's logT, which is Template Haskell)
    """  #846 (line in Coconut source)
    return _coconut_tail_call_of(logItem)(payload, ns, getLoc(), severity, msg)  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logLoc)  #842 (line in Coconut source)


logT = logLoc  #850 (line in Coconut source)


def _exception_message(e: BaseException) -> LogStr:  #853 (line in Coconut source)
    return ("An exception has occurred: " + showLS(e))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exception_message)  #853 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def logException(  #858 (line in Coconut source)
    payload: T.Any,  #859 (line in Coconut source)
    ns: Namespaced,  #860 (line in Coconut source)
    severity: Severity,  #861 (line in Coconut source)
    action: T.Any  #862 (line in Coconut source)
    ) -> T.Any:  #863 (line in Coconut source)
    """
    logException :: (Katip m, LogItem a, MonadCatch m, Applicative m) => a -> Namespace -> Severity -> m b -> m b
    -- if an action throws an exception, logs that before it goes on
    """  #867 (line in Coconut source)
    return _coconut_tail_call_of((catchAny))(action,  #868 (line in Coconut source)
        (lambda e: (seqM)(logF(payload, ns, severity, _exception_message(e)), throwM(e))))  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logException)  #858 (line in Coconut source)


__all__ = [  #873 (line in Coconut source)
    "itemApp",  #874 (line in Coconut source)
    "itemEnv",  #875 (line in Coconut source)
    "itemSeverity",  #876 (line in Coconut source)
    "itemThread",  #877 (line in Coconut source)
    "itemHost",  #878 (line in Coconut source)
    "itemProcess",  #879 (line in Coconut source)
    "itemPayload",  #880 (line in Coconut source)
    "itemMessage",  #881 (line in Coconut source)
    "itemTime",  #882 (line in Coconut source)
    "itemNamespace",  #883 (line in Coconut source)
    "itemLoc",  #884 (line in Coconut source)
    "logEnvHost",  #885 (line in Coconut source)
    "logEnvPid",  #886 (line in Coconut source)
    "logEnvApp",  #887 (line in Coconut source)
    "logEnvEnv",  #888 (line in Coconut source)
    "logEnvTimer",  #889 (line in Coconut source)
    "logEnvScribes",  #890 (line in Coconut source)
    "scribeBufferSize",  #891 (line in Coconut source)
    "defaultScribeSettings",  #892 (line in Coconut source)
    "getLogEnv",  #893 (line in Coconut source)
    "logT",  #894 (line in Coconut source)
    "logStr",  #895 (line in Coconut source)
    "initLogEnv",  #896 (line in Coconut source)
    "registerScribe",  #897 (line in Coconut source)
    "Namespace",  #898 (line in Coconut source)
    "Namespaced",  #899 (line in Coconut source)
    "namespace",  #900 (line in Coconut source)
    "intercalateNs",  #901 (line in Coconut source)
    "Environment",  #902 (line in Coconut source)
    "ThreadIdText",  #903 (line in Coconut source)
    "LogStr",  #904 (line in Coconut source)
    "Severity",  #905 (line in Coconut source)
    "DebugS",  #906 (line in Coconut source)
    "InfoS",  #907 (line in Coconut source)
    "NoticeS",  #908 (line in Coconut source)
    "WarningS",  #909 (line in Coconut source)
    "ErrorS",  #910 (line in Coconut source)
    "CriticalS",  #911 (line in Coconut source)
    "AlertS",  #912 (line in Coconut source)
    "EmergencyS",  #913 (line in Coconut source)
    "Verbosity",  #914 (line in Coconut source)
    "V0",  #915 (line in Coconut source)
    "V1",  #916 (line in Coconut source)
    "V2",  #917 (line in Coconut source)
    "V3",  #918 (line in Coconut source)
    "renderSeverity",  #919 (line in Coconut source)
    "textToSeverity",  #920 (line in Coconut source)
    "ls",  #921 (line in Coconut source)
    "showLS",  #922 (line in Coconut source)
    "Loc",  #923 (line in Coconut source)
    "getLoc",  #924 (line in Coconut source)
    "locationToString",  #925 (line in Coconut source)
    "processIDToText",  #926 (line in Coconut source)
    "textToProcessID",  #927 (line in Coconut source)
    "Item",  #928 (line in Coconut source)
    "PayloadSelection",  #929 (line in Coconut source)
    "AllKeys",  #930 (line in Coconut source)
    "SomeKeys",  #931 (line in Coconut source)
    "equivalentPayloadSelection",  #932 (line in Coconut source)
    "toObject",  #933 (line in Coconut source)
    "payloadKeys",  #934 (line in Coconut source)
    "SimpleLogPayload",  #935 (line in Coconut source)
    "sl",  #936 (line in Coconut source)
    "payloadObject",  #937 (line in Coconut source)
    "itemJson",  #938 (line in Coconut source)
    "PermitFunc",  #939 (line in Coconut source)
    "permitItem",  #940 (line in Coconut source)
    "permitAND",  #941 (line in Coconut source)
    "permitOR",  #942 (line in Coconut source)
    "Scribe",  #943 (line in Coconut source)
    "ScribeHandle",  #944 (line in Coconut source)
    "ScribeSettings",  #945 (line in Coconut source)
    "LogEnv",  #946 (line in Coconut source)
    "unregisterScribe",  #947 (line in Coconut source)
    "clearScribes",  #948 (line in Coconut source)
    "closeScribe",  #949 (line in Coconut source)
    "closeScribes",  #950 (line in Coconut source)
    "Katip",  #951 (line in Coconut source)
    "localLogEnv",  #952 (line in Coconut source)
    "katipNoLogging",  #953 (line in Coconut source)
    "KatipT",  #954 (line in Coconut source)
    "runKatipT",  #955 (line in Coconut source)
    "logItem",  #956 (line in Coconut source)
    "logKatipItem",  #957 (line in Coconut source)
    "logF",  #958 (line in Coconut source)
    "logMsg",  #959 (line in Coconut source)
    "logLoc",  #960 (line in Coconut source)
    "logException"]  #961 (line in Coconut source)
