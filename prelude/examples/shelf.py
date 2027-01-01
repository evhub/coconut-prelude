#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x864e145d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/examples/shelf.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A reading group's shelf, as a web site (Yesod): anyone can see which books have
been suggested, and whoever has an account can suggest others and vote. They
make one with an email address and a password (Yesod.Auth.Email), and it's all
kept in a database (Database.Persist).

There's nothing here that sends emails: the program prints the links that
people would get.

    python -m prelude.examples.shelf shelf.db 3000
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import _coconut_op_U24_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #16 (line in Coconut source)
from prelude.base.classes import liftIO  #17 (line in Coconut source)
from prelude.Control.Monad import when  #18 (line in Coconut source)
from prelude.Data.Maybe import isJust  #19 (line in Coconut source)
from prelude.Database.Persist import Entity  #20 (line in Coconut source)
from prelude.Database.Persist import Key  #20 (line in Coconut source)
from prelude.Database.Persist import deleteBy  #20 (line in Coconut source)
from prelude.Database.Persist import entity  #20 (line in Coconut source)
from prelude.Database.Persist import entityFields  #20 (line in Coconut source)
from prelude.Database.Persist import get  #20 (line in Coconut source)
from prelude.Database.Persist import getBy  #20 (line in Coconut source)
from prelude.Database.Persist import insert  #20 (line in Coconut source)
from prelude.Database.Persist import insertUnique  #20 (line in Coconut source)
from prelude.Database.Persist import selectList  #20 (line in Coconut source)
from prelude.Database.Persist import unique  #20 (line in Coconut source)
from prelude.Database.Persist import update  #20 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U2e  #20 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  #35 (line in Coconut source)
from prelude.Database.Persist.Sql import migrate  #35 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationSilent  #35 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPool  #35 (line in Coconut source)
from prelude.Database.Persist.Sqlite import withSqlitePool  #38 (line in Coconut source)
from prelude.System.Environment import getArgs  #39 (line in Coconut source)
from prelude.Yesod import HandlerFor  #40 (line in Coconut source)
from prelude.Yesod import Html  #40 (line in Coconut source)
from prelude.Yesod import MForm  #40 (line in Coconut source)
from prelude.Yesod import SessionBackend  #40 (line in Coconut source)
from prelude.Yesod import Yesod  #40 (line in Coconut source)
from prelude.Yesod import YesodPersist  #40 (line in Coconut source)
from prelude.Yesod import addMessage  #40 (line in Coconut source)
from prelude.Yesod import areq  #40 (line in Coconut source)
from prelude.Yesod import defaultClientSessionBackend  #40 (line in Coconut source)
from prelude.Yesod import defaultCsrfMiddleware  #40 (line in Coconut source)
from prelude.Yesod import defaultCsrfParamName  #40 (line in Coconut source)
from prelude.Yesod import defaultLayout  #40 (line in Coconut source)
from prelude.Yesod import defaultYesodMiddleware  #40 (line in Coconut source)
from prelude.Yesod import generateFormPost  #40 (line in Coconut source)
from prelude.Yesod import getRequest  #40 (line in Coconut source)
from prelude.Yesod import lucius  #40 (line in Coconut source)
from prelude.Yesod import mkYesodData  #40 (line in Coconut source)
from prelude.Yesod import mkYesodDispatch  #40 (line in Coconut source)
from prelude.Yesod import redirect  #40 (line in Coconut source)
from prelude.Yesod import renderDivs  #40 (line in Coconut source)
from prelude.Yesod import runDB  #40 (line in Coconut source)
from prelude.Yesod import runFormPost  #40 (line in Coconut source)
from prelude.Yesod import setTitle  #40 (line in Coconut source)
from prelude.Yesod import textField  #40 (line in Coconut source)
from prelude.Yesod import toWidget  #40 (line in Coconut source)
from prelude.Yesod import warp  #40 (line in Coconut source)
from prelude.Yesod import whamlet  #40 (line in Coconut source)
from prelude.Yesod.Auth import AuthPlugin  #69 (line in Coconut source)
from prelude.Yesod.Auth import AuthRoute  #69 (line in Coconut source)
from prelude.Yesod.Auth import Creds  #69 (line in Coconut source)
from prelude.Yesod.Auth import LoginR  #69 (line in Coconut source)
from prelude.Yesod.Auth import LogoutR  #69 (line in Coconut source)
from prelude.Yesod.Auth import YesodAuthPersist  #69 (line in Coconut source)
from prelude.Yesod.Auth import maybeAuth  #69 (line in Coconut source)
from prelude.Yesod.Auth import requireAuth  #69 (line in Coconut source)
from prelude.Yesod.Auth.Email import EmailCreds  #79 (line in Coconut source)
from prelude.Yesod.Auth.Email import YesodAuthEmail  #79 (line in Coconut source)
from prelude.Yesod.Auth.Email import authEmail  #79 (line in Coconut source)
from prelude.Yesod.Form import FormSuccess  #80 (line in Coconut source)
from prelude.Yesod.Persist import get404  #81 (line in Coconut source)


