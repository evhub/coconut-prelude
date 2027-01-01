#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef617942

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Persist/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Persist.Core: running a database's actions in handlers, and those of them
that end the handler if something isn't there, or is there already.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import allocate  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import unprotect  #13 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #14 (line in Coconut source)
from prelude.Data.Conduit import transPipe  #14 (line in Coconut source)
from prelude.Data.Pool import destroyResource  #15 (line in Coconut source)
from prelude.Data.Pool import putResource  #15 (line in Coconut source)
from prelude.Data.Pool import takeResource  #15 (line in Coconut source)
from prelude.Database.Persist import Entity  #16 (line in Coconut source)
from prelude.Database.Persist import Key  #16 (line in Coconut source)
from prelude.Database.Persist import Unique  #16 (line in Coconut source)
from prelude.Database.Persist import checkUnique  #16 (line in Coconut source)
from prelude.Database.Persist import get  #16 (line in Coconut source)
from prelude.Database.Persist import getBy  #16 (line in Coconut source)
from prelude.Database.Persist import insert  #16 (line in Coconut source)
from prelude.Database.Persist import persistUniqueToFieldNames  #16 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  #26 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPool  #26 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #27 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #28 (line in Coconut source)
from prelude.Yesod.Core.Handler import respondSource  #28 (line in Coconut source)
from prelude.Yesod.Core.Types import ContentType  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import ErrorResponse  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import HCError  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import InvalidArgs  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import NotFound  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import TypedContent  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import handlerFor  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import liftHandler  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import runHandlerFor  #29 (line in Coconut source)
from prelude.Yesod.Core.Types import throwContents  #29 (line in Coconut source)

