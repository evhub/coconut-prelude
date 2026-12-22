#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x764080eb

# Compiled with Coconut version 3.4.0-post_dev16
# This file was compiled from ../../prelude-source/tests/test_uri.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.URI, from the network-uri package's own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev16', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

from prelude.base.show import show  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Control.Lens import set_  #7 (line in Coconut source)
from prelude.Control.Lens import view  #7 (line in Coconut source)
from prelude.Network.URI import URI  #8 (line in Coconut source)
from prelude.Network.URI import URIAuth  #8 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #8 (line in Coconut source)
from prelude.Network.URI import isAbsoluteURI  #8 (line in Coconut source)
from prelude.Network.URI import isIPv4address  #8 (line in Coconut source)
from prelude.Network.URI import isIPv6address  #8 (line in Coconut source)
from prelude.Network.URI import isRelativeReference  #8 (line in Coconut source)
from prelude.Network.URI import isURI  #8 (line in Coconut source)
from prelude.Network.URI import isURIReference  #8 (line in Coconut source)
from prelude.Network.URI import isUnescapedInURI  #8 (line in Coconut source)
from prelude.Network.URI import isUnescapedInURIComponent  #8 (line in Coconut source)
from prelude.Network.URI import nonStrictRelativeTo  #8 (line in Coconut source)
from prelude.Network.URI import normalizeCase  #8 (line in Coconut source)
from prelude.Network.URI import normalizeEscape  #8 (line in Coconut source)
from prelude.Network.URI import normalizePathSegments  #8 (line in Coconut source)
from prelude.Network.URI import nullURI  #8 (line in Coconut source)
from prelude.Network.URI import parseURI  #8 (line in Coconut source)
from prelude.Network.URI import parseURIReference  #8 (line in Coconut source)
from prelude.Network.URI import pathSegments  #8 (line in Coconut source)
from prelude.Network.URI import rectify  #8 (line in Coconut source)
from prelude.Network.URI import relativeFrom  #8 (line in Coconut source)
from prelude.Network.URI import relativeTo  #8 (line in Coconut source)
from prelude.Network.URI import scheme  #8 (line in Coconut source)
from prelude.Network.URI import authority  #8 (line in Coconut source)
from prelude.Network.URI import path  #8 (line in Coconut source)
from prelude.Network.URI import query  #8 (line in Coconut source)
from prelude.Network.URI import fragment  #8 (line in Coconut source)
from prelude.Network.URI import unEscapeString  #8 (line in Coconut source)
from prelude.Network.URI import uriToString  #8 (line in Coconut source)
from prelude.Network.URI.Lens import uriAuthorityLens  #37 (line in Coconut source)
from prelude.Network.URI.Lens import uriPathLens  #37 (line in Coconut source)


_absolute = ["mailto:local@domain.org", "http://example.org", "http://[FEDC:BA98:7654:3210:FEDC:BA98:7654:3210]:80/index.html", "http://[1080:0:0:0:8:800:200C:417A]/index.html", "http://[3ffe:2a00:100:7031::1]", "http://[1080::8:800:200C:417A]/foo", "http://[::192.9.5.5]/ipng", "http://[::FFFF:129.144.52.38]:80/index.html", "http://[2010:836B:4179::836B:4179]", "http://[fe80::ff:fe00:1%25eth0]", "g:h", "file:///C:/DEV/Haskell/lib/HXmlToolbox-3.01/examples/", "http://46229EFFE16A9BD60B9F1BE88B2DB047ADDED785/demo.mp3", "dcp.tcp.pft://192.168.0.1:1002?fec=1&crc=0", "foo://", "http://192.168.0.1.example.com/", "http://192.168.0.1.example.com./", "http://192.168.0.1test.example.com/", "http://[v9.123.abc;456.def]/"]  #40 (line in Coconut source)