# What's in the database:


@entity(unique=[("email",),])  #87 (line in Coconut source)
class Reader(_coconut.NamedTuple("Reader", [("email", 'str'), ("password", '_coconut.typing.Optional[str]'), ("key", '_coconut.typing.Optional[str]'), ("verified", 'bool')])):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('email', 'password', 'key', 'verified')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        email: str  #88 (line in Coconut source)
        password: _coconut.typing.Optional[str]  #88 (line in Coconut source)
        key: _coconut.typing.Optional[str]  #88 (line in Coconut source)
        verified: bool  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (email, password, key, verified,) = _coconut.data_field_getters(4)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('email', 'password', 'key', 'verified'))  #88 (line in Coconut source)


@entity(unique=[("title", "author"),])  #91 (line in Coconut source)
class Book(_coconut.NamedTuple("Book", [("title", 'str'), ("author", 'str')])):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('title', 'author')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        title: str  #92 (line in Coconut source)
        author: str  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, author,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'author'))  #92 (line in Coconut source)


@entity(unique=[("book", "reader"),])  #95 (line in Coconut source)
class Vote(_coconut.NamedTuple("Vote", [("book", 'Key[Book]'), ("reader", 'Key[Reader]')])):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('book', 'reader')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        book: Key[Book]  #96 (line in Coconut source)
        reader: Key[Reader]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (book, reader,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('book', 'reader'))  #96 (line in Coconut source)


ReaderF = entityFields(Reader)  #99 (line in Coconut source)


# The site:


@mkYesodData("""
/                 ShelfR  GET POST
/book/#key/vote   VoteR   POST
/auth             AuthR   Auth getAuth
""")  #109 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SiteRoute'))  #110 (line in Coconut source)
class _coconut_union_SiteRoute(_coconut.union_base):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ShelfR], _coconut.typing.Type[VoteR], _coconut.typing.Type[AuthR]], ...]]'  #110 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SiteRoute]]'  #110 (line in Coconut source)
    else:  #110 (line in Coconut source)
        _coconut_union_variants = ('ShelfR', 'VoteR', 'AuthR')  #110 (line in Coconut source)