#: type YesodDB site = ReaderT (YesodPersistBackend site) (HandlerFor site)
#: -- what's done with a site's database, in which liftHandler does what
#: --  handlers can
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    YesodDB = _coconut.TypeAliasType("YesodDB", 'SqlPersistT[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    YesodDB = _coconut_type_alias('YesodDB', 'SqlPersistT[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #46 (line in Coconut source)



class DBRunner(_coconut.NamedTuple("DBRunner", [("runDBRunner", '_coconut.typing.Callable[[YesodDB[T.Any]], HandlerFor[T.Any, T.Any]]')])):  #49 (line in Coconut source)
    """
    newtype DBRunner site = DBRunner { runDBRunner :: forall a. YesodDB site a -> HandlerFor site a }
    -- runs parts of one transaction
    """  #53 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('runDBRunner',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        runDBRunner: _coconut.typing.Callable[[YesodDB[T.Any]], HandlerFor[T.Any, T.Any]]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runDBRunner,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runDBRunner',))  #49 (line in Coconut source)

class YesodPersist():  #56 (line in Coconut source)
    """
    class YesodPersist site where runDB :: YesodDB site a -> HandlerFor site a
    class YesodPersist site => YesodPersistRunner site where
        getDBRunner :: HandlerFor site (DBRunner site, HandlerFor site ())
    -- a base class for sites with a database, which only need to say where
    --  their connections are
    """  #63 (line in Coconut source)

    @_coconut_tco  #65 (line in Coconut source)
    def __dbPool__(self) -> ConnectionPool:  #65 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("YesodPersist", self)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __runDB__(self, action: YesodDB[T.Any]) -> HandlerFor[T.Any, T.Any]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(defaultRunDB)(_pool_of, action)  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __getDBRunner__(  #70 (line in Coconut source)
        self  #71 (line in Coconut source)
        ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[DBRunner, HandlerFor[T.Any, Unit]])]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(defaultGetDBRunner)(_pool_of)  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def _pool_of(site: T.Any) -> ConnectionPool:  #76 (line in Coconut source)
    return _coconut_tail_call_of(method(site, "__dbPool__"))()  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pool_of)  #76 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def runDB(action: YesodDB[_coconut_typevar_A_1]) -> HandlerFor[T.Any, _coconut_typevar_A_1]:  #79 (line in Coconut source)
    """
    runDB :: YesodPersist site => YesodDB site a -> HandlerFor site a
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getYesod, (lambda site: method(site, "__runDB__")(action)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runDB)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _on(action: YesodDB[T.Any], conn: T.Any) -> HandlerFor[T.Any, T.Any]:  #86 (line in Coconut source)
    return _coconut_tail_call_of(liftHandler)(runReaderT(action, conn))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on)  #86 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def defaultRunDB(  #90 (line in Coconut source)
    getPool: _coconut.typing.Callable[[T.Any], ConnectionPool],  #91 (line in Coconut source)
    action: YesodDB[_coconut_typevar_A_2]  #92 (line in Coconut source)
    ) -> HandlerFor[T.Any, _coconut_typevar_A_2]:  #93 (line in Coconut source)
    """
    defaultRunDB :: PersistConfig c => (site -> c) -> (site -> PersistConfigPool c) -> PersistConfigBackend c (HandlerFor site) a -> HandlerFor site a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(handlerFor)(lambda hd: runSqlPool(  #97 (line in Coconut source)
        ReaderT(lambda conn: runHandlerFor(_on(action, conn), hd)),  #98 (line in Coconut source)
        getPool(hd.handlerEnv.rheSite)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultRunDB)  #90 (line in Coconut source)


@do  #103 (line in Coconut source)
@_coconut_lazy_annotated  #104 (line in Coconut source)
async def defaultGetDBRunner(  #104 (line in Coconut source)
    getPool: _coconut.typing.Callable[[T.Any], ConnectionPool]  #105 (line in Coconut source)
    ) -> HandlerFor[T.Any, (_coconut.typing.Tuple[DBRunner, HandlerFor[T.Any, Unit]])]:  #106 (line in Coconut source)
    """
    defaultGetDBRunner :: (site -> Pool SqlBackend) -> HandlerFor site (DBRunner site, HandlerFor site ())
    -- a transaction that goes on for as long as the request, and what ends it:
    --  it's undone if that hasn't been run by then
    """  #111 (line in Coconut source)
    pool = getPool(await getYesod)  #112 (line in Coconut source)
    key, (conn, home) = await allocate(  #113 (line in Coconut source)
        (bind)(takeResource(pool),  #114 (line in Coconut source)
            (lambda taken: taken[0].connBegin(nothing).__fmap__(const(taken)))),  #115 (line in Coconut source)
        lambda taken: (bind)(taken[0].connRollback,  #117 (line in Coconut source)
            (lambda _: destroyResource(pool, taken[1], taken[0]))))  #118 (line in Coconut source)
    finish = liftIO(  #121 (line in Coconut source)
        (bind)(  #124 (line in Coconut source)
        (bind)(  #123 (line in Coconut source)
        conn.connCommit,  #122 (line in Coconut source)
        (lambda _: putResource(home, conn))),  #123 (line in Coconut source)
        (lambda _: unprotect(key)))  #124 (line in Coconut source)
        ).__fmap__(const(()))  #125 (line in Coconut source)
    return HandlerFor.__pure__((DBRunner(_coconut_complex_partial(_on, {1: conn}, 2, ())), finish))  #126 (line in Coconut source)


#: getDBRunner :: YesodPersistRunner site => HandlerFor site (DBRunner site, HandlerFor site ())

getDBRunner: HandlerFor[T.Any, (_coconut.typing.Tuple[DBRunner, HandlerFor[T.Any, Unit]])] = (  #130 (line in Coconut source)
    (bind)(getYesod, (lambda site: method(site, "__getDBRunner__")())))  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


@do  #135 (line in Coconut source)
@_coconut_lazy_annotated  #136 (line in Coconut source)
async def runDBSource(  #136 (line in Coconut source)
    source: ConduitT[T.Any, T.Any, Unit]  #137 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, Unit]:  #138 (line in Coconut source)
    """
    runDBSource :: YesodPersistRunner site => ConduitT () a (YesodDB site) () -> ConduitT () a (HandlerFor site) ()
    -- a source that reads from the database as it goes, all of it in a
    --  transaction of its own
    """  #143 (line in Coconut source)
    runner, finish = await liftHandler(getDBRunner)  #144 (line in Coconut source)
    await transPipe(runner.runDBRunner, source)  #145 (line in Coconut source)
    return liftHandler(finish)  #146 (line in Coconut source)



@_coconut_tco  #149 (line in Coconut source)
def respondSourceDB(  #149 (line in Coconut source)
    content_type: ContentType,  #150 (line in Coconut source)
    source: ConduitT[T.Any, T.Any, Unit]  #151 (line in Coconut source)
    ) -> HandlerFor[T.Any, TypedContent]:  #152 (line in Coconut source)
    """
    respondSourceDB :: YesodPersistRunner site => ContentType -> ConduitT () (Flush Builder) (YesodDB site) () -> HandlerFor site TypedContent
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(respondSource)(content_type, runDBSource(source))  #156 (line in Coconut source)


# Actions that can end the handler:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respondSourceDB)  #149 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _end_with(error: ErrorResponse) -> SqlPersistT[T.Any]:  #162 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(throwContents(HCError(error)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_with)  #162 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _or_404(found: SqlPersistT[T.Any]) -> SqlPersistT[T.Any]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(found.__bind__)(_coconut_partial(maybe, _end_with(NotFound()), ReaderT.__pure__))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_404)  #166 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def get404(key: Key[_coconut_typevar_R_0]) -> SqlPersistT[_coconut_typevar_R_0]:  #170 (line in Coconut source)
    """
    get404 :: Key val -> ReaderT backend m val
    -- the row with a key, or else the page for what isn't there
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_or_404)(get(key))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get404)  #170 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def getBy404(key: Unique[_coconut_typevar_R_1]) -> SqlPersistT[Entity[_coconut_typevar_R_1]]:  #178 (line in Coconut source)
    """
    getBy404 :: Unique val -> ReaderT backend m (Entity val)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_or_404)(getBy(key))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBy404)  #178 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #186 (line in Coconut source)

@do  #185 (line in Coconut source)
@_coconut_lazy_annotated  #186 (line in Coconut source)
async def insert400(record: _coconut_typevar_R_2) -> SqlPersistT[Key[_coconut_typevar_R_2]]:  #186 (line in Coconut source)
    """
    insert400 :: val -> ReaderT backend m (Key val)
    -- inserts a row, unless one of its unique keys is in use, which is said to
    --  be the request's fault, with the names of the key's fields
    """  #191 (line in Coconut source)
    _coconut_case_match_to_0 = await checkUnique(record)  #192 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #193 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #193 (line in Coconut source)
        key = _coconut.unmatched  #193 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #193 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #193 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #193 (line in Coconut source)
            _coconut_case_match_check_0 = True  #193 (line in Coconut source)
    if _coconut_case_match_check_0:  #193 (line in Coconut source)
        key = _coconut_match_set_name_key  #193 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
        return _end_with(  #194 (line in Coconut source)
            InvalidArgs([name for name, _ in persistUniqueToFieldNames(key)]))  #195 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #197 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #197 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #197 (line in Coconut source)
                _coconut_case_match_check_0 = True  #197 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #197 (line in Coconut source)
            return insert(record)  #198 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #192 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #192 (line in Coconut source)
                _coconut.match_already_handled()  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #192 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #192 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def insert400_(record: T.Any) -> SqlPersistT[Unit]:  #201 (line in Coconut source)
    """
    insert400_ :: val -> ReaderT backend m ()
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(insert400(record).__fmap__)(const(()))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert400_)  #201 (line in Coconut source)


__all__ = [  #208 (line in Coconut source)
    "YesodPersist",  #209 (line in Coconut source)
    "runDB",  #210 (line in Coconut source)
    "defaultRunDB",  #211 (line in Coconut source)
    "getDBRunner",  #212 (line in Coconut source)
    "defaultGetDBRunner",  #213 (line in Coconut source)
    "DBRunner",  #214 (line in Coconut source)
    "runDBSource",  #215 (line in Coconut source)
    "respondSourceDB",  #216 (line in Coconut source)
    "YesodDB",  #217 (line in Coconut source)
    "get404",  #218 (line in Coconut source)
    "getBy404",  #219 (line in Coconut source)
    "insert400",  #220 (line in Coconut source)
    "insert400_"]  #221 (line in Coconut source)