_with_fragments = ["http://example.org/aaa/bbb#ccc", "mailto:local@domain.org#frag", "HTTP://EXAMPLE.ORG/AAA/BBB#CCC", "http://example.org/aaa%2fbbb#ccc", "http://example.org/aaa%2Fbbb#ccc", "http://example.org:80/aaa/bbb#ccc", "http://example.org:/aaa/bbb#ccc", "http://example.org./aaa/bbb#ccc", "http://example.123./aaa/bbb#ccc", "http://example/Andr&#567;"]  #62 (line in Coconut source)

_relative = ["//example.org/aaa/bbb#ccc", "/aaa/bbb#ccc", "bbb#ccc", "#ccc", "#", "/", "%2F", "aaa%2Fbbb", "//[2010:836B:4179::836B:4179]", "./aaa", "../aaa", "g", "./g", "g/", "/g", "//g", "?y", "g?y", "#s", "g#s", "g?y#s", ";x", "g;x", "g;x?y#s", ".", "./", "..", "../", "../g", "../..", "../../", "../../g", "../../../g", "../../../../g", "/./g", "/../g", "g.", ".g", "g..", "..g", "./../g", "./g/.", "g/./h", "g/../h", "g;x=1/./y", "g;x=1/../y", "g?y/./x", "g?y/../x", "g#s/./x", "g#s/../x", "", "A'C", "A$C", "A@C", "A,C"]  #75 (line in Coconut source)

_invalid = ["[2010:836B:4179::836B:4179]", "http://foo.org:80Path/More", "::", " ", "%", "A%Z", "%ZZ", "%AZ", "A C", "A\"C", "A`C", "A<C", "A>C", "A^C", "A\\C", "A{C", "A|C", "A}C", "A[C", "A]C", "A[**]C", "http://[xyz]/", "http://]/", "http://example.org/[2010:836B:4179::836B:4179]", "http://example.org/abc#[2010:836B:4179::836B:4179]", "http://example.org/xxx/[qwerty]#a[b]", "http://example.org/xxx/qwerty#a#b", "dcp.tcp.pft://192.168.0.1:1002:3002?fec=1&crc=0"]  #133 (line in Coconut source)

