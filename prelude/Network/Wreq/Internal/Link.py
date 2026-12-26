#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8145f60a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/Wreq/Internal/Link.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Network.Wreq.Internal.Link: parses Link headers."""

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



from prelude.base.classes import fmap  #3 (line in Coconut source)
from prelude.base.do_notation import do  #4 (line in Coconut source)
from prelude.base.types import either  #5 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import Parser  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import anyChar  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import char  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import endOfInput  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import inClass  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import many_  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import parseOnly  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import peekChar_  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import sepBy1  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import skipSpace  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import takeTill  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import takeWhile1  #6 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import takeWhile  #6 (line in Coconut source)
from prelude.Network.Wreq.Types import Link  #21 (line in Coconut source)


_is_token = inClass("!#$%&'()*+./0-9:<=>?@a-zA-Z[]^_`{|}~-")  #24 (line in Coconut source)
_is_name = inClass("a-zA-Z0-9!#$&+.^_`|~*-")  #25 (line in Coconut source)


#: a backslash is only special before itself or a quote
_escaped: Parser[bytes] = (fmap)(  #29 (line in Coconut source)
    lambda c: c.encode("latin-1") if c in '\\"' else b"\\" + c.encode("latin-1"),  #30 (line in Coconut source)
    char("\\").__bind__(lambda _: anyChar))  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)

_quoted_string: Parser[bytes] = (  #33 (line in Coconut source)
    char('"').__bind__(lambda _: many_(takeWhile1(lambda c: c not in '"\\').__alt__(_escaped))).__bind__(  #34 (line in Coconut source)
        lambda parts: (fmap)(lambda _: b"".join(parts), char('"'))))  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


@do  #40 (line in Coconut source)
async def _param() -> Parser[(_coconut.typing.Tuple[bytes, bytes])]:  #41 (line in Coconut source)
    await char(";")  #42 (line in Coconut source)
    await skipSpace  #43 (line in Coconut source)
    name = await takeWhile1(_is_name)  #44 (line in Coconut source)
    await skipSpace  #45 (line in Coconut source)
    await char("=")  #46 (line in Coconut source)
    await skipSpace  #47 (line in Coconut source)
    c = await peekChar_  #48 (line in Coconut source)
    value = await (_quoted_string if c == '"' else takeWhile(_is_token))  #49 (line in Coconut source)
    return (fmap)(lambda _: (name, value), skipSpace)  #50 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #40 (line in Coconut source)


@do  #53 (line in Coconut source)
async def _link() -> Parser[Link]:  #54 (line in Coconut source)
    await char("<")  #55 (line in Coconut source)
    url = await takeTill(_coconut_complex_partial(_coconut.operator.eq, {1: ">"}, 2, ()))  #56 (line in Coconut source)
    await char(">")  #57 (line in Coconut source)
    await skipSpace  #58 (line in Coconut source)
    return (fmap)(_coconut_partial(Link, url), many_(_param()))  #59 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_link)  #53 (line in Coconut source)


_links: Parser[_coconut.typing.Sequence[Link]] = sepBy1(  #62 (line in Coconut source)
    _link().__bind__(lambda link: (fmap)(lambda _: link, skipSpace)),  #63 (line in Coconut source)
    char(",").__bind__(lambda _: skipSpace)  #64 (line in Coconut source)
    ).__bind__(lambda found: (fmap)(lambda _: found, endOfInput))  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def links(header: bytes) -> _coconut.typing.Sequence[Link]:  #68 (line in Coconut source)
    """
    links :: ByteString -> [Link]
    -- none if it isn't a Link header
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda _: [], ident, parseOnly(_links, header))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(links)  #68 (line in Coconut source)


__all__ = [  #76 (line in Coconut source)
    "links",]  #77 (line in Coconut source)
