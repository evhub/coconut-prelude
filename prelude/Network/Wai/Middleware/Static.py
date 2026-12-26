#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37655eb9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.Static (the wai-middleware-static package): serving the
files in a folder.

    staticPolicy(noDots() >-> addBase("static"))    # /a.css is static/a.css

    # / and /docs/ too, with only some types of file
    staticPolicy(noDots() >-> (hasSuffix(".html") <|> hasSuffix(".css") <|> only([("", "index.html")])) >-> addBase("public"))

A Policy says what file there is for a path, if any. If there isn't one, it's
the application that answers.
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



import email.utils as _email  #14 (line in Coconut source)
import functools as _functools  #15 (line in Coconut source)
import hashlib as _hashlib  #16 (line in Coconut source)
import os as _os  #17 (line in Coconut source)

from prelude.base.classes import alt  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import maybe  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Data.List import lookup  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCacheControl  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hETag  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfModifiedSince  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hIfNoneMatch  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hLastModified  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hVary  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #32 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status304  #32 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #33 (line in Coconut source)
from prelude.Network.Wai import Middleware  #34 (line in Coconut source)
from prelude.Network.Wai import Request  #34 (line in Coconut source)
from prelude.Network.Wai import Response  #34 (line in Coconut source)
from prelude.Network.Wai import responseFile  #34 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #34 (line in Coconut source)



class Policy(_coconut.NamedTuple("Policy", [("tryPolicy", '_coconut.typing.Callable[[str], Maybe[str]]')])):  #39 (line in Coconut source)
    """
    newtype Policy = Policy {tryPolicy :: String -> Maybe String}
    -- (>->) gives the result of the first to the second, and (<|>) tries the
    --  second if the first gives Nothing
    """  #44 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('tryPolicy',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        tryPolicy: _coconut.typing.Callable[[str], Maybe[str]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tryPolicy,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    @_coconut_tco  #46 (line in Coconut source)
    def __mappend__(self, other: Policy) -> Policy:  #46 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3e_U2d_U3e))(self, other)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __mempty__() -> Policy:  #49 (line in Coconut source)
        return Policy(Just)  #49 (line in Coconut source)


    def __alt__(self, other: Policy) -> Policy:  #51 (line in Coconut source)
        return Policy(  #51 (line in Coconut source)
            lambda path: (alt)(self.tryPolicy(path), other.tryPolicy(path)))  #52 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __empty__() -> Policy:  #56 (line in Coconut source)
        return Policy(const(nothing))  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tryPolicy',))  #56 (line in Coconut source)

def _coconut_op_U3e_U2d_U3e(first: Policy, second: Policy) -> Policy:  #59 (line in Coconut source)
    """
    (>->) :: Policy -> Policy -> Policy
    """  #62 (line in Coconut source)
    return Policy(lambda path: (bind)(first.tryPolicy(path), second.tryPolicy))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2d_U3e)  #59 (line in Coconut source)


def policy(func: _coconut.typing.Callable[[str], Maybe[str]]) -> Policy:  #66 (line in Coconut source)
    """
    policy :: (String -> Maybe String) -> Policy
    """  #69 (line in Coconut source)
    return Policy(func)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(policy)  #66 (line in Coconut source)


def predicate(pred: _coconut.typing.Callable[[str], bool]) -> Policy:  #73 (line in Coconut source)
    """
    predicate :: (String -> Bool) -> Policy
    """  #76 (line in Coconut source)
    return Policy(lambda path: Just(path) if pred(path) else nothing)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(predicate)  #73 (line in Coconut source)