# (base, absolute, relative)
_both_ways = [("foo:xyz", "bar:abc", "bar:abc"), ("http://example/x/y/z", "http://example/x/abc", "../abc"), ("http://example2/x/y/z", "http://example/x/abc", "//example/x/abc"), ("http://ex/x/y/z", "http://ex/x/r", "../r"), ("http://ex/x/y/z", "http://ex/r", "/r"), ("http://ex/x/y/z", "http://ex/x/y/q/r", "q/r"), ("http://ex/x/y", "http://ex/x/q/r#s", "q/r#s"), ("http://ex/x/y", "http://ex/x/q/r#s/t", "q/r#s/t"), ("http://ex/x/y", "ftp://ex/x/q/r", "ftp://ex/x/q/r"), ("http://ex/x/y", "http://ex/x/y", ""), ("http://ex/x/y/", "http://ex/x/y/", ""), ("http://ex/x/y/pdq", "http://ex/x/y/pdq", ""), ("http://ex/x/y/", "http://ex/x/y/z/", "z/"), ("file:/swap/test/animal.rdf", "file:/swap/test/animal.rdf#Animal", "#Animal"), ("file:/e/x/y/z", "file:/e/x/abc", "../abc"), ("file:/example2/x/y/z", "file:/example/x/abc", "/example/x/abc"), ("file:/ex/x/y/z", "file:/ex/x/r", "../r"), ("file:/ex/x/y/z", "file:/r", "/r"), ("file:/ex/x/y", "file:/ex/x/q/r", "q/r"), ("file:/ex/x/y", "file:/ex/x/q/r#s", "q/r#s"), ("file:/ex/x/y", "file:/ex/x/q/r#", "q/r#"), ("file:/ex/x/y", "file:/ex/x/q/r#s/t", "q/r#s/t"), ("file:/ex/x/y", "ftp://ex/x/q/r", "ftp://ex/x/q/r"), ("file:/ex/x/y", "file:/ex/x/y", ""), ("file:/ex/x/y/", "file:/ex/x/y/", ""), ("file:/ex/x/y/pdq", "file:/ex/x/y/pdq", ""), ("file:/ex/x/y/", "file:/ex/x/y/z/", "z/"), ("file:/devel/WWW/2000/10/swap/test/reluri-1.n3", "file://meetings.example.com/cal#m1", "//meetings.example.com/cal#m1"), ("file:/home/connolly/w3ccvs/WWW/2000/10/swap/test/reluri-1.n3", "file://meetings.example.com/cal#m1", "//meetings.example.com/cal#m1"), ("file:/some/dir/foo", "file:/some/dir/#blort", "./#blort"), ("file:/some/dir/foo", "file:/some/dir/#", "./#"), ("http://ex/x/y", "http://ex/x/q:r", "./q:r"), ("http://ex/x/y", "http://ex/x/p=q:r", "./p=q:r"), ("http://ex/x/y?pp/qq", "http://ex/x/y?pp/rr", "?pp/rr"), ("http://ex/x/y?pp/qq", "http://ex/x/y/z", "y/z"), ("mailto:local", "mailto:local/qual@domain.org#frag", "local/qual@domain.org#frag"), ("mailto:local/qual1@domain1.org", "mailto:local/more/qual2@domain2.org#frag", "more/qual2@domain2.org#frag"), ("http://ex/x/z?q", "http://ex/x/y?q", "y?q"), ("http://ex?p", "http://ex/x/y?q", "/x/y?q"), ("foo:a/b", "foo:a/c/d", "c/d"), ("foo:a/b", "foo:/c/d", "/c/d"), ("foo:a/b?c#d", "foo:a/b?c", ""), ("foo:a", "foo:b/c", "b/c"), ("foo:/a/y/z", "foo:/a/b/c", "../b/c"), ("http://example/x/y%2Fz", "http://example/x/abc", "abc"), ("http://example/a/x/y/z", "http://example/a/x%2Fabc", "../../x%2Fabc"), ("http://example/a/x/y%2Fz", "http://example/a/x%2Fabc", "../x%2Fabc"), ("http://example/x%2Fy/z", "http://example/x%2Fy/abc", "abc"), ("http://ex/x/y", "http://ex/x/q%3Ar", "q%3Ar"), ("http://example/x/y%2Fz", "http://example/x%2Fabc", "/x%2Fabc"), ("http://example/x/y/z", "http://example/x%2Fabc", "/x%2Fabc"), ("http://example/x/y%2Fz", "http://example/x%2Fabc", "/x%2Fabc"), ("mailto:local1@domain1?query1", "mailto:local2@domain2", "local2@domain2"), ("mailto:local1@domain1", "mailto:local2@domain2?query2", "local2@domain2?query2"), ("mailto:local1@domain1?query1", "mailto:local2@domain2?query2", "local2@domain2?query2"), ("mailto:local@domain?query1", "mailto:local@domain?query2", "?query2"), ("mailto:?query1", "mailto:local@domain?query2", "local@domain?query2"), ("mailto:local@domain?query1", "mailto:local@domain?query2", "?query2"), ("foo:bar", "http://example/a/b?c/../d", "http://example/a/b?c/../d"), ("foo:bar", "http://example/a/b#c/../d", "http://example/a/b#c/../d"), ("http://www.example.com/data/limit/..", "http://www.example.com/data/limit/test.xml", "test.xml"), ("file:/some/dir/foo", "file:/some/dir/#blort", "./#blort"), ("file:/some/dir/foo", "file:/some/dir/#", "./#"), ("file:/some/dir/..", "file:/some/dir/#blort", "./#blort"), ("foo:a/y/z", "foo:a/b/c", "../b/c"), ("http://ex", "http://ex/x/y?q", "/x/y?q"), ("http://ex?p", "http://ex/x/y?q", "/x/y?q"), ("http://ex#f", "http://ex/x/y?q", "/x/y?q"), ("http://ex?p", "http://ex/x/y#g", "/x/y#g"), ("http://ex", "http://ex/", "/"), ("http://ex", "http://ex/a/b", "/a/b")]  #165 (line in Coconut source)