class ShelfR(_coconut_union_SiteRoute, _coconut.collections.namedtuple("ShelfR", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class VoteR(_coconut_union_SiteRoute, _coconut.NamedTuple("VoteR", [("key", 'Key[Book]')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('key',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        key: Key[Book]  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #112 (line in Coconut source)
class AuthR(_coconut_union_SiteRoute, _coconut.NamedTuple("AuthR", [("route", 'AuthRoute')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('route',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        route: AuthRoute  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (route,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('route',))  #113 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    SiteRoute: _coconut.typing.TypeAlias = ShelfR | VoteR | AuthR  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    _coconut_union_SiteRoute.__union_variants__ = (ShelfR, VoteR, AuthR)  #110 (line in Coconut source)
    _coconut_union_SiteRoute.__union__ = _coconut_union_SiteRoute  #110 (line in Coconut source)
    SiteRoute = _coconut_union_SiteRoute  #110 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #116 (line in Coconut source)
    if x is None:  #116 (line in Coconut source)
        return nothing  #116 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #116 (line in Coconut source)


@mkYesodDispatch(SiteRoute, globals())  #119 (line in Coconut source)
class Shelf(_coconut.NamedTuple("Shelf", [("key_file", 'str'), ("pool", 'ConnectionPool'), ("send", '_coconut.typing.Callable[[str, str], IO[Unit]]')]),  #120 (line in Coconut source)
    YesodAuthEmail, YesodAuthPersist, YesodPersist, Yesod):  #124 (line in Coconut source)
    """
    A site, with the file that has the key of everyone's sessions, its
    database, and what sends a link to an address.
    """  #128 (line in Coconut source)

    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('key_file', 'pool', 'send')  #120 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        key_file: str  #120 (line in Coconut source)
        pool: ConnectionPool  #120 (line in Coconut source)
        send: _coconut.typing.Callable[[str, str], IO[Unit]]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key_file, pool, send,) = _coconut.data_field_getters(3)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #120 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #120 (line in Coconut source)
        __iter_getitem__ = None  #120 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        __coconut_type_expr_0__ = _coconut_sentinel  #130 (line in Coconut source)
    else:  #130 (line in Coconut source)
        __coconut_type_expr_0__ = _coconut_type_alias('__coconut_type_expr_0__', 'Key[Reader]', _coconut.globals(), _coconut.locals())  #130 (line in Coconut source)
    __authId__ = _coconut.Annotated['Key[Reader]', __coconut_type_expr_0__]  #130 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        __coconut_type_expr_1__ = _coconut_sentinel  #131 (line in Coconut source)
    else:  #131 (line in Coconut source)
        __coconut_type_expr_1__ = _coconut_type_alias('__coconut_type_expr_1__', 'Key[Reader]', _coconut.globals(), _coconut.locals())  #131 (line in Coconut source)
    __authEmailId__ = _coconut.Annotated['Key[Reader]', __coconut_type_expr_1__]  #131 (line in Coconut source)

    @_coconut_tco  #133 (line in Coconut source)
    def __yesodMiddleware__(self, handler: T.Any) -> T.Any:  #133 (line in Coconut source)
        return _coconut_tail_call_of((defaultYesodMiddleware))(  #136 (line in Coconut source)
            (defaultCsrfMiddleware)(handler))  #135 (line in Coconut source)


    @_coconut_tco  #139 (line in Coconut source)
    def __makeSessionBackend__(self) -> IO[Maybe[SessionBackend]]:  #139 (line in Coconut source)
        return _coconut_tail_call_of(defaultClientSessionBackend(120, self.key_file).__fmap__)(Just)  #140 (line in Coconut source)


    def __dbPool__(self) -> ConnectionPool:  #142 (line in Coconut source)
        return self.pool  #142 (line in Coconut source)

    @_coconut_tco  #143 (line in Coconut source)
    def __authRoute__(self) -> Maybe[SiteRoute]:  #143 (line in Coconut source)
        return _coconut_tail_call_of(Just)(AuthR(LoginR()))  #143 (line in Coconut source)

    @_coconut_tco  #144 (line in Coconut source)
    def __loginDest__(self) -> SiteRoute:  #144 (line in Coconut source)
        return _coconut_tail_call_of(ShelfR)()  #144 (line in Coconut source)

    @_coconut_tco  #145 (line in Coconut source)
    def __logoutDest__(self) -> SiteRoute:  #145 (line in Coconut source)
        return _coconut_tail_call_of(ShelfR)()  #145 (line in Coconut source)

    @_coconut_tco  #146 (line in Coconut source)
    def __afterPasswordRoute__(self) -> SiteRoute:  #146 (line in Coconut source)
        return _coconut_tail_call_of(ShelfR)()  #146 (line in Coconut source)

    def __authPlugins__(self) -> _coconut.typing.Sequence[AuthPlugin]:  #147 (line in Coconut source)
        return [authEmail,]  #147 (line in Coconut source)

    # Everyone's addresses and passwords. (A reader's ID is their address's.)


    @_coconut_tco  #151 (line in Coconut source)
    def __getAuthId__(self, creds: Creds) -> HandlerFor[T.Any, Maybe[Key[Reader]]]:  #151 (line in Coconut source)
        return _coconut_tail_call_of(runDB(getBy(unique(Reader, email=creds.credsIdent))).__fmap__)(  #152 (line in Coconut source)
            _coconut.operator.methodcaller("__fmap__", ((lambda _coconut_obj: _coconut_obj.entityKey) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey"))))  #153 (line in Coconut source)


    @_coconut_tco  #156 (line in Coconut source)
    def __addUnverified__(self, email: str, key: str) -> HandlerFor[T.Any, Key[Reader]]:  #156 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(insert(Reader(email, None, key, False)))  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __sendVerifyEmail__(  #159 (line in Coconut source)
        self,  #160 (line in Coconut source)
        email: str,  #161 (line in Coconut source)
        key: str,  #162 (line in Coconut source)
        url: str  #163 (line in Coconut source)
        ) -> HandlerFor[T.Any, Unit]:  #164 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(self.send(email, url))  #164 (line in Coconut source)


    @_coconut_tco  #166 (line in Coconut source)
    def __getEmailCreds__(  #166 (line in Coconut source)
        self,  #167 (line in Coconut source)
        identifier: str  #168 (line in Coconut source)
        ) -> HandlerFor[T.Any, Maybe[EmailCreds[Key[Reader], Key[Reader]]]]:  #169 (line in Coconut source)
        return _coconut_tail_call_of(runDB(getBy(unique(Reader, email=identifier))).__fmap__)(_coconut.operator.methodcaller("__fmap__", _creds))  #170 (line in Coconut source)


    @_coconut_tco  #172 (line in Coconut source)
    def __getEmail__(self, email_id: Key[Reader]) -> HandlerFor[T.Any, Maybe[str]]:  #172 (line in Coconut source)
        return _coconut_tail_call_of(_of_reader)(((lambda _coconut_obj: _coconut_obj.email) if TYPE_CHECKING else _coconut.operator.attrgetter("email")), email_id)  #173 (line in Coconut source)


    @_coconut_tco  #175 (line in Coconut source)
    def __getVerifyKey__(  #175 (line in Coconut source)
        self,  #176 (line in Coconut source)
        email_id: Key[Reader]  #177 (line in Coconut source)
        ) -> HandlerFor[T.Any, Maybe[str]]:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_of_reader)(((lambda _coconut_obj: _coconut_obj.key) if TYPE_CHECKING else _coconut.operator.attrgetter("key")), email_id)  #178 (line in Coconut source)


    @_coconut_tco  #180 (line in Coconut source)
    def __setVerifyKey__(  #180 (line in Coconut source)
        self,  #181 (line in Coconut source)
        email_id: Key[Reader],  #182 (line in Coconut source)
        key: str  #183 (line in Coconut source)
        ) -> HandlerFor[T.Any, Unit]:  #184 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(update(email_id, [(_coconut_op_U3d_U2e)(ReaderF.key, key),]))  #184 (line in Coconut source)


    @_coconut_tco  #186 (line in Coconut source)
    def __verifyAccount__(  #186 (line in Coconut source)
        self,  #187 (line in Coconut source)
        email_id: Key[Reader]  #188 (line in Coconut source)
        ) -> HandlerFor[T.Any, Maybe[Key[Reader]]]:  #189 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U24_U3e))(runDB(update(email_id, [(_coconut_op_U3d_U2e)(ReaderF.verified, True), (_coconut_op_U3d_U2e)(ReaderF.key, None)])),  #190 (line in Coconut source)
            Just(email_id))  #191 (line in Coconut source)


    @_coconut_tco  #194 (line in Coconut source)
    def __getPassword__(self, auth_id: Key[Reader]) -> HandlerFor[T.Any, Maybe[str]]:  #194 (line in Coconut source)
        return _coconut_tail_call_of(_of_reader)(((lambda _coconut_obj: _coconut_obj.password) if TYPE_CHECKING else _coconut.operator.attrgetter("password")), auth_id)  #195 (line in Coconut source)


    @_coconut_tco  #197 (line in Coconut source)
    def __setPassword__(  #197 (line in Coconut source)
        self,  #198 (line in Coconut source)
        auth_id: Key[Reader],  #199 (line in Coconut source)
        password: str  #200 (line in Coconut source)
        ) -> HandlerFor[T.Any, Unit]:  #201 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(update(auth_id, [(_coconut_op_U3d_U2e)(ReaderF.password, password),]))  #202 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key_file', 'pool', 'send'))  #202 (line in Coconut source)

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #202 (line in Coconut source)
        _coconut.hide_temp_vars(_coconut.locals())  #202 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def _of_reader(func: _coconut.typing.Callable[[Reader], _coconut.typing.Optional[str]], key: Key[Reader]) -> HandlerFor[Shelf, Maybe[str]]:  #205 (line in Coconut source)
    return _coconut_tail_call_of(runDB(get(key)).__fmap__)(_coconut.operator.methodcaller("__bind__", _coconut_base_compose(func, (_maybe, 0, False))))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_reader)  #205 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _creds(found: Entity[Reader]) -> EmailCreds[Key[Reader], Key[Reader]]:  #209 (line in Coconut source)
    return _coconut_tail_call_of(EmailCreds)(  #209 (line in Coconut source)
        emailCredsId=found.entityKey,  #210 (line in Coconut source)
        emailCredsAuthId=Just(found.entityKey),  #211 (line in Coconut source)
        emailCredsStatus=found.entityVal.verified,  #212 (line in Coconut source)
        emailCredsVerkey=_maybe(found.entityVal.key),  #213 (line in Coconut source)
        emailCredsEmail=found.entityVal.email)  #214 (line in Coconut source)


# The pages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_creds)  #209 (line in Coconut source)


class Listing(_coconut.NamedTuple("Listing", [("key", 'Key[Book]'), ("book", 'Book'), ("votes", 'int'), ("chosen", 'bool')])):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('key', 'book', 'votes', 'chosen')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        key: Key[Book]  #221 (line in Coconut source)
        book: Book  #221 (line in Coconut source)
        votes: int  #221 (line in Coconut source)
        chosen: bool  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, book, votes, chosen,) = _coconut.data_field_getters(4)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'book', 'votes', 'chosen'))  #221 (line in Coconut source)


@do  #224 (line in Coconut source)
@_coconut_lazy_annotated  #225 (line in Coconut source)
async def listings(who: Maybe[Key[Reader]]) -> HandlerFor[Shelf, _coconut.typing.Sequence[Listing]]:  #225 (line in Coconut source)
    """The books, with those that most people want to read first."""  #226 (line in Coconut source)
    books = await runDB(selectList(Book, [], []))  #227 (line in Coconut source)
    votes = await runDB(selectList(Vote, [], []))  #228 (line in Coconut source)
    voters = collectby(  #229 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.entityVal.book) if TYPE_CHECKING else _coconut.operator.attrgetter("entityVal.book")), votes, value_func=(((lambda _coconut_obj: _coconut_obj.entityVal.reader) if TYPE_CHECKING else _coconut.operator.attrgetter("entityVal.reader"))))  #230 (line in Coconut source)
    found = [  #232 (line in Coconut source)
        Listing(  #233 (line in Coconut source)
            book.entityKey,  #234 (line in Coconut source)
            book.entityVal,  #235 (line in Coconut source)
            len(readers),  #236 (line in Coconut source)
            any((Just(reader) == who for reader in readers)))  #237 (line in Coconut source)
        for book in books  #239 (line in Coconut source)
        for readers in (voters.get(book.entityKey, []),)]  #240 (line in Coconut source)
    return pure(sorted(found, key=(lambda x: (-x.votes, x.book.title))))  #242 (line in Coconut source)



@_coconut_tco  #245 (line in Coconut source)
def bookForm(fragment: Html) -> MForm[T.Any, T.Any]:  #245 (line in Coconut source)
    return _coconut_tail_call_of(renderDivs)(  #246 (line in Coconut source)
        liftA2(Book, areq(textField, "Title"), areq(textField, "Author")), fragment)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bookForm)  #245 (line in Coconut source)


_SHELF = """
<header>
    $maybe reader <- who
        <p>Hello, #{email (entityVal reader)}!
        <form method=post action=@{AuthR LogoutR}>
            ^{token}
            <button>Log out
    $nothing
        <a href=@{AuthR LoginR}>Log in to suggest a book, or to vote.
<h1>What should we read next?
$if null books
    <p>Nobody has suggested anything yet.
$else
    <ol>
        $forall x <- books
            <li>
                <i>#{title (book x)}</i> by #{author (book x)}: #{votes x}
                $if isJust who
                    <form method=post action=@{VoteR (key x)}>
                        ^{token}
                        <button :chosen x:.chosen>Vote
$if isJust who
    <h2>Suggest a book
    <form method=post action=@{ShelfR} enctype=#{enctype}>
        ^{fields}
        <button>Suggest it
"""  #277 (line in Coconut source)

_STYLE = """
body { max-width: 40em; margin: 2em auto; font-family: sans-serif }
header, li form { display: inline }
li { margin: 0.5em 0 }
.chosen { font-weight: bold }
"""  #284 (line in Coconut source)

_TOKEN = """
$maybe t <- token
    <input type=hidden name=#{defaultCsrfParamName} value=#{t}>
"""  #289 (line in Coconut source)


@do  #292 (line in Coconut source)
@_coconut_lazy_annotated  #293 (line in Coconut source)
async def shelf_page(fields: T.Any, enctype: T.Any) -> HandlerFor[Shelf, Html]:  #293 (line in Coconut source)
    who = await maybeAuth  #294 (line in Coconut source)
    books = await listings(who.__fmap__(((lambda _coconut_obj: _coconut_obj.entityKey) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey"))))  #295 (line in Coconut source)
    req = await getRequest  #296 (line in Coconut source)
    return defaultLayout((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #297 (line in Coconut source)
        setTitle("The shelf"),  #298 (line in Coconut source)
        toWidget(lucius(_STYLE))),  #299 (line in Coconut source)
        whamlet(  #300 (line in Coconut source)
            _SHELF,  #301 (line in Coconut source)
            globals(),  #302 (line in Coconut source)
            isJust=isJust,  #303 (line in Coconut source)
            LoginR=LoginR,  #304 (line in Coconut source)
            LogoutR=LogoutR,  #305 (line in Coconut source)
            who=who,  #306 (line in Coconut source)
            books=books,  #307 (line in Coconut source)
            fields=fields,  #308 (line in Coconut source)
            enctype=enctype,  #309 (line in Coconut source)
            token=whamlet(  #310 (line in Coconut source)
                _TOKEN, defaultCsrfParamName=defaultCsrfParamName, token=req.reqToken))))  #311 (line in Coconut source)



@do  #317 (line in Coconut source)
@_coconut_lazy_annotated  #318 (line in Coconut source)
async def getShelfR() -> HandlerFor[Shelf, Html]:  #318 (line in Coconut source)
    fields, enctype = await generateFormPost(bookForm)  #319 (line in Coconut source)
    return shelf_page(fields, enctype)  #320 (line in Coconut source)



@do  #323 (line in Coconut source)
@_coconut_lazy_annotated  #324 (line in Coconut source)
async def postShelfR() -> HandlerFor[Shelf, Html]:  #324 (line in Coconut source)
    reader = await requireAuth  #325 (line in Coconut source)
    (result, fields), enctype = await runFormPost(bookForm)  #326 (line in Coconut source)
    _coconut_case_match_to_0 = result  #327 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #328 (line in Coconut source)
    if TYPE_CHECKING:  #328 (line in Coconut source)
        _coconut_match_set_name_book = _coconut.unmatched  #328 (line in Coconut source)
        book = _coconut.unmatched  #328 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FormSuccess if TYPE_CHECKING or _coconut_type(FormSuccess) is _coconut_type else _coconut_checkable(FormSuccess)):  #328 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #328 (line in Coconut source)
            _coconut_match_set_name_book = _coconut_match_temp_0[0]  #328 (line in Coconut source)
            _coconut_case_match_check_0 = True  #328 (line in Coconut source)
    if _coconut_case_match_check_0:  #328 (line in Coconut source)
        book = _coconut_match_set_name_book  #328 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #328 (line in Coconut source)
        added = await runDB(insertUnique(book))  #329 (line in Coconut source)
        await maybe(  #330 (line in Coconut source)
            addMessage("error", "Somebody has already suggested that."),  #331 (line in Coconut source)
            lambda key: (_coconut_op_U24_U3e)(runDB(insert(Vote(key, reader.entityKey))), ()),  #332 (line in Coconut source)
            added)  #333 (line in Coconut source)
        return redirect(ShelfR())  #335 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #336 (line in Coconut source)
        return shelf_page(fields, enctype)  #337 (line in Coconut source)



@do  #340 (line in Coconut source)
@_coconut_lazy_annotated  #341 (line in Coconut source)
async def postVoteR(key: Key[Book]) -> HandlerFor[Shelf, Html]:  #341 (line in Coconut source)
    """Votes for a book, or takes the vote back."""  #342 (line in Coconut source)
    reader = await requireAuth  #343 (line in Coconut source)
    await runDB(get404(key))  #344 (line in Coconut source)
    added = await runDB(insertUnique(Vote(key, reader.entityKey)))  #345 (line in Coconut source)
    await when(  #346 (line in Coconut source)
        added == nothing,  #347 (line in Coconut source)
        runDB(deleteBy(unique(Vote, book=key, reader=reader.entityKey))))  #348 (line in Coconut source)
    return redirect(ShelfR())  #350 (line in Coconut source)


# Running it:



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def with_shelf(  #356 (line in Coconut source)
    path: str,  #357 (line in Coconut source)
    send: _coconut.typing.Callable[[str, str], IO[Unit]],  #358 (line in Coconut source)
    use: _coconut.typing.Callable[[Shelf], IO[_coconut_typevar_A_1]]  #359 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #360 (line in Coconut source)
    """Opens the database (and makes it, if it isn't there) for a site."""  #361 (line in Coconut source)
    return _coconut_tail_call_of(withSqlitePool)(path, 1, lambda pool: ((_coconut_op_U2a_U3e)(  #362 (line in Coconut source)
        runSqlPool(  #363 (line in Coconut source)
            mapM_(lambda tp: runMigrationSilent(migrate(tp)), [Reader, Book, Vote]), pool),  #364 (line in Coconut source)
        use(Shelf(path + ".key", pool, send)))))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_shelf)  #356 (line in Coconut source)


@do  #370 (line in Coconut source)
@_coconut_lazy_annotated  #371 (line in Coconut source)
async def main() -> IO[Unit]:  #371 (line in Coconut source)
    _coconut_case_match_to_1 = await getArgs  #372 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #373 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #373 (line in Coconut source)
        _coconut_match_set_name_path = _coconut.unmatched  #373 (line in Coconut source)
        _coconut_match_set_name_port = _coconut.unmatched  #373 (line in Coconut source)
        path = _coconut.unmatched  #373 (line in Coconut source)
        port = _coconut.unmatched  #373 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #373 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_case_match_to_1[0]  #373 (line in Coconut source)
        _coconut_match_set_name_port = _coconut_case_match_to_1[1]  #373 (line in Coconut source)
        _coconut_case_match_check_1 = True  #373 (line in Coconut source)
    if _coconut_case_match_check_1:  #373 (line in Coconut source)
        path = _coconut_match_set_name_path  #373 (line in Coconut source)
        port = _coconut_match_set_name_port  #373 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #373 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [path, port]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #373 (line in Coconut source)
        return with_shelf(  #374 (line in Coconut source)
            path,  #375 (line in Coconut source)
            lambda email, url: putStrLn(f"To {email}: {url}"),  #376 (line in Coconut source)
            _coconut_partial(warp, int(port)))  #377 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #379 (line in Coconut source)
        return putStrLn("Usage: shelf DATABASE PORT")  #380 (line in Coconut source)



if __name__ == "__main__":  #383 (line in Coconut source)
    unIO(main())  #384 (line in Coconut source)
