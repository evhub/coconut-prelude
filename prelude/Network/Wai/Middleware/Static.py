#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0b6f32e

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



class Policy(_coconut.typing.NamedTuple("Policy", [("tryPolicy", '_coconut.typing.Callable[[str], Maybe[str]]')])):  #39 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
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
        return Policy(lambda path: (alt)(self.tryPolicy(path), other.tryPolicy(path)))  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __empty__() -> Policy:  #54 (line in Coconut source)
        return Policy(const(nothing))  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tryPolicy',))  #54 (line in Coconut source)

def _coconut_op_U3e_U2d_U3e(first: Policy, second: Policy) -> Policy:  #57 (line in Coconut source)
    """
    (>->) :: Policy -> Policy -> Policy
    """  #60 (line in Coconut source)
    return Policy(lambda path: (bind)(first.tryPolicy(path), second.tryPolicy))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2d_U3e)  #57 (line in Coconut source)


def policy(func: _coconut.typing.Callable[[str], Maybe[str]]) -> Policy:  #64 (line in Coconut source)
    """
    policy :: (String -> Maybe String) -> Policy
    """  #67 (line in Coconut source)
    return Policy(func)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(policy)  #64 (line in Coconut source)


def predicate(pred: _coconut.typing.Callable[[str], bool]) -> Policy:  #71 (line in Coconut source)
    """
    predicate :: (String -> Bool) -> Policy
    """  #74 (line in Coconut source)
    return Policy(lambda path: Just(path) if pred(path) else nothing)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(predicate)  #71 (line in Coconut source)