def addBase(base: str) -> Policy:  #80 (line in Coconut source)
    """
    addBase :: String -> Policy
    -- the folder that the files are in
    """  #84 (line in Coconut source)
    return Policy(lambda path: Just(_os.path.join(base, path)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBase)  #80 (line in Coconut source)


def addSlash() -> Policy:  #88 (line in Coconut source)
    """
    addSlash :: Policy
    -- puts a slash before the path, if there isn't one
    """  #92 (line in Coconut source)
    return Policy(lambda path: Just(path if path.startswith("/") else "/" + path))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSlash)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def hasPrefix(prefix: str) -> Policy:  #96 (line in Coconut source)
    """
    hasPrefix :: String -> Policy
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(_coconut.operator.methodcaller("startswith", prefix))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasPrefix)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def hasSuffix(suffix: str) -> Policy:  #103 (line in Coconut source)
    """
    hasSuffix :: String -> Policy
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(_coconut.operator.methodcaller("endswith", suffix))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasSuffix)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def contains(piece: str) -> Policy:  #110 (line in Coconut source)
    """
    contains :: String -> Policy
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(predicate)((_coconut_partial(_coconut_in, piece)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def noDots() -> Policy:  #117 (line in Coconut source)
    """
    noDots :: Policy
    -- nothing with ".." in it, which could be a way out of the folder
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(predicate)((_coconut_partial(_coconut_not_in, "..")))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noDots)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def isNotAbsolute() -> Policy:  #125 (line in Coconut source)
    """
    isNotAbsolute :: Policy
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(lambda path: not path.startswith("/"))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotAbsolute)  #125 (line in Coconut source)


def only(paths: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> Policy:  #132 (line in Coconut source)
    """
    only :: [(String, String)] -> Policy
    -- these paths, as these files
    """  #136 (line in Coconut source)
    return Policy(_coconut_complex_partial(lookup, {1: paths}, 2, ()))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(only)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def staticPolicy(chosen: Policy) -> Middleware:  #140 (line in Coconut source)
    """
    staticPolicy :: Policy -> Middleware
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(unsafeStaticPolicy)((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), isNotAbsolute()), chosen))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticPolicy)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def unsafeStaticPolicy(chosen: Policy) -> Middleware:  #147 (line in Coconut source)
    """
    unsafeStaticPolicy :: Policy -> Middleware
    -- without making sure that the path stays in the folder
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(unsafeStaticPolicyWithOptions)(defaultOptions, chosen)  #152 (line in Coconut source)


# With caching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeStaticPolicy)  #147 (line in Coconut source)


class FileMeta(_coconut.NamedTuple("FileMeta", [("fm_lastModified", 'bytes'), ("fm_etag", 'bytes'), ("fm_fileName", 'str')])):  #158 (line in Coconut source)
    """
    data FileMeta = FileMeta {fm_lastModified :: ByteString, fm_etag :: ByteString, fm_fileName :: FilePath}
    """  #161 (line in Coconut source)


    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('fm_lastModified', 'fm_etag', 'fm_fileName')  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        fm_lastModified: bytes  #158 (line in Coconut source)
        fm_etag: bytes  #158 (line in Coconut source)
        fm_fileName: str  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fm_lastModified, fm_etag, fm_fileName,) = _coconut.data_field_getters(3)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fm_lastModified', 'fm_etag', 'fm_fileName'))  #158 (line in Coconut source)

class _coconut_union_CachingStrategy(_coconut.union_base):  #164 (line in Coconut source)
    """
    data CachingStrategy = NoCaching | PublicStaticCaching | CustomCaching (FileMeta -> RequestHeaders)
    -- PublicStaticCaching lets anyone keep a file for some minutes, and then ask
    --  whether it's changed
    """  #169 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoCaching], _coconut.typing.Type[PublicStaticCaching], _coconut.typing.Type[CustomCaching]], ...]]'  #164 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CachingStrategy]]'  #164 (line in Coconut source)
    else:  #164 (line in Coconut source)
        _coconut_union_variants = ('NoCaching', 'PublicStaticCaching', 'CustomCaching')  #164 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CachingStrategy = _coconut.class_named(_coconut_py_str('CachingStrategy'))(_coconut_union_CachingStrategy)  #164 (line in Coconut source)
class NoCaching(_coconut_union_CachingStrategy, _coconut.collections.namedtuple("NoCaching", ()), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ()  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)

class PublicStaticCaching(_coconut_union_CachingStrategy, _coconut.collections.namedtuple("PublicStaticCaching", ()), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ()  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)

class CustomCaching(_coconut_union_CachingStrategy, _coconut.NamedTuple("CustomCaching", [("headers_for", '_coconut.typing.Callable[[FileMeta], _coconut.typing.Sequence[Header]]')]), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('headers_for',)  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        headers_for: _coconut.typing.Callable[[FileMeta], _coconut.typing.Sequence[Header]]  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers_for,) = _coconut.data_field_getters(1)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers_for',))  #172 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    CachingStrategy = NoCaching | PublicStaticCaching | CustomCaching  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    _coconut_union_CachingStrategy.__union_variants__ = (NoCaching, PublicStaticCaching, CustomCaching)  #164 (line in Coconut source)
    _coconut_union_CachingStrategy.__union__ = _coconut_union_CachingStrategy  #164 (line in Coconut source)
    CachingStrategy = _coconut_union_CachingStrategy  #164 (line in Coconut source)

class CacheContainer(_coconut.NamedTuple("CacheContainer", [("meta_for", '_coconut.typing.Optional[(_coconut.typing.Callable[[str], FileMeta])]'), ("strategy", 'CachingStrategy')])):  #175 (line in Coconut source)
    """
    data CacheContainer
    -- see initCaching
    """  #179 (line in Coconut source)


    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('meta_for', 'strategy')  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        meta_for: _coconut.typing.Optional[(_coconut.typing.Callable[[str], FileMeta])]  #175 (line in Coconut source)
        strategy: CachingStrategy  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (meta_for, strategy,) = _coconut.data_field_getters(2)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('meta_for', 'strategy'))  #175 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def initCaching(strategy: CachingStrategy) -> IO[CacheContainer]:  #182 (line in Coconut source)
    """
    initCaching :: CachingStrategy -> IO CacheContainer
    -- which remembers what's in each file for as long as it isn't modified
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #187 (line in Coconut source)
        lambda: CacheContainer(  #188 (line in Coconut source)
            _coconut_partial(_meta_for, _functools.lru_cache(maxsize=200)(_file_meta)), strategy))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initCaching)  #182 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _meta_for(  #194 (line in Coconut source)
    remembered: _coconut.typing.Callable[[str, int, int], FileMeta],  #195 (line in Coconut source)
    path: str  #196 (line in Coconut source)
    ) -> FileMeta:  #197 (line in Coconut source)
    _coconut_where_info_0 = _os.stat(path)  #198 (line in Coconut source)


    return _coconut_tail_call_of(remembered)(path, _coconut_where_info_0.st_mtime_ns, _coconut_where_info_0.st_size)  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_meta_for)  #194 (line in Coconut source)


