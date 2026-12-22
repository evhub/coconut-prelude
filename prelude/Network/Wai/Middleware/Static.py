#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x724e2a7c

# Compiled with Coconut version 3.4.0-post_dev20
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import os as _os  #14 (line in Coconut source)

from prelude.base.classes import alt  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.List import lookup  #18 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #19 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #20 (line in Coconut source)
from prelude.Network.Wai import Middleware  #21 (line in Coconut source)
from prelude.Network.Wai import Request  #21 (line in Coconut source)
from prelude.Network.Wai import Response  #21 (line in Coconut source)
from prelude.Network.Wai import responseFile  #21 (line in Coconut source)



class Policy(_coconut.typing.NamedTuple("Policy", [("tryPolicy", '_coconut.typing.Callable[[str], Maybe[str]]')])):  #26 (line in Coconut source)
    """
    newtype Policy = Policy {tryPolicy :: String -> Maybe String}
    -- (>->) gives the result of the first to the second, and (<|>) tries the
    --  second if the first gives Nothing
    """  #31 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('tryPolicy',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        tryPolicy: _coconut.typing.Callable[[str], Maybe[str]]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tryPolicy,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __mappend__(self, other: Policy) -> Policy:  #33 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3e_U2d_U3e))(self, other)  #33 (line in Coconut source)


    @staticmethod  #35 (line in Coconut source)
    def __mempty__() -> Policy:  #36 (line in Coconut source)
        return Policy(Just)  #36 (line in Coconut source)


    def __alt__(self, other: Policy) -> Policy:  #38 (line in Coconut source)
        return Policy(lambda path: (alt)(self.tryPolicy(path), other.tryPolicy(path)))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __empty__() -> Policy:  #41 (line in Coconut source)
        return Policy(const(nothing))  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tryPolicy',))  #41 (line in Coconut source)

def _coconut_op_U3e_U2d_U3e(first: Policy, second: Policy) -> Policy:  #44 (line in Coconut source)
    """
    (>->) :: Policy -> Policy -> Policy
    """  #47 (line in Coconut source)
    return Policy(lambda path: (bind)(first.tryPolicy(path), second.tryPolicy))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2d_U3e)  #44 (line in Coconut source)


def policy(func: _coconut.typing.Callable[[str], Maybe[str]]) -> Policy:  #51 (line in Coconut source)
    """
    policy :: (String -> Maybe String) -> Policy
    """  #54 (line in Coconut source)
    return Policy(func)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(policy)  #51 (line in Coconut source)


def predicate(pred: _coconut.typing.Callable[[str], bool]) -> Policy:  #58 (line in Coconut source)
    """
    predicate :: (String -> Bool) -> Policy
    """  #61 (line in Coconut source)
    return Policy(lambda path: Just(path) if pred(path) else nothing)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(predicate)  #58 (line in Coconut source)


def addBase(base: str) -> Policy:  #65 (line in Coconut source)
    """
    addBase :: String -> Policy
    -- the folder that the files are in
    """  #69 (line in Coconut source)
    return Policy(lambda path: Just(_os.path.join(base, path)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBase)  #65 (line in Coconut source)


def addSlash() -> Policy:  #73 (line in Coconut source)
    """
    addSlash :: Policy
    -- puts a slash before the path, if there isn't one
    """  #77 (line in Coconut source)
    return Policy(lambda path: Just(path if path.startswith("/") else "/" + path))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSlash)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def hasPrefix(prefix: str) -> Policy:  #81 (line in Coconut source)
    """
    hasPrefix :: String -> Policy
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(_coconut.operator.methodcaller("startswith", prefix))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasPrefix)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def hasSuffix(suffix: str) -> Policy:  #88 (line in Coconut source)
    """
    hasSuffix :: String -> Policy
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(_coconut.operator.methodcaller("endswith", suffix))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasSuffix)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def contains(piece: str) -> Policy:  #95 (line in Coconut source)
    """
    contains :: String -> Policy
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(predicate)((_coconut_partial(_coconut_in, piece)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def noDots() -> Policy:  #102 (line in Coconut source)
    """
    noDots :: Policy
    -- nothing with ".." in it, which could be a way out of the folder
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(predicate)((_coconut_partial(_coconut_not_in, "..")))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noDots)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def isNotAbsolute() -> Policy:  #110 (line in Coconut source)
    """
    isNotAbsolute :: Policy
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(predicate)(lambda path: not path.startswith("/"))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotAbsolute)  #110 (line in Coconut source)


def only(paths: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> Policy:  #117 (line in Coconut source)
    """
    only :: [(String, String)] -> Policy
    -- these paths, as these files
    """  #121 (line in Coconut source)
    return Policy(_coconut_complex_partial(lookup, {1: paths}, 2, ()))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(only)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def staticPolicy(chosen: Policy) -> Middleware:  #125 (line in Coconut source)
    """
    staticPolicy :: Policy -> Middleware
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(unsafeStaticPolicy)((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), isNotAbsolute()), chosen))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticPolicy)  #125 (line in Coconut source)