def addBase(base: str) -> Policy:  #78 (line in Coconut source)
    """
    addBase :: String -> Policy
    -- the folder that the files are in
    """  #82 (line in Coconut source)
    return Policy(lambda path: Just(_os.path.join(base, path)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBase)  #78 (line in Coconut source)


def addSlash() -> Policy:  #86 (line in Coconut source)
    """
    addSlash :: Policy
    -- puts a slash before the path, if there isn't one
    """  #90 (line in Coconut source)
    return Policy(lambda path: Just(path if path.startswith("/") else "/" + path))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSlash)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def hasPrefix(prefix: str) -> Policy:  #94 (line in Coconut source)
    """
    hasPrefix :: String -> Policy
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(_coconut.operator.methodcaller("startswith", prefix))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasPrefix)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def hasSuffix(suffix: str) -> Policy:  #101 (line in Coconut source)
    """
    hasSuffix :: String -> Policy
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(_coconut.operator.methodcaller("endswith", suffix))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasSuffix)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def contains(piece: str) -> Policy:  #108 (line in Coconut source)
    """
    contains :: String -> Policy
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(predicate)((_coconut_partial(_coconut_in, piece)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def noDots() -> Policy:  #115 (line in Coconut source)
    """
    noDots :: Policy
    -- nothing with ".." in it, which could be a way out of the folder
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(predicate)((_coconut_partial(_coconut_not_in, "..")))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noDots)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def isNotAbsolute() -> Policy:  #123 (line in Coconut source)
    """
    isNotAbsolute :: Policy
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(lambda path: not path.startswith("/"))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotAbsolute)  #123 (line in Coconut source)


def only(paths: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> Policy:  #130 (line in Coconut source)
    """
    only :: [(String, String)] -> Policy
    -- these paths, as these files
    """  #134 (line in Coconut source)
    return Policy(_coconut_complex_partial(lookup, {1: paths}, 2, ()))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(only)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def staticPolicy(chosen: Policy) -> Middleware:  #138 (line in Coconut source)
    """
    staticPolicy :: Policy -> Middleware
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(unsafeStaticPolicy)((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), isNotAbsolute()), chosen))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticPolicy)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def unsafeStaticPolicy(chosen: Policy) -> Middleware:  #145 (line in Coconut source)
    """
    unsafeStaticPolicy :: Policy -> Middleware
    -- without making sure that the path stays in the folder
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(unsafeStaticPolicyWithOptions)(defaultOptions, chosen)  #150 (line in Coconut source)


# With caching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeStaticPolicy)  #145 (line in Coconut source)


class FileMeta(_coconut.typing.NamedTuple("FileMeta", [("fm_lastModified", 'bytes'), ("fm_etag", 'bytes'), ("fm_fileName", 'str')])):  #156 (line in Coconut source)
    """
    data FileMeta = FileMeta {fm_lastModified :: ByteString, fm_etag :: ByteString, fm_fileName :: FilePath}
    """  #159 (line in Coconut source)


    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('fm_lastModified', 'fm_etag', 'fm_fileName')  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        fm_lastModified: bytes  #156 (line in Coconut source)
        fm_etag: bytes  #156 (line in Coconut source)
        fm_fileName: str  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fm_lastModified, fm_etag, fm_fileName,) = _coconut.data_field_getters(3)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fm_lastModified', 'fm_etag', 'fm_fileName'))  #156 (line in Coconut source)

class _coconut_union_CachingStrategy(_coconut.union_base):  #162 (line in Coconut source)
    """
    data CachingStrategy = NoCaching | PublicStaticCaching | CustomCaching (FileMeta -> RequestHeaders)
    -- PublicStaticCaching lets anyone keep a file for some minutes, and then ask
    --  whether it's changed
    """  #167 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    if TYPE_CHECKING:  #162 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoCaching], _coconut.typing.Type[PublicStaticCaching], _coconut.typing.Type[CustomCaching]], ...]]'  #162 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CachingStrategy]]'  #162 (line in Coconut source)
    else:  #162 (line in Coconut source)
        _coconut_union_variants = ('NoCaching', 'PublicStaticCaching', 'CustomCaching')  #162 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CachingStrategy'))(_coconut_union_CachingStrategy)  #162 (line in Coconut source)
class NoCaching(_coconut_union_CachingStrategy, _coconut.collections.namedtuple("NoCaching", ()), _coconut.union_variant):  #168 (line in Coconut source)
    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ()  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)

class PublicStaticCaching(_coconut_union_CachingStrategy, _coconut.collections.namedtuple("PublicStaticCaching", ()), _coconut.union_variant):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ()  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)

class CustomCaching(_coconut_union_CachingStrategy, _coconut.typing.NamedTuple("CustomCaching", [("headers_for", '_coconut.typing.Callable[[FileMeta], _coconut.typing.Sequence[Header]]')]), _coconut.union_variant):  #170 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('headers_for',)  #170 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        headers_for: _coconut.typing.Callable[[FileMeta], _coconut.typing.Sequence[Header]]  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers_for,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers_for',))  #170 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    CachingStrategy = NoCaching | PublicStaticCaching | CustomCaching  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    _coconut_union_CachingStrategy.__union_variants__ = (NoCaching, PublicStaticCaching, CustomCaching)  #162 (line in Coconut source)
    _coconut_union_CachingStrategy.__union__ = _coconut_union_CachingStrategy  #162 (line in Coconut source)
    CachingStrategy = _coconut_union_CachingStrategy  #162 (line in Coconut source)

class CacheContainer(_coconut.typing.NamedTuple("CacheContainer", [("meta_for", '_coconut.typing.Optional[(_coconut.typing.Callable[[str], FileMeta])]'), ("strategy", 'CachingStrategy')])):  #173 (line in Coconut source)
    """
    data CacheContainer
    -- see initCaching
    """  #177 (line in Coconut source)


    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('meta_for', 'strategy')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        meta_for: _coconut.typing.Optional[(_coconut.typing.Callable[[str], FileMeta])]  #173 (line in Coconut source)
        strategy: CachingStrategy  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (meta_for, strategy,) = _coconut.data_field_getters(2)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('meta_for', 'strategy'))  #173 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def initCaching(strategy: CachingStrategy) -> IO[CacheContainer]:  #180 (line in Coconut source)
    """
    initCaching :: CachingStrategy -> IO CacheContainer
    -- which remembers what's in each file for as long as it isn't modified
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: CacheContainer(_coconut_partial(_meta_for, _functools.lru_cache(maxsize=200)(_file_meta)), strategy))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initCaching)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _meta_for(remembered: _coconut.typing.Callable[[str, int, int], FileMeta], path: str) -> FileMeta:  #188 (line in Coconut source)
    _coconut_where_info_0 = _os.stat(path)  #189 (line in Coconut source)


    return _coconut_tail_call_of(remembered)(path, _coconut_where_info_0.st_mtime_ns, _coconut_where_info_0.st_size)  #188 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_meta_for)  #188 (line in Coconut source)