def _file_meta(path: str, modified: int, _size: int) -> FileMeta:  #201 (line in Coconut source)
    with open(path, "rb") as contents:  #202 (line in Coconut source)
        digest = _hashlib.sha1(contents.read(), usedforsecurity=False).hexdigest()  #203 (line in Coconut source)
    return FileMeta(  #204 (line in Coconut source)
        _email.formatdate(modified // 10**9, usegmt=True).encode(),  #205 (line in Coconut source)
        f'"{digest}"'.encode(),  #206 (line in Coconut source)
        path)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_meta)  #201 (line in Coconut source)


def getMimeType(path: str) -> bytes:  #211 (line in Coconut source)
    """
    getMimeType :: FilePath -> MimeType
    -- by its extension
    """  #215 (line in Coconut source)
    _coconut_where_found_0 = defaultMimeLookup(path)  #217 (line in Coconut source)


    return _coconut_where_found_0 + b"; charset=utf-8" if _coconut_where_found_0.startswith(b"text/") else _coconut_where_found_0  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMimeType)  #211 (line in Coconut source)


class Options(_coconut.NamedTuple("Options", [("cacheContainer", 'CacheContainer'), ("mimeTypes", '_coconut.typing.Callable[[str], bytes]')])):  #220 (line in Coconut source)
    """
    data Options = Options {cacheContainer :: CacheContainer, mimeTypes :: FilePath -> MimeType}
    """  #226 (line in Coconut source)


    #: defaultOptions :: Options
    #: -- without caching
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('cacheContainer', 'mimeTypes')  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        cacheContainer: CacheContainer  #220 (line in Coconut source)
        mimeTypes: _coconut.typing.Callable[[str], bytes]  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cacheContainer, mimeTypes,) = _coconut.data_field_getters(2)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    def __new__(cls,  #220 (line in Coconut source)
        cacheContainer: CacheContainer=CacheContainer(None, NoCaching()),  #221 (line in Coconut source)
        mimeTypes: _coconut.typing.Callable[[str], bytes]=getMimeType):  #222 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cacheContainer, mimeTypes))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #220 (line in Coconut source)
        _field_defaults = {"cacheContainer": __new__.__defaults__[0], "mimeTypes": __new__.__defaults__[1]}  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cacheContainer', 'mimeTypes'))  #220 (line in Coconut source)

defaultOptions: Options = Options()  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def staticPolicyWithOptions(options: Options, chosen: Policy) -> Middleware:  #234 (line in Coconut source)
    """
    staticPolicyWithOptions :: Options -> Policy -> Middleware
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(unsafeStaticPolicyWithOptions)(options, (_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), isNotAbsolute()), chosen))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticPolicyWithOptions)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def staticWithOptions(options: Options) -> Middleware:  #241 (line in Coconut source)
    """
    staticWithOptions :: Options -> Middleware
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(staticPolicyWithOptions)(options, Policy(Just))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticWithOptions)  #241 (line in Coconut source)