# (base, relative, absolute)
_only_to = [("foo:a", "./b/c", "foo:b/c"), ("foo:a", "/./b/c", "foo:/b/c"), ("foo://a//b/c", "../../d", "foo://a/d"), ("foo:a", ".", "foo:"), ("foo:a", "..", "foo:"), ("ftp://example/x/y", "http://example/a/b/../../c", "http://example/c"), ("ftp://example/x/y", "http://example/a/b/c/../../", "http://example/a/"), ("ftp://example/x/y", "http://example/a/b/c/./", "http://example/a/b/c/"), ("ftp://example/x/y", "http://example/a/b/c/.././", "http://example/a/b/"), ("ftp://example/x/y", "http://example/a/b/c/d/../../../../e", "http://example/e"), ("ftp://example/x/y", "http://example/a/b/c/d/../.././../../e", "http://example/e"), ("http://example.org/base/uri", "http:this", "http:this"), ("http:base", "http:this", "http:this"), ("f:/a", ".//g", "f://g"), ("f://example.org/base/a", "b/c//d/e", "f://example.org/base/b/c//d/e"), ("mid:m@example.ord/c@example.org", "m2@example.ord/c2@example.org", "mid:m@example.ord/m2@example.ord/c2@example.org"), ("file:///C:/DEV/Haskell/lib/HXmlToolbox-3.01/examples/", "mini1.xml", "file:///C:/DEV/Haskell/lib/HXmlToolbox-3.01/examples/mini1.xml"), ("f:/a/", "..//g", "f://g"), ("http://a/b/c/d;p?q", "g:h", "g:h"), ("http://a/b/c/d;p?q", "g", "http://a/b/c/g"), ("http://a/b/c/d;p?q", "./g", "http://a/b/c/g"), ("http://a/b/c/d;p?q", "g/", "http://a/b/c/g/"), ("http://a/b/c/d;p?q", "/g", "http://a/g"), ("http://a/b/c/d;p?q", "//g", "http://g"), ("http://a/b/c/d;p?q", "?y", "http://a/b/c/d;p?y"), ("http://a/b/c/d;p?q", "g?y", "http://a/b/c/g?y"), ("http://a/b/c/d;p?q", "?q#s", "http://a/b/c/d;p?q#s"), ("http://a/b/c/d;p?q", "#s", "http://a/b/c/d;p?q#s"), ("http://a/b/c/d;p?q", "g#s", "http://a/b/c/g#s"), ("http://a/b/c/d;p?q", "g?y#s", "http://a/b/c/g?y#s"), ("http://a/b/c/d;p?q", ";x", "http://a/b/c/;x"), ("http://a/b/c/d;p?q", "g;x", "http://a/b/c/g;x"), ("http://a/b/c/d;p?q", "g;x?y#s", "http://a/b/c/g;x?y#s"), ("http://a/b/c/d;p?q", "", "http://a/b/c/d;p?q"), ("http://a/b/c/d;p?q", ".", "http://a/b/c/"), ("http://a/b/c/d;p?q", "./", "http://a/b/c/"), ("http://a/b/c/d;p?q", "..", "http://a/b/"), ("http://a/b/c/d;p?q", "../", "http://a/b/"), ("http://a/b/c/d;p?q", "../g", "http://a/b/g"), ("http://a/b/c/d;p?q", "../..", "http://a/"), ("http://a/b/c/d;p?q", "../../", "http://a/"), ("http://a/b/c/d;p?q", "../../g", "http://a/g"), ("http://a/b/c/d;p?q", "?q", "http://a/b/c/d;p?q"), ("http://a/b/c/d;p?q", "../../../g", "http://a/g"), ("http://a/b/c/d;p?q", "../../../../g", "http://a/g"), ("http://a/b/c/d;p?q", "/./g", "http://a/g"), ("http://a/b/c/d;p?q", "/../g", "http://a/g"), ("http://a/b/c/d;p?q", "g.", "http://a/b/c/g."), ("http://a/b/c/d;p?q", ".g", "http://a/b/c/.g"), ("http://a/b/c/d;p?q", "g..", "http://a/b/c/g.."), ("http://a/b/c/d;p?q", "..g", "http://a/b/c/..g"), ("http://a/b/c/d;p?q", "./../g", "http://a/b/g"), ("http://a/b/c/d;p?q", "./g/.", "http://a/b/c/g/"), ("http://a/b/c/d;p?q", "g/./h", "http://a/b/c/g/h"), ("http://a/b/c/d;p?q", "g/../h", "http://a/b/c/h"), ("http://a/b/c/d;p?q", "g;x=1/./y", "http://a/b/c/g;x=1/y"), ("http://a/b/c/d;p?q", "g;x=1/../y", "http://a/b/c/y"), ("http://a/b/c/d;p?q", "g?y/./x", "http://a/b/c/g?y/./x"), ("http://a/b/c/d;p?q", "g?y/../x", "http://a/b/c/g?y/../x"), ("http://a/b/c/d;p?q", "g#s/./x", "http://a/b/c/g#s/./x"), ("http://a/b/c/d;p?q", "g#s/../x", "http://a/b/c/g#s/../x"), ("http://a/b/c/d;p?q", "http:x", "http:x"), ("http://ex", "x/y?q", "http://ex/x/y?q"), ("http://ex?p", "x/y?q", "http://ex/x/y?q"), ("http://ex#f", "x/y?q", "http://ex/x/y?q"), ("http://ex?p", "x/y#g", "http://ex/x/y#g"), ("http://ex", "./", "http://ex/"), ("mailto:local/option@domain.org?notaquery#frag", "more@domain", "mailto:local/more@domain"), ("mailto:local/option@domain.org?notaquery#frag", "#newfrag", "mailto:local/option@domain.org?notaquery#newfrag"), ("mailto:local/option@domain.org?notaquery#frag", "l1/q1@domain", "mailto:local/l1/q1@domain"), ("mailto:local1@domain1?query1", "mailto:local2@domain2", "mailto:local2@domain2"), ("mailto:local1@domain1", "mailto:local2@domain2?query2", "mailto:local2@domain2?query2"), ("mailto:local1@domain1?query1", "mailto:local2@domain2?query2", "mailto:local2@domain2?query2"), ("mailto:local@domain?query1", "mailto:local@domain?query2", "mailto:local@domain?query2"), ("mailto:?query1", "mailto:local@domain?query2", "mailto:local@domain?query2"), ("mailto:local@domain?query1", "?query2", "mailto:local@domain?query2"), ("info:name/1234/../567", "name/9876/../543", "info:name/name/543"), ("info:/name/1234/../567", "name/9876/../543", "info:/name/name/543")]  #248 (line in Coconut source)