def unsafeStaticPolicy(chosen: Policy) -> Middleware:  #132 (line in Coconut source)
    """
    unsafeStaticPolicy :: Policy -> Middleware
    -- without making sure that the path stays in the folder
    """  #136 (line in Coconut source)
    return lambda app: lambda req, respond: app(req, respond) if (found := _file_for(chosen, req)) is None else respond(found)  #137 (line in Coconut source)


#: static :: Middleware
#: -- the files in the folder that it's run from
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeStaticPolicy)  #132 (line in Coconut source)


static: Middleware = staticPolicy(Policy(Just))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _file_for(chosen: Policy, req: Request) -> _coconut.typing.Optional[Response]:  #145 (line in Coconut source)
    path = "/".join(req.pathInfo)  #146 (line in Coconut source)
    if req.requestMethod not in (b"GET", b"HEAD") or "\0" in path:  #147 (line in Coconut source)
        return None  #148 (line in Coconut source)
    _coconut_case_match_to_0 = chosen.tryPolicy(path)  #149 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #150 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #150 (line in Coconut source)
        found = _coconut_sentinel  #150 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #150 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #150 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #150 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #150 (line in Coconut source)
            _coconut_case_match_check_0 = True  #150 (line in Coconut source)
    if _coconut_case_match_check_0:  #150 (line in Coconut source)
        found = _coconut_match_set_name_found  #150 (line in Coconut source)
    if _coconut_case_match_check_0 and not (_os.path.isfile(found)):  #150 (line in Coconut source)
        _coconut_case_match_check_0 = False  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            assert _os.path.isfile(found)  #150 (line in Coconut source)
        return _coconut_tail_call_of(responseFile)(status200, [("Content-Type", _content_type(found)),], found)  #151 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
        return None  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_for)  #145 (line in Coconut source)


def _content_type(path: str) -> bytes:  #156 (line in Coconut source)
    _coconut_where_found_0 = defaultMimeLookup(path)  #158 (line in Coconut source)


    return _coconut_where_found_0 + b"; charset=utf-8" if _coconut_where_found_0.startswith(b"text/") else _coconut_where_found_0  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content_type)  #156 (line in Coconut source)


__all__ = [  #161 (line in Coconut source)
    "Policy", "_coconut_op_U3e_U2d_U3e",  #162 (line in Coconut source)
    "policy",  #164 (line in Coconut source)
    "predicate",  #165 (line in Coconut source)
    "addBase",  #166 (line in Coconut source)
    "addSlash",  #167 (line in Coconut source)
    "hasPrefix",  #168 (line in Coconut source)
    "hasSuffix",  #169 (line in Coconut source)
    "contains",  #170 (line in Coconut source)
    "noDots",  #171 (line in Coconut source)
    "isNotAbsolute",  #172 (line in Coconut source)
    "only",  #173 (line in Coconut source)
    "staticPolicy",  #174 (line in Coconut source)
    "unsafeStaticPolicy",  #175 (line in Coconut source)
    "static", "_coconut_op_U3e_U2d_U3e"]  #176 (line in Coconut source)