def unsafeStaticPolicyWithOptions(options: Options, chosen: Policy) -> Middleware:  #248 (line in Coconut source)
    """
    unsafeStaticPolicyWithOptions :: Options -> Policy -> Middleware
    """  #251 (line in Coconut source)
    return lambda app: lambda req, respond: IO(lambda: _file_for(options, chosen, req)).__bind__(  #252 (line in Coconut source)
        lambda found: app(req, respond) if found is None else respond(found))  #253 (line in Coconut source)


#: static :: Middleware
#: -- the files in the folder that it's run from
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeStaticPolicyWithOptions)  #248 (line in Coconut source)


static: Middleware = staticPolicy(Policy(Just))  #259 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #259 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _file_for(options: Options, chosen: Policy, req: Request) -> _coconut.typing.Optional[Response]:  #262 (line in Coconut source)
    path = "/".join(req.pathInfo)  #263 (line in Coconut source)
    if req.requestMethod not in (b"GET", b"HEAD") or "\0" in path:  #264 (line in Coconut source)
        return None  #265 (line in Coconut source)
    _coconut_case_match_to_0 = chosen.tryPolicy(path)  #266 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #267 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #267 (line in Coconut source)
        found = _coconut_sentinel  #267 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #267 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #267 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #267 (line in Coconut source)
            _coconut_case_match_check_0 = True  #267 (line in Coconut source)
    if _coconut_case_match_check_0:  #267 (line in Coconut source)
        found = _coconut_match_set_name_found  #267 (line in Coconut source)
    if _coconut_case_match_check_0 and not (_os.path.isfile(found)):  #267 (line in Coconut source)
        _coconut_case_match_check_0 = False  #267 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            assert _os.path.isfile(found)  #267 (line in Coconut source)
        return _coconut_tail_call_of(_served)(options, req, found)  #268 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #269 (line in Coconut source)
        return None  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_for)  #262 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _served(options: Options, req: Request, path: str) -> Response:  #273 (line in Coconut source)
    meta_for, strategy = options.cacheContainer  #274 (line in Coconut source)
    if meta_for is None or (isinstance)(strategy, NoCaching):  #275 (line in Coconut source)
        return _coconut_tail_call_of(responseFile)(status200, [("Content-Type", options.mimeTypes(path)),], path)  #276 (line in Coconut source)
    else:  #277 (line in Coconut source)
        meta = meta_for(path)  #278 (line in Coconut source)
        headers = _cache_headers(strategy, meta)  #279 (line in Coconut source)
        if _has_it(meta, req):  #280 (line in Coconut source)
            return _coconut_tail_call_of(responseLBS)(status304, headers, b"")  #280 (line in Coconut source)
        return _coconut_tail_call_of(responseFile)(  #281 (line in Coconut source)
                status200, [("Content-Type", options.mimeTypes(path)), *headers], path)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_served)  #273 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _has_it(meta: FileMeta, req: Request) -> bool:  #287 (line in Coconut source)
    """Whether what the browser has already is the same."""  #288 (line in Coconut source)
    tags = lookup(hIfNoneMatch, req.requestHeaders)  #289 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #290 (line in Coconut source)
        lookup(hIfModifiedSince, req.requestHeaders) == Just(meta.fm_lastModified),  #291 (line in Coconut source)
        lambda given: meta.fm_etag in [  #292 (line in Coconut source)
            tag.strip().removeprefix(b"W/") for tag in given.split(b",")],  #293 (line in Coconut source)
        tags)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_it)  #287 (line in Coconut source)