def _uri(s: str) -> URI:  #338 (line in Coconut source)
    _coconut_match_to_0 = parseURIReference(s)  #339 (line in Coconut source)
    _coconut_match_check_0 = False  #339 (line in Coconut source)
    if TYPE_CHECKING:  #339 (line in Coconut source)
        _coconut_match_set_name_uri = _coconut_sentinel  #339 (line in Coconut source)
        uri = _coconut_sentinel  #339 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #339 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  #339 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #339 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_match_temp_0[0]  #339 (line in Coconut source)
            _coconut_match_check_0 = True  #339 (line in Coconut source)
    if _coconut_match_check_0:  #339 (line in Coconut source)
        uri = _coconut_match_set_name_uri  #339 (line in Coconut source)
    if _coconut_match_check_0 is False:  #339 (line in Coconut source)
        raise _coconut_MatchError('Just(uri) = parseURIReference(s)', _coconut_match_to_0)  #339 (line in Coconut source)

    return uri  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uri)  #338 (line in Coconut source)


def test_kinds() -> None:  #343 (line in Coconut source)
    kinds = lambda s: (isAbsoluteURI(s), isURI(s), isRelativeReference(s), isURIReference(s))  #344 (line in Coconut source)
    assert [s for s in _absolute if kinds(s) != (True, True, False, True)] == []  #345 (line in Coconut source)
    assert [s for s in _with_fragments if kinds(s) != (False, True, False, True)] == []  #346 (line in Coconut source)
    assert [s for s in _relative if kinds(s) != (False, False, True, True)] == []  #347 (line in Coconut source)
    assert [s for s in _invalid if any(kinds(s))] == []  #348 (line in Coconut source)
    assert [s for s in _absolute + _with_fragments + _relative if uriToString(ident, _uri(s))("") != s] == []  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kinds)  #343 (line in Coconut source)


