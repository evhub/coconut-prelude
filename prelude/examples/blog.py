#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbea311ec

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/blog.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The front page of a blog, whose parts each ask the database for what they need,
as if that cost nothing. Haxl finds out what can be asked for together, and
asks for it only once, so all of the page takes four queries, however many
posts there are.

    python -m prelude.examples.blog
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #13 (line in Coconut source)
from prelude.Control.Applicative import liftA3  #14 (line in Coconut source)
from prelude.Database.SQLite.Simple import Connection  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple import Only  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple import execute_  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple import executeMany  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple import query  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple import query_  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #15 (line in Coconut source)
from prelude.Haxl.Core import BlockedFetch  #18 (line in Coconut source)
from prelude.Haxl.Core import DataSource  #18 (line in Coconut source)
from prelude.Haxl.Core import Env  #18 (line in Coconut source)
from prelude.Haxl.Core import Flags  #18 (line in Coconut source)
from prelude.Haxl.Core import NotFound  #18 (line in Coconut source)
from prelude.Haxl.Core import PerformFetch  #18 (line in Coconut source)
from prelude.Haxl.Core import ReportFetchStats  #18 (line in Coconut source)
from prelude.Haxl.Core import SyncFetch  #18 (line in Coconut source)
from prelude.Haxl.Core import defaultReportFlags  #18 (line in Coconut source)
from prelude.Haxl.Core import except_  #18 (line in Coconut source)
from prelude.Haxl.Core import initEnv  #18 (line in Coconut source)
from prelude.Haxl.Core import ppStats  #18 (line in Coconut source)
from prelude.Haxl.Core import putResult  #18 (line in Coconut source)
from prelude.Haxl.Core import runHaxl  #18 (line in Coconut source)
from prelude.Haxl.Core import setReportFlag  #18 (line in Coconut source)
from prelude.Haxl.Core import stateEmpty  #18 (line in Coconut source)
from prelude.Haxl.Core import stateSet  #18 (line in Coconut source)
from prelude.Haxl.Prelude import GenHaxl  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #24 (line in Coconut source)
from prelude.Data.List import sortOn  #25 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #26 (line in Coconut source)
from prelude.System.IO import stderr  #26 (line in Coconut source)
from prelude.Lucid import Html  #27 (line in Coconut source)
from prelude.Lucid import article_  #27 (line in Coconut source)
from prelude.Lucid import body_  #27 (line in Coconut source)
from prelude.Lucid import div_  #27 (line in Coconut source)
from prelude.Lucid import doctypehtml_  #27 (line in Coconut source)
from prelude.Lucid import h1_  #27 (line in Coconut source)
from prelude.Lucid import h2_  #27 (line in Coconut source)
from prelude.Lucid import li_  #27 (line in Coconut source)
from prelude.Lucid import p_  #27 (line in Coconut source)
from prelude.Lucid import renderText  #27 (line in Coconut source)
from prelude.Lucid import title_  #27 (line in Coconut source)
from prelude.Lucid import toHtml  #27 (line in Coconut source)
from prelude.Lucid import ul_  #27 (line in Coconut source)

# Requests:


class Info(_coconut.NamedTuple("Info", [("title", 'str'), ("day", 'str'), ("topic", 'str')])):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('title', 'day', 'topic')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        title: str  #35 (line in Coconut source)
        day: str  #35 (line in Coconut source)
        topic: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, day, topic,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'day', 'topic'))  #35 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #38 (line in Coconut source)
class BlogReq(DataSource[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
    """What there is to ask about a blog."""  #39 (line in Coconut source)

    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __fetch__(conn: Connection, flags: Flags, user: T.Any) -> PerformFetch:  #42 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(_coconut_partial(fetchAll, conn))  #43 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #43 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #46 (line in Coconut source)
class PostIds(_coconut.collections.namedtuple("PostIds", ()), BlogReq[_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0]]):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #46 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #46 (line in Coconut source)
        __iter_getitem__ = None  #46 (line in Coconut source)

class InfoOf(_coconut.NamedTuple("InfoOf", [("post", 'int')]), BlogReq[Info]):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('post',)  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        post: int  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (post,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #47 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #47 (line in Coconut source)
        __iter_getitem__ = None  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('post',))  #47 (line in Coconut source)
class BodyOf(_coconut.NamedTuple("BodyOf", [("post", 'int')]), BlogReq[str]):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('post',)  #48 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        post: int  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (post,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #48 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #48 (line in Coconut source)
        __iter_getitem__ = None  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('post',))  #48 (line in Coconut source)