def _file_meta(path: str, modified: int, _size: int) -> FileMeta:  #192 (line in Coconut source)
    with open(path, "rb") as contents:  #193 (line in Coconut source)
        digest = _hashlib.sha1(contents.read(), usedforsecurity=False).hexdigest()  #194 (line in Coconut source)
    return FileMeta(_email.formatdate(modified // 10**9, usegmt=True).encode(), f'"{digest}"'.encode(), path)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_meta)  #192 (line in Coconut source)


def getMimeType(path: str) -> bytes:  #198 (line in Coconut source)
    """
    getMimeType :: FilePath -> MimeType
    -- by its extension
    """  #202 (line in Coconut source)
    _coconut_where_found_0 = defaultMimeLookup(path)  #204 (line in Coconut source)


    return _coconut_where_found_0 + b"; charset=utf-8" if _coconut_where_found_0.startswith(b"text/") else _coconut_where_found_0  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMimeType)  #198 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("cacheContainer", 'CacheContainer'), ("mimeTypes", '_coconut.typing.Callable[[str], bytes]')])):  #207 (line in Coconut source)
    """
    data Options = Options {cacheContainer :: CacheContainer, mimeTypes :: FilePath -> MimeType}
    """  #213 (line in Coconut source)


#: defaultOptions :: Options
#: -- without caching
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('cacheContainer', 'mimeTypes')  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        cacheContainer: CacheContainer  #207 (line in Coconut source)
        mimeTypes: _coconut.typing.Callable[[str], bytes]  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cacheContainer, mimeTypes,) = _coconut.data_field_getters(2)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    def __new__(cls,  #207 (line in Coconut source)
        cacheContainer: CacheContainer=CacheContainer(None, NoCaching()),  #208 (line in Coconut source)
        mimeTypes: _coconut.typing.Callable[[str], bytes]=getMimeType):  #209 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cacheContainer, mimeTypes))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #207 (line in Coconut source)
        _field_defaults = {"cacheContainer": __new__.__defaults__[0], "mimeTypes": __new__.__defaults__[1]}  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cacheContainer', 'mimeTypes'))  #207 (line in Coconut source)

defaultOptions: Options = Options()  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def staticPolicyWithOptions(options: Options, chosen: Policy) -> Middleware:  #221 (line in Coconut source)
    """
    staticPolicyWithOptions :: Options -> Policy -> Middleware
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(unsafeStaticPolicyWithOptions)(options, (_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), isNotAbsolute()), chosen))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticPolicyWithOptions)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def staticWithOptions(options: Options) -> Middleware:  #228 (line in Coconut source)
    """
    staticWithOptions :: Options -> Middleware
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(staticPolicyWithOptions)(options, Policy(Just))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticWithOptions)  #228 (line in Coconut source)


def unsafeStaticPolicyWithOptions(options: Options, chosen: Policy) -> Middleware:  #235 (line in Coconut source)
    """
    unsafeStaticPolicyWithOptions :: Options -> Policy -> Middleware
    """  #238 (line in Coconut source)
    return lambda app: lambda req, respond: IO(lambda: _file_for(options, chosen, req)).__bind__(  #239 (line in Coconut source)
        lambda found: app(req, respond) if found is None else respond(found))  #240 (line in Coconut source)


#: static :: Middleware
#: -- the files in the folder that it's run from
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeStaticPolicyWithOptions)  #235 (line in Coconut source)