def test_addresses() -> None:  #352 (line in Coconut source)
    good = ["::", "::1", "1::", "1:2:3:4:5:6:7:8", "1:2:3:4:5:6:7::", "::ffff:1.2.3.4", "1:2:3:4:5:6:1.2.3.4"]  #353 (line in Coconut source)
    bad = ["", ":", ":::", "1:2:3:4:5:6:7:8:9", "1:2:3:4:5:6:7", "1::2::3", "12345::", "g::", "::1.2.3.256", "1:2:3:4:5:6:7::8"]  #354 (line in Coconut source)
    assert [s for s in good if not isIPv6address(s)] == [] == [s for s in bad if isIPv6address(s)]  #366 (line in Coconut source)
    assert isIPv4address("192.168.0.1") and not any(map(isIPv4address, ["1.2.3", "1.2.3.256", "1.2.3.4.5", "1.2.3.4a"]))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_addresses)  #352 (line in Coconut source)


def test_parts() -> None:  #372 (line in Coconut source)
    host = Just(URIAuth("user:pass@", "example.org", ":99"))  #373 (line in Coconut source)
    assert [(s, uri) for s, uri in _parts(host) if parseURI(s) != uri] == []  #374 (line in Coconut source)
    assert parseURI("http://[v9.123.abc;456.def]:42/") == Just(URI("http:", Just(URIAuth("", "[v9.123.abc;456.def]", ":42")), "/"))  #375 (line in Coconut source)
    uri = _uri("http://user:pass@example.org:99/a/b?c#d")  #378 (line in Coconut source)
    assert (scheme(uri), authority(uri), path(uri), query(uri), fragment(uri)) == ("http", "user:pass@example.org:99", "/a/b", "c", "d")  #379 (line in Coconut source)
    assert (view(uriAuthorityLens, uri) == host and show(set_(uriPathLens, "/x", uri)) == "http://user:...@example.org:99/x?c#d")  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #372 (line in Coconut source)


def _parts(host: Maybe[URIAuth]) -> T.List[(_coconut.typing.Tuple[str, Maybe[URI]])]:  #388 (line in Coconut source)
    return [("http://user:pass@example.org:99/aaa/bbb?qqq#fff", Just(URI("http:", host, "/aaa/bbb", "?qqq", "#fff"))), ("http://user:pass@example.org:99aaa/bbb", nothing), ("http://user:pass@example.org:99?aaa/bbb", Just(URI("http:", host, "", "?aaa/bbb"))), ("http://user:pass@example.org:99#aaa/bbb", Just(URI("http:", host, "", "", "#aaa/bbb"))), ("news:comp.infosystems.www.servers.unix", Just(URI("news:", nothing, "comp.infosystems.www.servers.unix"))), ("mailto:John.Doe@example.com", Just(URI("mailto:", nothing, "John.Doe@example.com"))), ("tel:+1-816-555-1212", Just(URI("tel:", nothing, "+1-816-555-1212"))), ("about:", Just(URI("about:"))), ("file://windowsauth/d$", Just(URI("file:", Just(URIAuth("", "windowsauth", "")), "/d$")))]  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #388 (line in Coconut source)


