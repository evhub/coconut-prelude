#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1a269f4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Hakyll/Check.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Check (the hakyll package): finds a site's broken links.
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



import os as _os  #5 (line in Coconut source)
import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import readFile  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad import mapM_  #15 (line in Coconut source)
from prelude.Control.Monad import when  #15 (line in Coconut source)
from prelude.Control.Monad.State import get  #16 (line in Coconut source)
from prelude.Control.Monad.State import modify  #16 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #16 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #16 (line in Coconut source)
from prelude.Hakyll.Core.Configuration import Configuration  #17 (line in Coconut source)
from prelude.Hakyll.Core.Logger import debug  #18 (line in Coconut source)
from prelude.Hakyll.Core.Logger import error  #18 (line in Coconut source)
from prelude.Hakyll.Core.Logger import flush  #18 (line in Coconut source)
from prelude.Hakyll.Core.Logger import header  #18 (line in Coconut source)
from prelude.Hakyll.Core.Logger import Logger  #18 (line in Coconut source)
from prelude.Hakyll.Core.Util.File import getRecursiveContents  #19 (line in Coconut source)
from prelude.Hakyll.Web.Html import getUrls  #20 (line in Coconut source)
from prelude.Hakyll.Web.Html import isExternal  #20 (line in Coconut source)
from prelude.Network.HTTP.Client import httpNoBody  #21 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #21 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #21 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest_  #21 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import tlsManagerSettings  #22 (line in Coconut source)
from prelude.Network.URI import unEscapeString  #23 (line in Coconut source)
from prelude.System.Exit import ExitCode  #24 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #24 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #24 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #25 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #26 (line in Coconut source)
from prelude.Text.HTML.TagSoup import parseTags  #27 (line in Coconut source)


class _coconut_union_Check(_coconut.union_base):  #30 (line in Coconut source)
    """
    data Check = All | InternalLinks
    """  #33 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[All], _coconut.typing.Type[InternalLinks]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Check]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('All', 'InternalLinks')  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Check = _coconut.class_named(_coconut_py_str('Check'))(_coconut_union_Check)  #30 (line in Coconut source)
class All(_coconut_union_Check, _coconut.collections.namedtuple("All", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class InternalLinks(_coconut_union_Check, _coconut.collections.namedtuple("InternalLinks", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #30 (line in Coconut source)
    Check = All | InternalLinks  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Check.__union_variants__ = (All, InternalLinks)  #30 (line in Coconut source)
    _coconut_union_Check.__union__ = _coconut_union_Check  #30 (line in Coconut source)
    Check = _coconut_union_Check  #30 (line in Coconut source)

class _Checking(_coconut.NamedTuple("_Checking", [("config", 'Configuration'), ("logger", 'Logger'), ("wanted", 'Check'), ("manager", 'Manager')])):  #38 (line in Coconut source)
    """What every check uses."""  #39 (line in Coconut source)


    #: Whether each link that has been checked works, by where it leads
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('config', 'logger', 'wanted', 'manager')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        config: Configuration  #38 (line in Coconut source)
        logger: Logger  #38 (line in Coconut source)
        wanted: Check  #38 (line in Coconut source)
        manager: Manager  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, logger, wanted, manager,) = _coconut.data_field_getters(4)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'logger', 'wanted', 'manager'))  #38 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    _Checked = _coconut.TypeAliasType("_Checked", 'T.Mapping[str, bool]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _Checked = _coconut_type_alias('_Checked', 'T.Mapping[str, bool]', _coconut.globals())  #43 (line in Coconut source)



@do  #46 (line in Coconut source)
async def check(config: Configuration, logger: Logger, wanted: Check) -> IO[ExitCode]:  #47 (line in Coconut source)
    """
    check :: Configuration -> Logger -> Check -> IO ExitCode
    -- every link in a site's HTML files, each once, or only those inside of it
    """  #51 (line in Coconut source)
    await flush(logger)  #52 (line in Coconut source)
    manager = await newManager(tlsManagerSettings)  #53 (line in Coconut source)
    top = config.destinationDirectory  #54 (line in Coconut source)
    files = await getRecursiveContents(lambda _: pure(False), top)  #55 (line in Coconut source)
    pages = [(_coconut_op_U3c_U2f_U3e)(top, file) for file in sorted(files) if config.checkHtmlFile(file)]  #56 (line in Coconut source)
    _, checked = await runStateT(  #57 (line in Coconut source)
        mapM_(_coconut_partial(_check_file, _Checking(config, logger, wanted, manager)), pages),  #58 (line in Coconut source)
        frozendict())  #59 (line in Coconut source)
    await flush(logger)  #61 (line in Coconut source)
    return pure(ExitSuccess() if all(checked.values()) else ExitFailure(1))  #62 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #46 (line in Coconut source)


@do  #65 (line in Coconut source)
async def _check_file(checking: _Checking, path: str) -> StateT[_Checked, IO, Unit]:  #66 (line in Coconut source)
    await liftIO(header(checking.logger, f"Checking file {path}"))  #67 (line in Coconut source)
    text = await liftIO(readFile(path))  #68 (line in Coconut source)
    return mapM_(  #69 (line in Coconut source)
        lambda url: _check_url(  #70 (line in Coconut source)
            checking, path, "http:" + url if url.startswith("//") else url),  #71 (line in Coconut source)
        getUrls(parseTags(text)))  #73 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_file)  #65 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _leads_to(config: Configuration, page: str, url: str) -> str:  #77 (line in Coconut source)
    """The file that a link on a page is to, or a URL as it is."""  #78 (line in Coconut source)
    if isExternal(url) or _has_protocol(url):  #79 (line in Coconut source)
        return url  #80 (line in Coconut source)
    path = _re.split("[?#]", unEscapeString(url))[0]  #81 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.normpath)(  #82 (line in Coconut source)
        page if not path  #83 (line in Coconut source)
        else config.destinationDirectory + path if path.startswith("/")  #84 (line in Coconut source)
        else (_coconut_op_U3c_U2f_U3e)(takeDirectory(page), path))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leads_to)  #77 (line in Coconut source)