if TYPE_CHECKING:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    def _cache_headers(strategy: CachingStrategy, meta: FileMeta) -> _coconut.typing.Sequence[Header]:  #299 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #299 (line in Coconut source)
            if _coconut.isinstance(strategy, NoCaching) or _coconut.isinstance(strategy, PublicStaticCaching) or _coconut.isinstance(strategy, CustomCaching):  #299 (line in Coconut source)
                pass  #299 (line in Coconut source)
            else:  #299 (line in Coconut source)
                _coconut.match_must_be_total(strategy)  #299 (line in Coconut source)
        if _coconut.isinstance(strategy, NoCaching):  #301 (line in Coconut source)
            return []  #301 (line in Coconut source)
        if _coconut.isinstance(strategy, PublicStaticCaching):  #302 (line in Coconut source)
            return [(hCacheControl, b"no-transform,public,max-age=300,s-maxage=900"),  #303 (line in Coconut source)
                (hLastModified, meta.fm_lastModified),  #304 (line in Coconut source)
                (hETag, meta.fm_etag),  #305 (line in Coconut source)
                (hVary, b"Accept-Encoding")]  #306 (line in Coconut source)
        if _coconut.isinstance(strategy, CustomCaching):  #308 (line in Coconut source)
            headers_for = strategy.headers_for  #308 (line in Coconut source)
            return headers_for(meta)  #308 (line in Coconut source)


        raise _coconut.NotImplementedError  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    @_coconut_match_params('1 strategy, meta', {"strategy": 'CachingStrategy', "meta": 'FileMeta', "return": '_coconut.typing.Sequence[Header]'})  #299 (line in Coconut source)
    def _cache_headers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #299 (line in Coconut source)
        if not _coconut_match_check_0:  #301 (line in Coconut source)
            if _coconut_match_args_len == 2:  #301 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, NoCaching):  #301 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is NoCaching and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, NoCaching, 'NoCaching', 0)  #301 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_0 = True  #301 (line in Coconut source)
            if _coconut_match_check_0:  #301 (line in Coconut source)

                return []  #301 (line in Coconut source)

        if not _coconut_match_check_0:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("meta" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #302 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("meta")  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PublicStaticCaching):  #302 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PublicStaticCaching and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, PublicStaticCaching, 'PublicStaticCaching', 0)  #302 (line in Coconut source)
                    _coconut_match_set_name_meta = _coconut_match_temp_4  #302 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_0 = True  #302 (line in Coconut source)
            if _coconut_match_check_0:  #302 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #302 (line in Coconut source)

                return [(hCacheControl, b"no-transform,public,max-age=300,s-maxage=900"),  #303 (line in Coconut source)
                    (hLastModified, meta.fm_lastModified),  #304 (line in Coconut source)
                    (hETag, meta.fm_etag),  #305 (line in Coconut source)
                    (hVary, b"Accept-Encoding")]  #306 (line in Coconut source)

        if not _coconut_match_check_0:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("meta" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #308 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("meta")  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CustomCaching):  #308 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is CustomCaching and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, CustomCaching, 'CustomCaching', 1)  #308 (line in Coconut source)
                    _coconut_match_set_name_meta = _coconut_match_temp_7  #308 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_headers_for = _coconut_match_temp_8[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_0 = True  #308 (line in Coconut source)
            if _coconut_match_check_0:  #308 (line in Coconut source)
                headers_for = _coconut_match_set_name_headers_for  #308 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #308 (line in Coconut source)

                return _coconut_tail_call_of(headers_for)(meta)  #308 (line in Coconut source)



        if _coconut_match_check_0 is False:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cache_headers', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)




__all__ = [  #311 (line in Coconut source)
    "Policy",  #312 (line in Coconut source)
    "policy",  #313 (line in Coconut source)
    "predicate",  #314 (line in Coconut source)
    "addBase",  #315 (line in Coconut source)
    "addSlash",  #316 (line in Coconut source)
    "hasPrefix",  #317 (line in Coconut source)
    "hasSuffix",  #318 (line in Coconut source)
    "contains",  #319 (line in Coconut source)
    "noDots",  #320 (line in Coconut source)
    "isNotAbsolute",  #321 (line in Coconut source)
    "only",  #322 (line in Coconut source)
    "staticPolicy",  #323 (line in Coconut source)
    "unsafeStaticPolicy",  #324 (line in Coconut source)
    "FileMeta",  #325 (line in Coconut source)
    "CachingStrategy",  #326 (line in Coconut source)
    "CacheContainer",  #327 (line in Coconut source)
    "initCaching",  #328 (line in Coconut source)
    "getMimeType",  #329 (line in Coconut source)
    "Options",  #330 (line in Coconut source)
    "defaultOptions",  #331 (line in Coconut source)
    "staticPolicyWithOptions",  #332 (line in Coconut source)
    "staticWithOptions",  #333 (line in Coconut source)
    "unsafeStaticPolicyWithOptions",  #334 (line in Coconut source)
    "static", "_coconut_op_U3e_U2d_U3e",  #335 (line in Coconut source)
    "NoCaching",  #337 (line in Coconut source)
    "PublicStaticCaching",  #338 (line in Coconut source)
    "CustomCaching"]  #339 (line in Coconut source)