def test_relative() -> None:  #401 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #402 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)
        _coconut_match_check_1 = False  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_match_set_name_base = _coconut_sentinel  #402 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_sentinel  #402 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_sentinel  #402 (line in Coconut source)
            base = _coconut_sentinel  #402 (line in Coconut source)
            ref = _coconut_sentinel  #402 (line in Coconut source)
            uri = _coconut_sentinel  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        if _coconut_match_args_len == 1:  #402 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #402 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #402 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_1[0]  #402 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_temp_1[1]  #402 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_temp_1[2]  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_1 = True  #402 (line in Coconut source)
        if _coconut_match_check_1:  #402 (line in Coconut source)
            base = _coconut_match_set_name_base  #402 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #402 (line in Coconut source)
            uri = _coconut_match_set_name_uri  #402 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #402 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'to = def ((base, ref, uri)) => show(_uri(ref) `relativeTo` _uri(base)) == uri\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #402 (line in Coconut source)
        if _coconut_match_check_1 is False:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('to = def ((base, ref, uri)) => show(_uri(ref) `relativeTo` _uri(base)) == uri', _coconut_match_args)  #402 (line in Coconut source)
        return show((relativeTo)(_uri(ref), _uri(base))) == uri  #402 (line in Coconut source)

    to = _coconut_lambda_0  #402 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #403 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
        _coconut_match_check_2 = False  #403 (line in Coconut source)
        if TYPE_CHECKING:  #403 (line in Coconut source)
            _coconut_match_set_name_base = _coconut_sentinel  #403 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut_sentinel  #403 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut_sentinel  #403 (line in Coconut source)
            base = _coconut_sentinel  #403 (line in Coconut source)
            uri = _coconut_sentinel  #403 (line in Coconut source)
            ref = _coconut_sentinel  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        if _coconut_match_args_len == 1:  #403 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #403 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3):  #403 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_2[0]  #403 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_temp_2[1]  #403 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_temp_2[2]  #403 (line in Coconut source)
                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                    _coconut_match_check_2 = True  #403 (line in Coconut source)
        if _coconut_match_check_2:  #403 (line in Coconut source)
            base = _coconut_match_set_name_base  #403 (line in Coconut source)
            uri = _coconut_match_set_name_uri  #403 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #403 (line in Coconut source)
        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #403 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'from_ = def ((base, uri, ref)) => show(_uri(uri) `relativeFrom` _uri(base)) == ref\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #403 (line in Coconut source)
        if _coconut_match_check_2 is False:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('from_ = def ((base, uri, ref)) => show(_uri(uri) `relativeFrom` _uri(base)) == ref', _coconut_match_args)  #403 (line in Coconut source)
        return show((relativeFrom)(_uri(uri), _uri(base))) == ref  #403 (line in Coconut source)

    from_ = _coconut_lambda_1  #403 (line in Coconut source)
    assert [c for c in _both_ways if not from_(c)] == []  #404 (line in Coconut source)
    assert [(base, ref, uri) for base, uri, ref in _both_ways if not to((base, ref, uri))] == []  #405 (line in Coconut source)
    assert [c for c in _only_to if not to(c)] == []  #406 (line in Coconut source)
    base = _uri("http://bar.org/")  #407 (line in Coconut source)
    assert show((relativeTo)(_uri("http:foo"), base)) == "http:foo"  #408 (line in Coconut source)
    assert show((nonStrictRelativeTo)(_uri("http:foo"), base)) == "http://bar.org/foo"  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_relative)  #401 (line in Coconut source)