static: Middleware = staticPolicy(Policy(Just))  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _file_for(options: Options, chosen: Policy, req: Request) -> _coconut.typing.Optional[Response]:  #249 (line in Coconut source)
    path = "/".join(req.pathInfo)  #250 (line in Coconut source)
    if req.requestMethod not in (b"GET", b"HEAD") or "\0" in path:  #251 (line in Coconut source)
        return None  #252 (line in Coconut source)
    _coconut_case_match_to_0 = chosen.tryPolicy(path)  #253 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #254 (line in Coconut source)
    if TYPE_CHECKING:  #254 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #254 (line in Coconut source)
        found = _coconut_sentinel  #254 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #254 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #254 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #254 (line in Coconut source)
            _coconut_case_match_check_0 = True  #254 (line in Coconut source)
    if _coconut_case_match_check_0:  #254 (line in Coconut source)
        found = _coconut_match_set_name_found  #254 (line in Coconut source)
    if _coconut_case_match_check_0 and not (_os.path.isfile(found)):  #254 (line in Coconut source)
        _coconut_case_match_check_0 = False  #254 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            assert _os.path.isfile(found)  #254 (line in Coconut source)
        return _coconut_tail_call_of(_served)(options, req, found)  #255 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #256 (line in Coconut source)
        return None  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_for)  #249 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _served(options: Options, req: Request, path: str) -> Response:  #260 (line in Coconut source)
    meta_for, strategy = options.cacheContainer  #261 (line in Coconut source)
    if meta_for is None or (isinstance)(strategy, NoCaching):  #262 (line in Coconut source)
        return _coconut_tail_call_of(responseFile)(status200, [("Content-Type", options.mimeTypes(path)),], path)  #263 (line in Coconut source)
    else:  #264 (line in Coconut source)
        meta = meta_for(path)  #265 (line in Coconut source)
        headers = _cache_headers(strategy, meta)  #266 (line in Coconut source)
        if _has_it(meta, req):  #267 (line in Coconut source)
            return _coconut_tail_call_of(responseLBS)(status304, headers, b"")  #267 (line in Coconut source)
        return _coconut_tail_call_of(responseFile)(status200, [("Content-Type", options.mimeTypes(path)), *headers], path)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_served)  #260 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _has_it(meta: FileMeta, req: Request) -> bool:  #272 (line in Coconut source)
    """Whether what the browser has already is the same."""  #273 (line in Coconut source)
    tags = lookup(hIfNoneMatch, req.requestHeaders)  #274 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #275 (line in Coconut source)
        lookup(hIfModifiedSince, req.requestHeaders) == Just(meta.fm_lastModified),  #276 (line in Coconut source)
        lambda given: meta.fm_etag in [tag.strip().removeprefix(b"W/") for tag in given.split(b",")],  #277 (line in Coconut source)
        tags)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_it)  #272 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def _cache_headers(strategy: CachingStrategy, meta: FileMeta) -> _coconut.typing.Sequence[Header]:  #282 (line in Coconut source)

        if _coconut.isinstance(strategy, NoCaching):  #284 (line in Coconut source)
            return []  #284 (line in Coconut source)
        if _coconut.isinstance(strategy, PublicStaticCaching):  #285 (line in Coconut source)
            return [(hCacheControl, b"no-transform,public,max-age=300,s-maxage=900"),  #286 (line in Coconut source)
                (hLastModified, meta.fm_lastModified),  #287 (line in Coconut source)
                (hETag, meta.fm_etag),  #288 (line in Coconut source)
                (hVary, b"Accept-Encoding")]  #289 (line in Coconut source)
        if _coconut.isinstance(strategy, CustomCaching):  #291 (line in Coconut source)
            headers_for = strategy.headers_for  #291 (line in Coconut source)
            return headers_for(meta)  #291 (line in Coconut source)


        raise _coconut.NotImplementedError  #282 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(strategy: CachingStrategy, meta: FileMeta) -> None:  #282 (line in Coconut source)
        if _coconut.isinstance(strategy, NoCaching) or _coconut.isinstance(strategy, PublicStaticCaching) or _coconut.isinstance(strategy, CustomCaching):  #282 (line in Coconut source)
            pass  #282 (line in Coconut source)
        else:  #282 (line in Coconut source)
            _coconut.match_must_be_total(strategy)  #282 (line in Coconut source)