def _has_protocol(url: str) -> bool:  #89 (line in Coconut source)
    return _re.match(r"[A-Za-z0-9+\-.]*:", url) is not None  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_protocol)  #89 (line in Coconut source)


@do  #92 (line in Coconut source)
async def _check_url(  #93 (line in Coconut source)
    checking: _Checking,  #94 (line in Coconut source)
    page: str,  #95 (line in Coconut source)
    url: str  #96 (line in Coconut source)
    ) -> StateT[_Checked, IO, Unit]:  #97 (line in Coconut source)
    await liftIO(debug(checking.logger, f"Checking link {url}"))  #98 (line in Coconut source)
    checked = await get  #99 (line in Coconut source)
    target = _leads_to(checking.config, page, url)  #100 (line in Coconut source)
    if target in checked:  #101 (line in Coconut source)
        return liftIO(debug(checking.logger, "Already checked, skipping"))  #102 (line in Coconut source)
    problem = await liftIO(_problem_with(checking, target, url))  #103 (line in Coconut source)
    await when(problem is not None, liftIO(error(  #104 (line in Coconut source)
        checking.logger,  #105 (line in Coconut source)
        f"Broken link to {show(url)}" + (f" ({problem})" if problem else ""))))  #106 (line in Coconut source)
    return modify(lambda done: frozendict({**done, target: problem is None})).generalize()  #108 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_url)  #92 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _problem_with(checking: _Checking, target: str, url: str) -> IO[_coconut.typing.Optional[str]]:  #111 (line in Coconut source)
    """What's wrong with a link, if anything is."""  #112 (line in Coconut source)
    if isExternal(url):  #113 (line in Coconut source)
        if (isinstance)(checking.wanted, All):  #115 (line in Coconut source)
            return _coconut_tail_call_of(_external_problem)(checking.manager, url)  #115 (line in Coconut source)
        return _coconut_tail_call_of(pure)(None)  #116 (line in Coconut source)
    if _has_protocol(url):  #118 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(debug(checking.logger, "Unknown protocol, skipping"), pure(None))  #119 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: None if _is_page(target) else "")  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_problem_with)  #111 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _is_page(path: str) -> bool:  #123 (line in Coconut source)
    if TYPE_CHECKING:  #123 (line in Coconut source)
        return _os.path.isfile(path) or _os.path.isfile((_coconut_op_U3c_U2f_U3e)(  #123 (line in Coconut source)
            path, "index.html"))  #124 (line in Coconut source)
    else:  #123 (line in Coconut source)
        _coconut_tail_operand_0 = _os.path.isfile(path)  #123 (line in Coconut source)
        if _coconut_tail_operand_0:  #123 (line in Coconut source)
            return _coconut_tail_operand_0  #123 (line in Coconut source)
        return _coconut_tail_call_of(_os.path.isfile)((_coconut_op_U3c_U2f_U3e)(path,  #123 (line in Coconut source)
            "index.html"))  #124 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_page)  #123 (line in Coconut source)


@do  #128 (line in Coconut source)
async def _external_problem(manager: Manager, url: str) -> IO[_coconut.typing.Optional[str]]:  #129 (line in Coconut source)
    result = await try_(IO(lambda: parseRequest_(url)).__bind__(lambda request: httpNoBody(  #130 (line in Coconut source)
        request._replace(  #131 (line in Coconut source)
            method=b"HEAD",  #132 (line in Coconut source)
            redirectCount=10,  #133 (line in Coconut source)
            requestHeaders=[("User-Agent", b"hakyll-check"), *request.requestHeaders]),  #134 (line in Coconut source)
        manager)))  #136 (line in Coconut source)
    _coconut_case_match_to_0 = result  #138 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #139 (line in Coconut source)
        _coconut_match_set_name_response = _coconut_sentinel  #139 (line in Coconut source)
        response = _coconut_sentinel  #139 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #139 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #139 (line in Coconut source)
            _coconut_match_set_name_response = _coconut_match_temp_0[0]  #139 (line in Coconut source)
            _coconut_case_match_check_0 = True  #139 (line in Coconut source)
    if _coconut_case_match_check_0:  #139 (line in Coconut source)
        response = _coconut_match_set_name_response  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
        status = response.responseStatus.statusCode  #140 (line in Coconut source)
        return pure(None if 200 <= status < 400 else f"status {status}")  #141 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #142 (line in Coconut source)
            err = _coconut_sentinel  #142 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #142 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #142 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #142 (line in Coconut source)
                _coconut_case_match_check_0 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_0:  #142 (line in Coconut source)
            err = _coconut_match_set_name_err  #142 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
            return pure(type(err).__name__)  #143 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #138 (line in Coconut source)
                _coconut.match_already_handled()  #138 (line in Coconut source)
            else:  #138 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #138 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #138 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #138 (line in Coconut source)
            finally: pass  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_external_problem)  #128 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "Check",  #147 (line in Coconut source)
    "All",  #148 (line in Coconut source)
    "InternalLinks",  #149 (line in Coconut source)
    "check"]  #150 (line in Coconut source)