def test_normalize() -> None:  #412 (line in Coconut source)
    assert normalizeCase("HTTP://EXAMPLE.com/Root/%2a?%2b#%2c") == "http://EXAMPLE.com/Root/%2A?%2B#%2C"  #413 (line in Coconut source)
    assert (normalizeEscape("foo:%40%41%5a%5b%60%61%7a%7b%2f%30%39%3a%2d%2e%5f%7e") == "foo:%40AZ%5b%60az%7b%2f09%3a-._~")  #414 (line in Coconut source)
    paths = [("http://example/a/b/../../c", "http://example/c"), ("http://example/a/b/c/../../", "http://example/a/"), ("http://example/a/b/c/./", "http://example/a/b/c/"), ("http://example/a/b/c/d/../.././../../e", "http://example/e"), ("http://example/a/b/../.././../../e", "http://example/e"), ("foo:a/b/../.././../../e", "foo:e"), ("example://a/./b/../b/c/foo", "example://a/b/c/foo"), ("file:/x/..//y", "file://y"), ("file:x/..//y/", "file:/y/"), ("not a uri", "not a uri")]  #417 (line in Coconut source)
    assert [normalizePathSegments(s) for s, _ in paths] == [expected for _, expected in paths]  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_normalize)  #412 (line in Coconut source)


def test_escape() -> None:  #432 (line in Coconut source)
    s = "http://example.org/az/09-_/.~:/?#[]@!$&'()*+,;="  #433 (line in Coconut source)
    assert escapeURIString(isUnescapedInURI, s) == s == unEscapeString(s)  #434 (line in Coconut source)
    assert escapeURIString(isUnescapedInURIComponent, s) == ("http%3A%2F%2Fexample.org%2Faz%2F09-_%2F.~%3A%2F%3F%23%5B%5D%40%21%24%26%27%28%29%2A%2B%2C%3B%3D")  #435 (line in Coconut source)
    assert escapeURIString(isUnescapedInURIComponent, "helloø©日本") == "hello%C3%B8%C2%A9%E6%97%A5%E6%9C%AC"  #438 (line in Coconut source)
    texts = [" 䡥汬漬⁗潲汤", "Москва", "a%b", "\U0001f965", ""]  #439 (line in Coconut source)
    assert [unEscapeString(escapeURIString(lambda _: False, text)) for text in texts] == texts  #440 (line in Coconut source)
    assert unEscapeString("%FFa%zz%41") == "\ufffda%zzA"  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_escape)  #432 (line in Coconut source)


def test_show() -> None:  #444 (line in Coconut source)
    assert (show(nullURI) == "" and show(Just(_uri("http://user:anonymous@example.org/a"))) == "Just http://user:...@example.org/a")  #445 (line in Coconut source)
    assert [show(_uri("http://{_coconut_format_0}@a/".format(_coconut_format_0=(info)))) for info in ["u", "u:", ""]] == ["http://u@a/", "http://u:@a/", "http://@a/"]  #449 (line in Coconut source)
    loose = URI("http", Just(URIAuth("ezra", "www.google.com", "80")), "/foo/bar", "foo=bar&baz=quz", "chap10")  #452 (line in Coconut source)
    assert show(rectify(loose)) == "http://ezra@www.google.com:80/foo/bar?foo=bar&baz=quz#chap10"  #453 (line in Coconut source)
    uris = ["", "/", "//", "foo//bar/", "/foo//bar/", "http://example.org//", "http://ex.ca/foo//bar/"]  #454 (line in Coconut source)
    assert [pathSegments(_uri(s)) for s in uris] == [[], [], [], ["foo", "", "bar"], ["foo", "", "bar"], ["",], ["foo", "", "bar"]]  #455 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show)  #444 (line in Coconut source)