else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('1 strategy, meta', {"strategy": 'CachingStrategy', "meta": 'FileMeta', "return": '_coconut.typing.Sequence[Header]'})  #283 (line in Coconut source)
    def _cache_headers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_0:  #284 (line in Coconut source)
            if _coconut_match_args_len == 2:  #284 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, NoCaching):  #284 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is NoCaching and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, NoCaching, 'NoCaching', 0)  #284 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_0 = True  #284 (line in Coconut source)
            if _coconut_match_check_0:  #284 (line in Coconut source)

                return []  #284 (line in Coconut source)

        if not _coconut_match_check_0:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("meta" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("meta")  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PublicStaticCaching):  #285 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is PublicStaticCaching and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, PublicStaticCaching, 'PublicStaticCaching', 0)  #285 (line in Coconut source)
                    _coconut_match_set_name_meta = _coconut_match_temp_4  #285 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_0 = True  #285 (line in Coconut source)
            if _coconut_match_check_0:  #285 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #285 (line in Coconut source)

                return [(hCacheControl, b"no-transform,public,max-age=300,s-maxage=900"),  #286 (line in Coconut source)
                    (hLastModified, meta.fm_lastModified),  #287 (line in Coconut source)
                    (hETag, meta.fm_etag),  #288 (line in Coconut source)
                    (hVary, b"Accept-Encoding")]  #289 (line in Coconut source)

        if not _coconut_match_check_0:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("meta" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #291 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("meta")  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CustomCaching):  #291 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is CustomCaching and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, CustomCaching, 'CustomCaching', 1)  #291 (line in Coconut source)
                    _coconut_match_set_name_meta = _coconut_match_temp_7  #291 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #291 (line in Coconut source)
                        _coconut_match_set_name_headers_for = _coconut_match_temp_8[0]  #291 (line in Coconut source)
                        if not _coconut_match_kwargs:  #291 (line in Coconut source)
                            _coconut_match_check_0 = True  #291 (line in Coconut source)
            if _coconut_match_check_0:  #291 (line in Coconut source)
                headers_for = _coconut_match_set_name_headers_for  #291 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #291 (line in Coconut source)

                return _coconut_tail_call_of(headers_for)(meta)  #291 (line in Coconut source)



        if _coconut_match_check_0 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cache_headers:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




__all__ = [  #294 (line in Coconut source)
    "Policy",  #295 (line in Coconut source)
    "policy",  #296 (line in Coconut source)
    "predicate",  #297 (line in Coconut source)
    "addBase",  #298 (line in Coconut source)
    "addSlash",  #299 (line in Coconut source)
    "hasPrefix",  #300 (line in Coconut source)
    "hasSuffix",  #301 (line in Coconut source)
    "contains",  #302 (line in Coconut source)
    "noDots",  #303 (line in Coconut source)
    "isNotAbsolute",  #304 (line in Coconut source)
    "only",  #305 (line in Coconut source)
    "staticPolicy",  #306 (line in Coconut source)
    "unsafeStaticPolicy",  #307 (line in Coconut source)
    "FileMeta",  #308 (line in Coconut source)
    "CachingStrategy",  #309 (line in Coconut source)
    "CacheContainer",  #310 (line in Coconut source)
    "initCaching",  #311 (line in Coconut source)
    "getMimeType",  #312 (line in Coconut source)
    "Options",  #313 (line in Coconut source)
    "defaultOptions",  #314 (line in Coconut source)
    "staticPolicyWithOptions",  #315 (line in Coconut source)
    "staticWithOptions",  #316 (line in Coconut source)
    "unsafeStaticPolicyWithOptions",  #317 (line in Coconut source)
    "static", "_coconut_op_U3e_U2d_U3e",  #318 (line in Coconut source)
    "NoCaching",  #320 (line in Coconut source)
    "PublicStaticCaching",  #321 (line in Coconut source)
    "CustomCaching"]  #322 (line in Coconut source)