class ViewsOf(_coconut.NamedTuple("ViewsOf", [("post", 'int')]), BlogReq[int]):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('post',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        post: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (post,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('post',))  #49 (line in Coconut source)


#: what to ask the database for each type of request about a post, and what the answer means
QUERIES: dict[type, (_coconut.typing.Tuple[str, T.Any])] = {  #53 (line in Coconut source)
    InfoOf: ("SELECT id, title, day, topic FROM posts WHERE id IN", Info),  #54 (line in Coconut source)
    BodyOf: ("SELECT id, body FROM posts WHERE id IN", str),  #55 (line in Coconut source)
    ViewsOf: ("SELECT post, count(*) FROM views GROUP BY post HAVING post IN", int)}  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def fetchAll(conn: Connection, fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]]) -> IO[Unit]:  #60 (line in Coconut source)
    """One query for all of the requests of each type."""  #61 (line in Coconut source)
    return _coconut_tail_call_of(sequence_)(  #62 (line in Coconut source)
        (fetchType(conn, tp, fs)  #63 (line in Coconut source)
        for tp, fs in collectby(lambda f: type(f.req), fetches).items()))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetchAll)  #60 (line in Coconut source)


@do  #68 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
async def fetchType(  #69 (line in Coconut source)
    conn: Connection,  #70 (line in Coconut source)
    tp: type,  #71 (line in Coconut source)
    fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]]  #72 (line in Coconut source)
    ) -> IO[Unit]:  #73 (line in Coconut source)
    if tp is PostIds:  #74 (line in Coconut source)
        ids: _coconut.typing.Sequence[Only[int]] = await query_(Only[int], conn, "SELECT id FROM posts")  #75 (line in Coconut source)
        return mapM_(lambda f: putResult(f.result, Right([x.fromOnly for x in ids])), fetches)  #76 (line in Coconut source)
    sql, make = QUERIES[tp]  #77 (line in Coconut source)
    posts = [f.req.post for f in fetches]  #78 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[T.Any]  #79 (line in Coconut source)
    rows = await query(_coconut.Annotated['_coconut.typing.Sequence[T.Any]', _coconut_type_expr_1]  #79 (line in Coconut source)
        , conn, f"{sql} ({', '.join(['?' for _ in posts])})", posts)  #80 (line in Coconut source)
    answers = {post: make(*answer) for post, *answer in rows}  #82 (line in Coconut source)
    return mapM_(lambda f: putResult(f.result, answered(tp, answers, f.req.post)), fetches)  #83 (line in Coconut source)



@_coconut_tco  #86 (line in Coconut source)
def answered(  #86 (line in Coconut source)
    tp: type,  #87 (line in Coconut source)
    answers: dict[int, T.Any],  #88 (line in Coconut source)
    post: int  #89 (line in Coconut source)
    ) -> Either[BaseException, T.Any]:  #90 (line in Coconut source)
    if post in answers:  #91 (line in Coconut source)
        return _coconut_tail_call_of(Right)(answers[post])  #92 (line in Coconut source)
    # (a post that nobody has seen isn't in the table of views)
    if tp is ViewsOf:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Right)(0)  #94 (line in Coconut source)
    return _coconut_tail_call_of(except_)(NotFound(f"no post {post}"))  #94 (line in Coconut source)


# The page, which doesn't mention any of that:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(answered)  #86 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #99 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    Blog = _coconut.TypeAliasType("Blog", 'GenHaxl[T.Any, T.Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    Blog = _coconut_type_alias('Blog', 'GenHaxl[T.Any, T.Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #99 (line in Coconut source)



@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def recentPosts(n: int) -> Blog[_coconut.typing.Sequence[(_coconut.typing.Tuple[int, Info])]]:  #103 (line in Coconut source)
    ids = await PostIds()  #104 (line in Coconut source)
    infos = await mapM(InfoOf, ids)  #105 (line in Coconut source)
    return pure(sortOn((((lambda _coconut_obj: _coconut_obj[1].day) if TYPE_CHECKING else _coconut_forward_compose(_coconut_attritemgetter(None, (False, (1))), _coconut.operator.attrgetter("day")))), zip(ids, infos))[::-1][:n])  #106 (line in Coconut source)



@do  #109 (line in Coconut source)
@_coconut_lazy_annotated  #110 (line in Coconut source)
async def mainPane() -> Blog[Html]:  #110 (line in Coconut source)
    posts = await recentPosts(3)  #111 (line in Coconut source)
    bodies = await mapM(_coconut_base_compose((_coconut.operator.itemgetter((0))), (BodyOf, 0, False)), posts)  #112 (line in Coconut source)
    return pure(mconcat([*starmap(renderPost, zip(posts, bodies)),]))  #113 (line in Coconut source)



@_coconut_tco  #116 (line in Coconut source)
def renderPost(post: (_coconut.typing.Tuple[int, Info]), body: str) -> Html:  #116 (line in Coconut source)
    _coconut_where___0, _coconut_where_info_0 = post  #119 (line in Coconut source)


    return _coconut_tail_call_of(article_)((_coconut_op_U3c_U3e)(  #116 (line in Coconut source)
        h2_(toHtml(_coconut_where_info_0.title)), p_(toHtml(body))))  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPost)  #116 (line in Coconut source)


@do  #122 (line in Coconut source)
@_coconut_lazy_annotated  #123 (line in Coconut source)
async def popular() -> Blog[Html]:  #123 (line in Coconut source)
    ids = await PostIds()  #124 (line in Coconut source)
    views = await mapM(ViewsOf, ids)  #125 (line in Coconut source)
    best = sortOn((_coconut.operator.itemgetter((0))), zip(views, ids))[::-1][:3]  #126 (line in Coconut source)
    infos = await mapM(_coconut_base_compose((_coconut.operator.itemgetter((1))), (InfoOf, 0, False)), best)  #127 (line in Coconut source)
    return pure(section("Popular", [  #128 (line in Coconut source)
        f"{info.title} ({n})" for info, (n, _) in zip(infos, best)]))  #129 (line in Coconut source)



@do  #133 (line in Coconut source)
@_coconut_lazy_annotated  #134 (line in Coconut source)
async def topics() -> Blog[Html]:  #134 (line in Coconut source)
    infos = await ((bind)(PostIds(), _coconut_partial(mapM, InfoOf)))  #135 (line in Coconut source)
    counts = (collectby)(((lambda _coconut_obj: _coconut_obj.topic) if TYPE_CHECKING else _coconut.operator.attrgetter("topic")), infos, value_func=const(1), reduce_func=(_coconut.operator.add))  #136 (line in Coconut source)
    return pure(section("Topics", [f"{t} ({n})" for t, n in sorted(counts.items())]))  #137 (line in Coconut source)



@_coconut_tco  #140 (line in Coconut source)
def section(title: str, items: _coconut.typing.Sequence[str]) -> Html:  #140 (line in Coconut source)
    return _coconut_tail_call_of(div_)((_coconut_op_U3c_U3e)(h2_(toHtml(title)), ul_(foldMap(_coconut_base_compose(toHtml, (li_, 0, False)), items))))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(section)  #140 (line in Coconut source)


blog: Blog[Html] = liftA3(  #144 (line in Coconut source)
    lambda main, best, all_topics: doctypehtml_((_coconut_op_U3c_U3e)(  #145 (line in Coconut source)
        title_("A blog"), body_((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(h1_("A blog"), main), best), all_topics)))),  #146 (line in Coconut source)
    mainPane(), popular(), topics())  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


# Something to show:

POSTS = [  #154 (line in Coconut source)
    (1, "Monads are not burritos", "2024-01-03", "haskell", "They aren't, honestly."),  #155 (line in Coconut source)
    (2, "Sourdough", "2024-02-11", "baking", "Flour, water, salt, and time."),  #156 (line in Coconut source)
    (3, "Folding", "2024-03-20", "haskell", "From the left, or from the right?"),  #157 (line in Coconut source)
    (4, "Rye", "2024-04-01", "baking", "Sticky."),  #158 (line in Coconut source)
    (5, "Applicative functors", "2024-05-09", "haskell", "Two things at once.")]  #159 (line in Coconut source)
VIEWS = [1, 3, 3, 5, 3, 2, 1, 5, 5, 3]  #161 (line in Coconut source)


@do  #164 (line in Coconut source)
@_coconut_lazy_annotated  #165 (line in Coconut source)
async def fill(conn: Connection) -> IO[Unit]:  #165 (line in Coconut source)
    await execute_(conn, "CREATE TABLE posts (id INTEGER, title, day, topic, body)")  #166 (line in Coconut source)
    await execute_(conn, "CREATE TABLE views (post INTEGER)")  #167 (line in Coconut source)
    await executeMany(conn, "INSERT INTO posts VALUES (?, ?, ?, ?, ?)", POSTS)  #168 (line in Coconut source)
    return executeMany(conn, "INSERT INTO views VALUES (?)", [Only(v) for v in VIEWS])  #169 (line in Coconut source)



@do  #172 (line in Coconut source)
@_coconut_lazy_annotated  #173 (line in Coconut source)
async def render(conn: Connection) -> IO[(_coconut.typing.Tuple[str, Env])]:  #173 (line in Coconut source)
    """The page, and the environment that it was made in."""  #174 (line in Coconut source)
    env = await initEnv(stateSet(BlogReq, conn, stateEmpty), ())  #175 (line in Coconut source)
    counting = env.with_(  #176 (line in Coconut source)
        flags=Flags(report=setReportFlag(ReportFetchStats(), defaultReportFlags)))  #177 (line in Coconut source)
    page = await runHaxl(counting, blog)  #179 (line in Coconut source)
    return pure((renderText(page), env))  #180 (line in Coconut source)



@do  #183 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
async def report(conn: Connection) -> IO[Unit]:  #184 (line in Coconut source)
    await fill(conn)  #185 (line in Coconut source)
    page, env = await render(conn)  #186 (line in Coconut source)
    await putStrLn(page)  #187 (line in Coconut source)
    stats = await readIORef(env.statsRef)  #188 (line in Coconut source)
    return hPutStrLn(stderr, ppStats(stats))  #189 (line in Coconut source)



main: IO[Unit] = withConnection(":memory:", report)  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)


if __name__ == "__main__":  #195 (line in Coconut source)
    unIO(main)  #196 (line in Coconut source)
